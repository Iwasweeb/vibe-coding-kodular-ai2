"""Inspect a Kodular or MIT App Inventor 2 .aia archive or unpacked project."""

from __future__ import annotations

import argparse
import json
import sys
import tempfile
import zipfile
from pathlib import Path
from xml.etree import ElementTree


PROJECT_FILE = Path("youngandroidproject") / "project.properties"


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def parse_properties(text: str) -> dict[str, str]:
    values: dict[str, str] = {}
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or "=" not in stripped:
            continue
        key, value = stripped.split("=", 1)
        values[key.strip()] = value.strip()
    return values


def extract_scm_json(text: str) -> dict | None:
    if "#|" not in text or "|#" not in text:
        return None
    body = text.split("#|", 1)[1].split("|#", 1)[0]
    lines = [line for line in body.splitlines() if line.strip() != "$JSON"]
    candidate = "\n".join(lines).strip()
    if not candidate:
        return None
    return json.loads(candidate)


def collect_components(node: object) -> list[dict]:
    found: list[dict] = []
    if isinstance(node, dict):
        if "$Name" in node or "$Type" in node:
            found.append(
                {
                    "name": node.get("$Name"),
                    "type": node.get("$Type"),
                }
            )
        for value in node.values():
            found.extend(collect_components(value))
    elif isinstance(node, list):
        for item in node:
            found.extend(collect_components(item))
    return found


def count_blocks(path: Path) -> int:
    try:
        root = ElementTree.fromstring(read_text(path))
    except ElementTree.ParseError:
        return -1
    return sum(1 for element in root.iter() if element.tag.endswith("block"))


def inspect_project(project_dir: Path) -> dict:
    if not project_dir.is_dir():
        raise NotADirectoryError(f"Project directory not found: {project_dir}")

    all_files = sorted(path for path in project_dir.rglob("*") if path.is_file())
    scm_files = [path for path in all_files if path.suffix.lower() == ".scm"]
    bky_files = [path for path in all_files if path.suffix.lower() == ".bky"]
    asset_files = [
        path
        for path in all_files
        if path.relative_to(project_dir).parts[:1] == ("assets",)
    ]

    screens = []
    for scm_path in scm_files:
        relative = scm_path.relative_to(project_dir).as_posix()
        screen_name = scm_path.stem
        screen_info = {
            "name": screen_name,
            "scm": relative,
            "bky": None,
            "component_count": None,
            "components": [],
            "block_count": None,
            "scm_valid_json": False,
            "bky_valid_xml": None,
        }

        try:
            data = extract_scm_json(read_text(scm_path))
            components = collect_components(data or {})
            screen_info["component_count"] = len(components)
            screen_info["components"] = components
            screen_info["scm_valid_json"] = data is not None
        except Exception:
            screen_info["scm_valid_json"] = False

        bky_path = scm_path.with_suffix(".bky")
        if bky_path.exists():
            block_count = count_blocks(bky_path)
            screen_info["bky"] = bky_path.relative_to(project_dir).as_posix()
            screen_info["block_count"] = block_count if block_count >= 0 else None
            screen_info["bky_valid_xml"] = block_count >= 0

        screens.append(screen_info)

    project_properties = {}
    project_file = project_dir / PROJECT_FILE
    if project_file.exists():
        project_properties = parse_properties(read_text(project_file))

    return {
        "project_dir": str(project_dir),
        "project_properties": project_properties,
        "screen_count": len(screens),
        "screens": screens,
        "assets": [path.relative_to(project_dir).as_posix() for path in asset_files],
        "file_count": len(all_files),
        "bky_without_scm": [
            path.relative_to(project_dir).as_posix()
            for path in bky_files
            if not path.with_suffix(".scm").exists()
        ],
    }


def inspect_input(input_path: Path) -> dict:
    if input_path.is_dir():
        return inspect_project(input_path)
    if not input_path.exists():
        raise FileNotFoundError(f"Input not found: {input_path}")
    if not zipfile.is_zipfile(input_path):
        raise ValueError(f"Input is not a valid zip/.aia archive: {input_path}")

    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        with zipfile.ZipFile(input_path, "r") as archive:
            archive.extractall(tmp_path)
        result = inspect_project(tmp_path)
        result["archive"] = str(input_path)
        result.pop("project_dir", None)
        return result


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help=".aia archive or unpacked project directory")
    parser.add_argument("--output", type=Path, help="Write JSON summary to this path")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        result = inspect_input(args.input)
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    text = json.dumps(result, indent=2, sort_keys=True)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text + "\n", encoding="utf-8")
        print(f"summary: {args.output}")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
