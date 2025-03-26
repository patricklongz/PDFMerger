from pathlib import Path

from pdfmerger.merge import merge_pdfs


def test_coarse_manifest_write(tmp_path: Path):
  # Create some fake input pdf paths (empty files with .pdf suffix)
  a = tmp_path / "a.pdf"
  b = tmp_path / "b.pdf"
  a.write_bytes(b"")
  b.write_bytes(b"")

  out = tmp_path / "out.pdf"
  result = merge_pdfs(out, [a, b])

  assert result == out
  text = out.read_text(encoding="utf-8")
  assert "PDFMERGE PLACEHOLDER" in text
  assert str(a) in text and str(b) in text

