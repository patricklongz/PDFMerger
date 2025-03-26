from __future__ import annotations

import argparse
from pathlib import Path
from .merge import merge_pdfs


def build_parser() -> argparse.ArgumentParser:
  p = argparse.ArgumentParser(prog="pdfmerge", description="Merge PDFs into one file")
  p.add_argument("output", type=Path, help="output PDF path")
  p.add_argument("inputs", nargs=argparse.ONE_OR_MORE, help="input PDFs or folders")
  return p


def main(argv: list[str] | None = None) -> int:
  parser = build_parser()
  args = parser.parse_args(argv)
  merge_pdfs(args.output, args.inputs)
  print(f"wrote {args.output}")
  return 0


if __name__ == "__main__":
  raise SystemExit(main())

