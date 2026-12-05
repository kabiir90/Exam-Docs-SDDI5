# -*- coding: utf-8 -*-
"""Building blocks for page content. Each returns an HTML string styled by theme.css."""


def T(headers, rows, w=None, cls="t"):
    """Table: headers, rows (list of lists), w = column widths in %."""
    cols = "".join(f'<col style="width:{x}%">' for x in w) if w else ""
    th = "".join(f"<th>{h}</th>" for h in headers)
    trs = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<table class="{cls}"><colgroup>{cols}</colgroup><tr>{th}</tr>{trs}</table>'


def BOX(title, body, cls=""):
    """Framed box. cls: "" (outline) · "g" (grey) · "k" (black) · "d" (dashed)."""
    return f'<div class="box {cls}"><div class="bt">{title}</div>{body}</div>'


def UL(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def OL(items):
    return "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"


def H(t):
    """Section heading inside a page."""
    return f"<h3>{t}</h3>"


def KEY(t):
    """« À RETENIR » callout."""
    return f'<div class="key">{t}</div>'


def CHAIN(rows):
    """Row of 7 linked steps: [(label, caption), ...]."""
    return '<div class="chain">' + "".join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in rows) + "</div>"


def GLOSS(rows, w=(21, 79)):
    """Glossary table: [(term, definition), ...], sorted A-Z by the caller."""
    trs = "".join(f"<tr><td>{t}</td><td>{d}</td></tr>" for t, d in rows)
    return (f'<table class="t gl"><colgroup><col style="width:{w[0]}%"><col style="width:{w[1]}%"></colgroup>'
            f"<tr><th>Terme</th><th>Définition clé (à savoir réciter)</th></tr>{trs}</table>")


def PR(name, d):
    """Compact fact sheet: black title bar + [(label, text), ...] rows."""
    rows = "".join(f'<tr><th>{k}</th><td>{v}</td></tr>' for k, v in d)
    return f'<div class="prac"><div class="pn">{name}</div><table>{rows}</table></div>'


def COVER(kicker, year, title, badge, subtitle, boxes, howto_title, howto, legend,
          title_size="46", title_lh=".92", title_ls="-.045", badge_ls="-.03", label="Module"):
    """Front page (first A5 panel).

    title: big module name (use <br> to break) · badge: white-on-black word under it
    boxes: two short HTML blocks (e.g. class + teacher, duration + scale)
    howto: "how to use this document" text · legend: section letters line
    """
    b1, b2 = boxes
    return f"""
<div style="position:absolute;inset:0;padding:12mm 11mm;display:flex;flex-direction:column">
<div style="display:flex;justify-content:space-between;font-size:7pt;font-weight:700;letter-spacing:.14em;text-transform:uppercase">
<span>{kicker}</span><span>{year}</span></div>
<div style="margin-top:20mm;border-top:3pt solid #000;padding-top:4mm;font-size:9pt;font-weight:700;letter-spacing:.2em;text-transform:uppercase">{label}</div>
<div style="font-size:{title_size}pt;font-weight:900;line-height:{title_lh};letter-spacing:{title_ls}em;margin-top:2mm">{title}</div>
<div style="display:inline-block;align-self:flex-start;font-size:40pt;font-weight:900;line-height:1;letter-spacing:{badge_ls}em;margin-top:3mm;background:#000;color:#fff;padding:1mm 4mm 2mm">{badge}</div>
<div style="font-size:11pt;font-weight:600;margin-top:6mm;line-height:1.35">{subtitle}</div>
<div style="margin-top:8mm;display:grid;grid-template-columns:1fr 1fr;gap:2mm;font-size:8pt">
<div style="border:1.2pt solid #000;padding:2mm">{b1}</div>
<div style="border:1.2pt solid #000;padding:2mm">{b2}</div></div>
<div style="margin-top:auto;background:#000;color:#fff;padding:3mm 3.5mm;font-size:8.2pt;line-height:1.45">
<b style="font-size:9pt">{howto_title}</b><br>
{howto}</div>
<div style="margin-top:3mm;font-size:7.5pt;line-height:1.4">{legend}</div>
</div>"""
