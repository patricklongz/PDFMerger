# PDFMerger

Small, no-frills CLI to merge multiple PDF files into one.

Goals
- Keep it simple and dependency-light.
- Work well from terminal scripts.
- Be robust about bad inputs.

Usage
```
pdfmerge output.pdf input1.pdf input2.pdf
```

Notes
- For now it writes a placeholder manifest into `output.pdf`.
- This is intentional until a PDF backend is integrated.

Roadmap (notes to self)
- [ ] Basic CLI: `pdfmerge out.pdf a.pdf b.pdf`
- [ ] Handle wildcards and folders
- [ ] Preserve bookmarks when possible
- [ ] Add `--range` to select pages
- [ ] Add quick smoke tests
- [ ] Pre-commit hooks for formatting
