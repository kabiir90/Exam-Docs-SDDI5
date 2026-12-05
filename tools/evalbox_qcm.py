# -*- coding: utf-8 -*-
"""Extract questions + correct answers from Evalbox "corrigé" PDFs (correct options are underlined).

  py tools/evalbox_qcm.py OUT.json A.pdf B.pdf ...

Output: [{"src": "A", "n": 1, "part": "TD2,Partie A,…", "q": "…", "ok": ["…"], "ko": ["…"]}, …]
Needs PyMuPDF (pip install pymupdf).
"""
import json
import re
import sys
from pathlib import Path

import pymupdf

SKIP = ("Evalbox", "©Evalbox", "QCM #", "page ", "Informations:", "Légende", "Correct", "Rubrique",
        "dans l", "• Le TD", "à Q10")


def _lines(path):
    """Yield (text, underlined) for every text line, page by page, in reading order."""
    for page in pymupdf.open(path):
        rules = []
        for dr in page.get_drawings():
            for it in dr["items"]:
                if it[0] == "l" and abs(it[1].y - it[2].y) < 0.6 and abs(it[2].x - it[1].x) > 5:
                    rules.append((min(it[1].x, it[2].x), max(it[1].x, it[2].x), it[1].y))
                elif it[0] == "re" and it[1].height < 1.5 and it[1].width > 5:
                    rules.append((it[1].x0, it[1].x1, it[1].y1))
        for b in page.get_text("dict")["blocks"]:
            for ln in b.get("lines", []):
                t = "".join(s["text"] for s in ln["spans"]).strip()
                if t:
                    x0, _, x1, y1 = ln["bbox"]
                    yield t, any(a < x1 and c > x0 + 10 and y1 - 4 < y < y1 + 4 for a, c, y in rules)


def extract(path):
    qs, cur, opt_next = [], None, False
    for t, und in _lines(path):
        if t.startswith(SKIP) or re.fullmatch(r"\d\d/\d\d/\d{4}", t):
            continue
        m = re.match(r"^(\d+)\s+(.*)$", t)
        if m and (cur is None or int(m.group(1)) == cur["n"] + 1):
            cur = {"n": int(m.group(1)), "q": m.group(2), "opts": [], "part": ""}
            qs.append(cur)
            opt_next = False
        elif cur is None:
            continue
        elif "/ Question" in t:
            cur["part"] = t.split("/ Question")[0].strip()
        elif t == "-":
            opt_next = True
        elif t.startswith("- ") or opt_next:
            cur["opts"].append([t[2:] if t.startswith("- ") else t, und])
            opt_next = False
        elif cur["opts"]:
            cur["opts"][-1][0] += " " + t
            cur["opts"][-1][1] = cur["opts"][-1][1] or und
        else:
            cur["q"] += " " + t
    out = []
    for q in qs:
        text = re.sub(r"^Quiz #.*\(Q\d+ à Q\d+\)\s*\.?\s*", "", q["q"]).strip()
        clean = [(re.sub(r"\s*Question \d+$", "", o).strip(), c) for o, c in q["opts"]]
        out.append({"src": Path(path).stem, "n": q["n"], "part": q["part"], "q": text,
                    "ok": [o for o, c in clean if c], "ko": [o for o, c in clean if not c]})
    return out


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    data = [q for f in sys.argv[2:] for q in extract(f)]
    missing = [f"{q['src']}#{q['n']}" for q in data if not q["ok"]]
    Path(sys.argv[1]).write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(data), "questions →", sys.argv[1], "· sans bonne réponse :", missing or "aucune")
