"""Unpack a Kodular or MIT App Inventor 2 .aia archive."""

from __future__ import annotations

import argparse
import shutil
import sys
import zipfile
from pathlib import Path


def unpack_aia(input_aia: Path, output_dir: Path, force: bool = False) -> None:
    if not input_aia.exists():
        raise FileNotFoundError(f"Input file not found: {input_aia}")
    if not zipfile.is_zipfile(input_aia):
        raise ValueError(f"Input is not a valid zip/.aia archive: {input_aia}")

    if output_dir.exists():
        if not force:
            raise FileExistsError(f"Output directory already exists: {output_dir}")
        if not output_dir.is_dir():
            raise NotADirectoryError(f"Output path exists and is not a directory: {output_dir}")
        shutil.rmtree(output_dir)

    output_dir.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(input_aia, "r") as archive:
        archive.extractall(output_dir)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_aia", type=Path, help="Path to the .aia archive")
    parser.add_argument("output_dir", type=Path, help="Directory to unpack into")
    parser.add_argument("--force", action="store_true", help="Replace output_dir if it exists")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        unpack_aia(args.input_aia, args.output_dir, args.force)
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"unpacked: {args.input_aia} -> {args.output_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
