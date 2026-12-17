# -*- coding: utf-8 -*-
"""Generate the exam-aid PDFs.

  py make_pdf.py                 list available documents
  py make_pdf.py itil            build one document  → pdf/<name>.pdf
  py make_pdf.py itil scrum      build several
  py make_pdf.py all             build every document
  py make_pdf.py itil --html     HTML only (fast preview in a browser, no PDF)
  py make_pdf.py itil --shots    also save one PNG per A4 sheet in build/<doc>/
  py make_pdf.py new reseaux     create docs/reseaux.py from the template

Each document is a file docs/<name>.py that defines DOC (see docs/_template.py).
Exit code 1 if a page overflows (content cut off) or a build fails.
"""
import argparse
import importlib
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DOCS = ROOT / "docs"
OUT = ROOT / "pdf"
BUILD = ROOT / "build"
TEMPLATE = DOCS / "_template.py"

sys.path.insert(0, str(ROOT))


def available():
    return sorted(p.stem for p in DOCS.glob("*.py") if not p.stem.startswith("_"))


def build(name, html_only=False, shots=False):
    doc = importlib.import_module(f"docs.{name}").DOC
    html, n = doc.html()
    work = BUILD / name
    work.mkdir(parents=True, exist_ok=True)
    html_path = work / f"{name}.html"
    html_path.write_text(html, encoding="utf-8")
    if n is not None:
        print(f"[{name}] {n} pages A5 → {(n + 1) // 2} feuilles A4 · {html_path.relative_to(ROOT)}")
    else:
        print(f"[{name}] mise en page en flux (pages calculées au rendu) · {html_path.relative_to(ROOT)}")
    if html_only:
        return True
    from pdfgen import render
    OUT.mkdir(exist_ok=True)
    pdf_path = OUT / doc.pdf
    over = render(html_path, pdf_path, work / "shots" if shots else None)
    if n is None:
        print(f"[{name}] {render.pages} pages A5 → {(render.pages + 1) // 2} feuilles A4")
    print(f"[{name}] débordements : {', '.join(over) if over else 'aucun'}")
    print(f"[{name}] PDF : {pdf_path.relative_to(ROOT)}")
    return not over


def new(name):
    if not re.fullmatch(r"[a-z][a-z0-9_]*", name):
        sys.exit("nom invalide : minuscules, chiffres et _ uniquement (ex. reseaux, big_data)")
    target = DOCS / f"{name}.py"
    if target.exists():
        sys.exit(f"existe déjà : {target.relative_to(ROOT)}")
    shutil.copyfile(TEMPLATE, target)
    print(f"créé : {target.relative_to(ROOT)} → remplis-le puis : py make_pdf.py {name}")


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("names", nargs="*", help="document(s) to build, 'all', or 'new <name>'")
    ap.add_argument("--html", action="store_true", help="write HTML only, skip the PDF")
    ap.add_argument("--shots", action="store_true", help="save PNG screenshots of each sheet")
    a = ap.parse_args()

    docs = available()
    if not a.names:
        print("Documents :", ", ".join(docs) or "(aucun)")
        print("Usage : py make_pdf.py <nom>|all [--html] [--shots] · py make_pdf.py new <nom>")
        return 0
    if a.names[0] == "new":
        if len(a.names) != 2:
            sys.exit("usage : py make_pdf.py new <nom>")
        new(a.names[1])
        return 0

    names = docs if a.names == ["all"] else a.names
    unknown = [n for n in names if n not in docs]
    if unknown:
        sys.exit(f"inconnu : {', '.join(unknown)} · disponibles : {', '.join(docs)}")
    ok = True
    for name in names:
        ok = build(name, a.html, a.shots) and ok
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
