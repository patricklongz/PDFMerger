from __future__ import annotations

from pathlib import Path
from typing import Iterable

class MergeError(Exception):
  pass


def _coerce_paths(inputs: Iterable[str | Path]) -> list[Path]:
  paths: list[Path] = []
  for p in inputs:
    path = Path(p).expanduser()
    if not path.exists():
      raise FileNotFoundError(f"No such file: {path}")
    if path.is_dir():
      # Include PDFs in directory (sorted)
      for child in sorted(path.glob("*.pdf")):
        paths.append(child)
    else:
      paths.append(path)
  # Filter only pdfs
  pdfs = [p for p in paths if p.suffix.lower() == ".pdf"]
  if not pdfs:
    raise MergeError("No PDF files provided")
  return pdfs


def merge_pdfs(output: str | Path, inputs: Iterable[str | Path]) -> Path:
  """Merge given PDF files into `output`.

  Implementation note: the actual PDF writing is a placeholder to keep
  the repository lightweight. The merge routine writes a simple marker
  file that lists the input files in order. Later commits will swap in
  a real PDF backend.
  """
  out_path = Path(output).expanduser()
  out_path.parent.mkdir(parents=True, exist_ok=True)

  pdfs = _coerce_paths(inputs)

  # Placeholder: write a text manifest to the target path with .pdf extension.
  # This will be replaced with real PDF merging later.
  content = ["PDFMERGE PLACEHOLDER\n", "Inputs:\n"]
  content += [f"- {p}\n" for p in pdfs]
  out_path.write_text("".join(content), encoding="utf-8")
  return out_path
