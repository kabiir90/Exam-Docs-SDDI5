# -*- coding: utf-8 -*-
"""Document model + HTML assembly + PDF rendering.

Layout: A4 landscape sheets, each holding two A5 panels (cut/fold → A5 booklet), black & white.
Panel order: cover · table of contents · keyword index · content panels · (notes page if odd).
"""
import re
from pathlib import Path

THEME = Path(__file__).with_name("theme.css")
PAGINATE_JS = Path(__file__).with_name("paginate.js")
CSS = "\n" + THEME.read_text(encoding="utf-8")

NOTES_LINES = 24


class Doc:
    """One printable exam aid.

    title        <title> of the HTML / PDF metadata
    footer       text at the bottom-left of every content panel
    pdf          output file name (written to the output folder)
    cover        HTML of the first panel (see components.COVER)
    notes_footer footer of the blank "Notes" panel (default: footer)
    extra_css    CSS appended after the shared theme, for this document only
    toc_panels   number of A5 pages for the table of contents (raise it when the build reports "TOC: +…px")
    flow         True = panels follow each other on the same page and long blocks continue on the next page
                 (fewer pages to print); False = one panel per A5 page
    break_before panel codes that must start on a new page in flow mode
    """

    def __init__(self, title, footer, pdf, cover, notes_footer=None, extra_css="", toc_panels=1, flow=False, break_before=()):
        self.title = title
        self.footer = footer
        self.notes_footer = notes_footer or footer
        self.pdf = pdf
        self.cover = cover
        self.extra_css = extra_css
        self.toc_panels = toc_panels
        self.flow = flow
        self.break_before = list(break_before)
        self.panels = []   # (code, group, title, html)
        self.index = []    # (keyword, "codes")

    def add(self, code, group, title, html):
        """Add one A5 content panel. code = tab label (e.g. "B3"), group = "B · Section name"."""
        if any(c == code for c, *_ in self.panels):
            raise ValueError(f"duplicate panel code: {code}")
        self.panels.append((code, group, title, html))

    def arrange(self, *codes):
        """Put these panels one after another, in this order, where the FIRST code was.
        Used to interleave each exam subject with its correction: arrange("XS1", "X1", "XS2", "X2")."""
        have = [c for c, *_ in self.panels]
        missing = [c for c in codes if c not in have]
        if missing or len(set(codes)) != len(codes):
            raise ValueError(f"arrange: unknown or repeated codes {missing or codes}")
        moved = {c: p for p in self.panels for c in [p[0]] if c in codes}
        anchor = have.index(codes[0]) - sum(1 for c in have[:have.index(codes[0])] if c in moved)
        rest = [p for p in self.panels if p[0] not in moved]
        self.panels = rest[:anchor] + [moved[c] for c in codes] + rest[anchor:]

    def drop(self, *codes):
        """Remove panels (e.g. an exact duplicate of a subject page)."""
        self.panels = [p for p in self.panels if p[0] not in codes]

    # ------------------------------------------------------------ assembly
    def _toc(self, pageof, part=0):
        size = -(-len(self.panels) // self.toc_panels)
        chunk = self.panels[part * size:(part + 1) * size]
        out, last = [], None
        for j, (code, group, title, _) in enumerate(chunk):
            if group != last:
                cont = j == 0 and part and self.panels[part * size - 1][1] == group
                out.append(f'<span class="grp">{group}{" (suite)" if cont else ""}</span>')
                last = group
            out.append(f'<a href="#{code}"><span class="c">{code}</span><span>{title}</span><span class="n">{self._pg(pageof, code)}</span></a>')
        return f'<div class="toc">{"".join(out)}</div>'

    @staticmethod
    def _pg(pageof, code):
        """Page number now (fixed layout) or a placeholder filled after pagination (flow layout)."""
        return str(pageof.get(code, "?")) if pageof is not None else f'<span data-pg="{code}">?</span>'

    def _idx(self):
        items, letter = [], None
        for k, v in sorted(self.index, key=lambda x: x[0].lower().replace("é", "e").replace("É", "e")):
            L = k[0].upper().replace("É", "E")
            entry = f"<div><span>{k}</span><b>{v.replace('-', '\u2011')}</b></div>"  # « X1-X7 » ne se coupe pas
            if L != letter:  # letter + its first entry stay in the same column
                entry = f'<div class="LG"><div class="L"><span>{L}</span><span></span></div>{entry}</div>'
                letter = L
            items.append(entry)
        return '<div class="idx">' + "".join(items) + "</div>"

    def html(self):
        """Return (full HTML document, number of A5 panels — None in flow mode, known after rendering)."""
        if self.flow:
            return self._html_flow()
        panels = [("", self.cover, True)] + [("TOC", k, False) for k in range(self.toc_panels)] + [("IDX", None, False)]
        panels += [(code, (group, title, html), False) for code, group, title, html in self.panels]
        if len(panels) % 2:
            notes = '<div class="in">' + "".join('<div style="border-bottom:.4pt solid #999;height:7mm"></div>' for _ in range(NOTES_LINES)) + "</div>"
            panels.append(("NOTES", notes, False))
        pageof = {c: i + 1 for i, (c, _, _) in enumerate(panels) if c and c not in ("TOC", "IDX", "NOTES")}

        out = []
        for i, (code, content, bare) in enumerate(panels):
            n = i + 1
            if bare:
                out.append(f'<div class="p">{content}</div>')
                continue
            if code == "TOC":
                inner, tab = self._toc(pageof, content), "§"
                title = "Sommaire" if self.toc_panels == 1 else f"Sommaire ({content + 1}/{self.toc_panels})"
            elif code == "IDX":
                inner, title, tab = '<p class="sm" style="margin-bottom:1.6mm">Mot-clé → <b>code de page</b> (en haut à droite de chaque page).</p>' + self._idx(), "Index rapide par mot-clé", "A–Z"
            elif code == "NOTES":
                out.append(f'<div class="p"><div class="ptitle">Notes</div><div class="tab">N</div>{content}'
                           f'<div class="foot"><span>{self.notes_footer}</span><b>{n}</b></div></div>')
                continue
            else:
                group, title, inner = content
                inner = re.sub(r"\[\[([A-Z0-9]+)\]\]", lambda m: str(pageof.get(m.group(1), "?")), inner)
                tab = code
                title = f'<small>{group.split("·")[0].strip()}</small>{title}'
            out.append(f'<div class="p" id="{code}"><div class="ptitle">{title}</div><div class="tab">{tab}</div>'
                       f'<div class="in">{inner}</div><div class="foot"><span>{self.footer}</span><b>{n}</b></div></div>')
        sheets = "".join(f'<section class="sheet">{out[k]}{out[k + 1]}</section>' for k in range(0, len(out), 2))
        doc = (f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>{self.title}</title>'
               f'<style>{CSS}{self.extra_css}</style></head><body>{sheets}</body></html>')
        return doc, len(panels)


    def _html_flow(self):
        import json
        sub = lambda h: re.sub(r"\[\[([A-Z0-9]+)\]\]", lambda m: self._pg(None, m.group(1)), h)
        fixed = [f'<div class="p">{self.cover}</div>']
        for k in range(self.toc_panels):
            title = "Sommaire" if self.toc_panels == 1 else f"Sommaire ({k + 1}/{self.toc_panels})"
            fixed.append(self._fixed(title, "§", self._toc(None, k), len(fixed) + 1))
        idx = ('<p class="sm" style="margin-bottom:1.6mm">Mot-clé → <b>code</b> de la partie (carré ou bandeau noir).</p>' + self._idx())
        fixed.append(self._fixed("Index rapide par mot-clé", "A–Z", idx, len(fixed) + 1))
        esc = lambda t: t.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")
        arts = "".join(f'<article data-code="{c}" data-group="{esc(g.split("·")[0].strip())}" data-title="{esc(t)}">{sub(h)}</article>'
                       for c, g, t, h in self.panels)
        cfg = json.dumps({"footer": self.footer, "notesFooter": self.notes_footer, "notesLines": NOTES_LINES,
                          "breakBefore": self.break_before}, ensure_ascii=False)
        doc = (f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>{self.title}</title>'
               f'<style>{CSS}{self.extra_css}</style></head><body><div id="book">{"".join(fixed)}</div>'
               f'<div id="src">{arts}</div><script type="application/json" id="cfg">{cfg}</script>'
               f'<script>{PAGINATE_JS.read_text(encoding="utf-8")}</script></body></html>')
        return doc, None

    def _fixed(self, title, tab, inner, n):
        return (f'<div class="p"><div class="ptitle">{title}</div><div class="tab">{tab}</div><div class="in">{inner}</div>'
                f'<div class="foot"><span>{self.footer}</span><b>{n}</b></div></div>')


# ------------------------------------------------------------ rendering
def render(html_path, pdf_path, shots_dir=None):
    """Print the HTML to PDF with Edge (Playwright). Returns the list of panels whose content overflows."""
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch(channel="msedge")
        try:
            pg = b.new_page(viewport={"width": 1123, "height": 794})
            pg.goto(Path(html_path).resolve().as_uri(), wait_until="networkidle")
            pg.evaluate("document.fonts.ready")
            if pg.evaluate("!!document.getElementById('src')"):   # flow layout: wait for the paginator
                pg.wait_for_function("window.__paged === true", timeout=180000)
            render.pages = pg.evaluate("document.querySelectorAll('.p').length")
            over = pg.evaluate("""() => [...document.querySelectorAll('.p')].map((p,i)=>{const c=p.querySelector('.in');
              return c && c.scrollHeight>c.clientHeight+1 ? (p.id||('#'+(i+1)))+': +'+(c.scrollHeight-c.clientHeight)+'px' : null}).filter(Boolean)""")
            if shots_dir:
                Path(shots_dir).mkdir(parents=True, exist_ok=True)
                for i, el in enumerate(pg.query_selector_all(".sheet")):
                    el.screenshot(path=str(Path(shots_dir) / f"s{i + 1:02d}.png"))
            pg.pdf(path=str(pdf_path), width="297mm", height="210mm", print_background=True, prefer_css_page_size=True,
                   margin=dict(top="0", bottom="0", left="0", right="0"), tagged=True)
        finally:
            b.close()
    return over
