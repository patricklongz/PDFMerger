from __future__ import annotations

import argparse
from pathlib import Path
from .merge import merge_pdfs


def build_parser() -> argparse.ArgumentParser:
  p = argparse.ArgumentParser(prog="pdfmerge", description="Merge PDFs into one file")
  p.add_argument("output", type=Path, help="output PDF path")
  p.add_argument("inputs", nargs=argparse.ONE_OR_MORE, help="input PDFs or folders")
  p.add_argument("--dry-run", action="store_true", help="print the merge plan and exit")
  return p


def main(argv: list[str] | None = None) -> int:
  parser = build_parser()
  args = parser.parse_args(argv)
  if args.dry_run:
    # Just echo what would be merged (basic parity with core)
    from .merge import _coerce_paths  # type: ignore

    pdfs = _coerce_paths(args.inputs)
    for p in pdfs:
      print(p)
    return 0

  merge_pdfs(args.output, args.inputs)
  print(f"wrote {args.output}")
  return 0


if __name__ == "__main__":
  raise SystemExit(main())
