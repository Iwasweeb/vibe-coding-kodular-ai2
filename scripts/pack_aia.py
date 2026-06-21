"""Pack an unpacked Kodular or MIT App Inventor 2 project into a .aia archive."""

from __future__ import annotations

import argparse
import sys
import zipfile
from pathlib import Path


REQUIRED_PROJECT_FILE = Path("youngandroidproject") / "project.properties"


def iter_project_files(project_dir: Path) -> list[Path]:
    return sorted(path for path in project_dir.rglob("*") if path.is_file())


def pack_aia(project_dir: Path, output_aia: Path, force: bool = False) -> None:
    if not project_dir.is_dir():
        raise NotADirectoryError(f"Project directory not found: {project_dir}")

    required = project_dir / REQUIRED_PROJECT_FILE
    if not required.exists():
        raise FileNotFoundError(f"Missing required App Inventor metadata: {required}")

    if output_aia.exists() and not force:
        raise FileExistsError(f"Output archive already exists: {output_aia}")

    output_aia.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output_aia, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for file_path in iter_project_files(project_dir):
            archive.write(file_path, file_path.relative_to(project_dir).as_posix())


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project_dir", type=Path, help="Unpacked AIA project directory")
    parser.add_argument("output_aia", type=Path, help="Output .aia archive path")
    parser.add_argument("--force", action="store_true", help="Replace output_aia if it exists")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        pack_aia(args.project_dir, args.output_aia, args.force)
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"packed: {args.project_dir} -> {args.output_aia}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
