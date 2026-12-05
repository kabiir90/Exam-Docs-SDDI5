# -*- coding: utf-8 -*-
"""Document model + HTML assembly + PDF rendering.

Layout: A4 landscape sheets, each holding two A5 panels (cut/fold → A5 booklet), black & white.
Panel order: cover · table of contents · keyword index · content panels · (notes page if odd).
"""
from pathlib import Path

THEME = Path(__file__).with_name("theme.css")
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
    """

    def __init__(self, title, footer, pdf, cover, notes_footer=None, extra_css="", toc_panels=1):
        self.title = title
        self.footer = footer
        self.notes_footer = notes_footer or footer
        self.pdf = pdf
        self.cover = cover
        self.extra_css = extra_css
        self.toc_panels = toc_panels
        self.panels = []   # (code, group, title, html)
        self.index = []    # (keyword, "codes")

    def add(self, code, group, title, html):
        """Add one A5 content panel. code = tab label (e.g. "B3"), group = "B · Section name"."""
        if any(c == code for c, *_ in self.panels):
            raise ValueError(f"duplicate panel code: {code}")
        self.panels.append((code, group, title, html))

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
            out.append(f'<a href="#{code}"><span class="c">{code}</span><span>{title}</span><span class="n">{pageof[code]}</span></a>')
        return f'<div class="toc">{"".join(out)}</div>'

    def _idx(self):
        items, letter = [], None
        for k, v in sorted(self.index, key=lambda x: x[0].lower().replace("é", "e").replace("É", "e")):
            L = k[0].upper().replace("É", "E")
            if L != letter:
                items.append(f'<div class="L"><span>{L}</span><span></span></div>')
                letter = L
            items.append(f"<div><span>{k}</span><b>{v}</b></div>")
        return '<div class="idx">' + "".join(items) + "</div>"

    def html(self):
        """Return (full HTML document, number of A5 panels)."""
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
                tab = code
                title = f'<small>{group.split("·")[0].strip()}</small>{title}'
            out.append(f'<div class="p" id="{code}"><div class="ptitle">{title}</div><div class="tab">{tab}</div>'
                       f'<div class="in">{inner}</div><div class="foot"><span>{self.footer}</span><b>{n}</b></div></div>')
        sheets = "".join(f'<section class="sheet">{out[k]}{out[k + 1]}</section>' for k in range(0, len(out), 2))
        doc = (f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>{self.title}</title>'
               f'<style>{CSS}{self.extra_css}</style></head><body>{sheets}</body></html>')
        return doc, len(panels)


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
