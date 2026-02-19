#!/usr/bin/env python3
import argparse
from pathlib import Path
import sys

def _read_pdf(path: Path) -> str:
    try:
        import pypdf  # type: ignore
        reader = pypdf.PdfReader(str(path))
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    except Exception:
        try:
            import PyPDF2  # type: ignore
            reader = PyPDF2.PdfReader(str(path))
            return "\n".join(page.extract_text() or "" for page in reader.pages)
        except Exception as exc:
            raise RuntimeError(
                "PDF extraction requires 'pypdf' or 'PyPDF2' to be installed."
            ) from exc

def _read_docx(path: Path) -> str:
    try:
        import docx  # type: ignore
    except Exception as exc:
        raise RuntimeError(
            "DOCX extraction requires 'python-docx' to be installed."
        ) from exc

    doc = docx.Document(str(path))
    return "\n".join(p.text for p in doc.paragraphs)

def read_text(path: Path) -> str:
    ext = path.suffix.lower()
    if ext in {".txt", ".md"}:
        return path.read_text(encoding="utf-8", errors="ignore")
    if ext == ".pdf":
        return _read_pdf(path)
    if ext == ".docx":
        return _read_docx(path)
    raise RuntimeError(f"Unsupported file type: {ext}")

def main() -> int:
    parser = argparse.ArgumentParser(
        description="Extract plain text from .txt, .md, .pdf, or .docx files."
    )
    parser.add_argument("path", help="Path to the document")
    args = parser.parse_args()

    path = Path(args.path)
    if not path.exists():
        print(f"File not found: {path}", file=sys.stderr)
        return 2

    try:
        text = read_text(path)
    except Exception as exc:
        print(str(exc), file=sys.stderr)
        return 3

    print(text)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
