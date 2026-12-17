# -*- coding: utf-8 -*-
"""SCRUM facile : Scrum expliqué très simplement, en français facile + arabe. Build: py make_pdf.py scrum_facile

Public : débutant en Scrum et en français. Chaque notion = explication simple + analogie « comme à un enfant »
+ encadré en arabe + schéma + « à retenir ». Règles conformes au Scrum Guide 2020 et au cours du Pr Said Nouh
(mêmes règles que docs/scrum.py, qui reste l'aide-mémoire complet pour l'examen).
"""
from pdfgen import COVER, Doc, H, KEY, OL, T, UL

DOC = Doc(
    title="SCRUM facile · français + arabe",
    footer="SCRUM facile · FR + العربية",
    pdf="SCRUM_Facile_FR_AR_Comprendre.pdf",
    cover=COVER(
        kicker="Comprendre · réviser · réussir", year="2026 – 2027",
        title="SCRUM<br>FACILE", badge="FR · عربي", title_size="50",
        subtitle="Scrum expliqué très simplement, comme à un enfant · français facile + شرح بالعربية · schémas · vocabulaire anglais / français / arabe · jeux corrigés · phrases toutes faites pour l'examen",
        boxes=("<b>5e année SDDI · parcours GL</b><br>Méthodes Agiles · Pr. Said NOUH", "<b>Sam. 19/12/2026 · 14h – 16h</b><br>2 h · documents autorisés"),
        howto_title="MODE D'EMPLOI",
        howto="Chaque page : <b>explication simple</b> → <b>★ comme à un enfant</b> → <b>encadré en arabe</b> → <b>schéma</b> → <b>À RETENIR</b>. Lis dans l'ordre <b>A → M</b> (plan sur 7 jours en <b>A2</b>). Un mot inconnu ? Va au vocabulaire <b>V</b>. Puis joue aux jeux <b>J</b> et apprends les phrases de l'examen <b>X</b>. Pour aller plus loin : le grand PDF « SCRUM Méthodes Agiles ».",
        legend="<b>A</b> Commencer ici · <b>B</b> Pourquoi l'agilité · <b>C</b> L'équipe · <b>D</b> Les 5 événements · <b>E</b> Les 3 artefacts · <b>F</b> Pratiques et calculs · <b>V</b> Vocabulaire EN · FR · AR · <b>J</b> Jeux corrigés · <b>X</b> Réussir l'examen · <b>M</b> Résumés",
    ),
    extra_css="""
svg.dg{display:block;width:100%;height:auto;margin:.4mm 0 1.6mm}
svg.dg text{font-family:"Segoe UI",Tahoma,Arial,sans-serif}
.ar{direction:rtl;text-align:right;border:.8pt solid #000;border-right:3pt solid #000;border-radius:1mm;padding:1mm 2mm;margin:0 0 1.6mm;
 font-family:"Segoe UI",Tahoma,Arial,sans-serif;font-size:8.3pt;line-height:1.5;background:#f6f6f6}
.ar .art{font-weight:800;font-size:7.4pt;margin-bottom:.3mm}
.ar p{margin:0 0 .6mm}
.ar ul,.ar ol{padding-left:0;padding-right:5mm;margin:0}
.ar ol{list-style-type:arabic-indic}
.ar [dir=ltr]{unicode-bidi:isolate}
.a{direction:rtl;text-align:right;font-family:"Segoe UI",Tahoma,Arial,sans-serif;font-size:7.6pt;line-height:1.3}
.kid{border:1pt dashed #000;border-radius:2.4mm;padding:1mm 2mm;margin:0 0 1.6mm;font-size:7.7pt;line-height:1.35}
.kid:before{content:"★ COMME À UN ENFANT  ";font-weight:900;font-size:6.6pt;letter-spacing:.05em}
table.vo td{font-size:6.9pt;line-height:1.17;padding:.3mm 1mm}
table.vo td .a{font-size:7.4pt}
table.ct td{font-size:6.9pt;line-height:1.2;padding:.35mm 1mm}
.toc a{padding:.08mm 0 !important}
.calc{font-family:Consolas,"Courier New",monospace;font-size:7pt;background:#efefef;padding:1mm 1.6mm;margin:0 0 1.6mm;line-height:1.35}
""",
)
add = DOC.add


# ------------------------------------------------------------------ helpers
def AR(t, title="بالعربية · شرح بسيط"):
    """Encadré en arabe (de droite à gauche)."""
    return f'<div class="ar"><div class="art">{title}</div>{t}</div>'


def KID(t):
    """Analogie très simple."""
    return f'<div class="kid">{t}</div>'


def a(t):
    """Cellule de tableau en arabe."""
    return f'<div class="a">{t}</div>'


def VOC(rows):
    return T(["Anglais (Guide)", "Français", "العربية", "Sens très simple"],
             [[f"<b>{e}</b>", f, a(r), s] for e, f, r, s in rows], [21, 22, 22, 35], cls="t vo")


ARROW = ('<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
         '<path d="M0,0 L10,5 L0,10 z" fill="#000"/></marker></defs>')


def _txt(cx, cy, lines, fs=9, bold_first=False, fg="#000"):
    out, n = [], len(lines)
    for i, t in enumerate(lines):
        y = cy + (i - (n - 1) / 2) * (fs + 2) + fs / 3
        fw = "800" if (bold_first and i == 0) else "400"
        out.append(f'<text x="{cx}" y="{y:.1f}" text-anchor="middle" font-size="{fs}" font-weight="{fw}" fill="{fg}">{t}</text>')
    return "".join(out)


def _rect(cx, cy, w, h, lines, fill="#fff", fg="#000", bold_first=True, fs=8.6, dash=False, rx=0):
    d = ' stroke-dasharray="4 3"' if dash else ""
    return (f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="#000" stroke-width="1.3"{d}/>'
            + _txt(cx, cy, lines, fs, bold_first, fg))


def _ar(d, label="", lx=0, ly=0, anchor="middle", dash=False):
    ds = ' stroke-dasharray="4 3"' if dash else ""
    s = f'<path d="{d}" fill="none" stroke="#000" stroke-width="1.3"{ds} marker-end="url(#ah)"/>'
    if label:
        s += f'<text x="{lx}" y="{ly}" font-size="8" font-weight="700" text-anchor="{anchor}">{label}</text>'
    return s


def _t(x, y, t, fs=8.4, w="400", anchor="start"):
    return f'<text x="{x}" y="{y}" font-size="{fs}" font-weight="{w}" text-anchor="{anchor}">{t}</text>'


def _svg(w, h, body):
    return f'<svg class="dg" viewBox="0 0 {w} {h}">{ARROW}{body}</svg>'


# ------------------------------------------------------------------ schémas
def _pizza_growth():
    feats = ["voir le menu", "commander", "payer en ligne", "suivre la livraison"]
    b = ""
    for i in range(4):
        lines = [f"Sprint {i + 1}"] + ["✔ " + f for f in feats[:i + 1]]
        h = 16 + 12 * (i + 1)
        cx = 66 + i * 128
        b += _rect(cx, 92 - h / 2, 112, h, lines, "#fff" if i < 3 else "#e6e6e6", fs=8.4, rx=4)
        if i < 3:
            b += _ar(f"M{cx + 57},{84} L{cx + 70},{84}")
    b += _t(260, 108, "À la fin de chaque Sprint : un morceau qui MARCHE → Karim l'essaie et donne son avis", 8.4, "700", "middle")
    return _svg(520, 114, b)


def _cascade_agile():
    b = _t(4, 12, "CASCADE", 9, "900")
    steps = ["Besoins", "Conception", "Code", "Tests", "Livraison"]
    for i, s in enumerate(steps):
        cx, cy = 60 + i * 100, 28 + i * 15
        b += _rect(cx, cy, 88, 20, [s], "#fff", fs=8.4)
        if i < 4:
            b += _ar(f"M{cx + 30},{cy + 10} L{cx + 30},{cy + 15} L{cx + 54},{cy + 15}")
    b += _t(300, 118, "Le client voit le produit seulement à la FIN → « effet tunnel », surprises", 8.2, "700", "middle")
    b += _t(4, 138, "AGILE (Scrum)", 9, "900")
    items = [["Sprint 1", "menu"], ["Sprint 2", "+ commande"], ["Sprint 3", "+ paiement"], ["Sprint 4", "+ livraison"]]
    for i, it in enumerate(items):
        cx = 110 + i * 110
        b += _rect(cx, 156, 96, 26, it, "#e6e6e6", fs=8.4)
        if i < 3:
            b += _ar(f"M{cx + 48},156 L{cx + 61},156")
    b += _t(275, 184, "À chaque Sprint : un produit qui marche + l'avis du client → on ajuste", 8.2, "700", "middle")
    return _svg(520, 190, b)


def _temple():
    b = '<polygon points="50,42 260,6 470,42" fill="#000"/>'
    b += _txt(260, 31, ["EMPIRISME + LEAN"], 9.5, True, "#fff")
    for cx, l in ((120, ["TRANSPARENCE", "tout est visible", "الشفافية"]), (260, ["INSPECTION", "regarder souvent", "الفحص"]),
                  (400, ["ADAPTATION", "corriger vite", "التكيّف"])):
        b += _rect(cx, 80, 104, 66, l, "#fff", fs=8.6)
    b += _rect(260, 130, 440, 26, ["5 VALEURS : Engagement · Concentration · Ouverture · Respect · Courage"], "#e6e6e6", fs=8.6)
    return _svg(520, 146, b)


def _team():
    b = '<rect x="20" y="8" width="360" height="146" rx="14" fill="#fff" stroke="#000" stroke-width="1.6"/>'
    b += _t(200, 24, "SCRUM TEAM · ≤ 10 personnes · sans chef", 9, "800", "middle")
    for cx, r, l in ((90, 40, ["Product Owner", "QUOI ?", "مالك المنتج"]), (195, 40, ["Scrum Master", "COACH", "المدرّب"]),
                     (305, 48, ["Developers", "COMMENT ?", "المطوّرون"])):
        b += f'<circle cx="{cx}" cy="{88}" r="{r}" fill="#efefef" stroke="#000" stroke-width="1.3"/>' + _txt(cx, 88, l, 8.6, True)
    b += _rect(455, 81, 120, 66, ["Parties prenantes", "clients, utilisateurs,", "direction", "الأطراف المعنية"], "#fff", fs=8.2, dash=True)
    b += _ar("M382,74 L393,74", "") + _ar("M393,92 L382,92")
    b += _t(455, 130, "↔ à la Sprint Review", 8, "700", "middle")
    return _svg(520, 160, b)


def _cycle():
    b = _rect(48, 100, 80, 74, ["PRODUCT", "BACKLOG", "liste", "ordonnée"], "#fff", fs=8.4)
    b += _ar("M88,100 L108,100")
    b += _rect(148, 100, 78, 40, ["SPRINT", "PLANNING ≤ 8 h"], "#000", "#fff", fs=8.2)
    b += _ar("M187,100 L205,100")
    b += _rect(242, 100, 72, 58, ["SPRINT", "BACKLOG", "+ Sprint Goal"], "#fff", fs=8.2)
    b += _ar("M278,100 L298,100")
    b += '<circle cx="348" cy="100" r="48" fill="#fff" stroke="#000" stroke-width="1.4" stroke-dasharray="5 3"/>'
    b += _txt(348, 104, ["SPRINT", "1 à 4 semaines"], 8.6, True)
    b += '<circle cx="348" cy="30" r="19" fill="#e6e6e6" stroke="#000" stroke-width="1.2"/>' + _txt(348, 30, ["Daily", "15 min"], 7.8, True)
    b += _ar("M366,36 C392,46 392,60 378,62") + _t(394, 30, "chaque jour", 7.6, "700")
    b += _ar("M396,100 L414,100")
    b += _rect(460, 100, 88, 46, ["INCREMENT", "utilisable", "(DoD ✔)"], "#e6e6e6", fs=8.2)
    b += _ar("M460,123 L460,154")
    b += _rect(460, 172, 96, 34, ["SPRINT REVIEW", "≤ 4 h"], "#000", "#fff", fs=8.2)
    b += _ar("M412,172 L384,172")
    b += _rect(330, 172, 104, 34, ["RETROSPECTIVE", "≤ 3 h"], "#000", "#fff", fs=8.2)
    b += _ar("M278,172 L48,172 L48,139")
    b += _t(160, 166, "le Sprint suivant commence tout de suite ↺", 8, "700", "middle")
    return _svg(520, 196, b)


def _timeboxes():
    rows = [("Sprint Planning", 8, "8 h"), ("Sprint Review", 4, "4 h"), ("Sprint Retrospective", 3, "3 h"), ("Daily Scrum", .25, "15 min (chaque jour)")]
    b = ""
    for i, (n, hrs, lab) in enumerate(rows):
        y = 6 + i * 24
        b += _t(4, y + 13, n, 8.6, "700")
        b += f'<rect x="132" y="{y}" width="{hrs * 40}" height="18" fill="{"#000" if i < 3 else "#888"}"/>'
        b += _t(138 + hrs * 40, y + 13, lab, 8.6, "700")
    b += _t(4, 112, "Le Sprint lui-même : 1 mois maximum. Durées maximales pour un Sprint d'1 mois.", 8.2, "400")
    return _svg(520, 118, b)


def _artefacts():
    b = ""
    for cx, top, bot in ((90, ["PRODUCT BACKLOG", "قائمة المنتج"], ["Product Goal", "هدف المنتج"]),
                         (260, ["SPRINT BACKLOG", "قائمة السبرينت"], ["Sprint Goal", "هدف السبرينت"]),
                         (430, ["INCREMENT", "الزيادة"], ["Definition of Done", "تعريف المنجز"])):
        b += _rect(cx, 26, 156, 36, top, "#000", "#fff", fs=8.8)
        b += _ar(f"M{cx},45 L{cx},68") + _t(cx + 6, 60, "engagement", 7.6, "700")
        b += _rect(cx, 88, 156, 36, bot, "#e6e6e6", fs=8.8)
    return _svg(520, 110, b)


def _story_card():
    b = '<rect x="6" y="6" width="248" height="98" rx="6" fill="#fff" stroke="#000" stroke-width="1.4"/>'
    b += '<rect x="266" y="6" width="248" height="98" rx="6" fill="#efefef" stroke="#000" stroke-width="1.4"/>'
    for i, (t, w) in enumerate((("RECTO : la carte", "900"), ("En tant que client,", "700"), ("je veux commander une pizza en ligne,", "400"),
                                ("afin de ne pas attendre au téléphone.", "400"), ("Taille : 5 points · Priorité : Must", "700"))):
        b += _t(16, 22 + i * 18, t, 8.6, w)
    for i, (t, w) in enumerate((("VERSO : critères d'acceptation", "900"), ("Étant donné un panier avec 1 pizza,", "400"),
                                ("lorsque je valide la commande,", "400"), ("alors je reçois un numéro de commande", "400"), ("et la pizzeria voit ma commande.", "400"))):
        b += _t(276, 22 + i * 18, t, 8.6, w)
    return _svg(520, 110, b)


def _cards():
    vals = ["0", "1", "2", "3", "5", "8", "13", "20", "40", "100", "?", "pause"]
    b = ""
    for i, v in enumerate(vals):
        x = 6 + i * 43
        b += f'<rect x="{x}" y="4" width="36" height="48" rx="4" fill="{"#fff" if i % 2 else "#efefef"}" stroke="#000" stroke-width="1.2"/>'
        b += _t(x + 18, 33, v, 13 if len(v) < 4 else 8.5, "800", "middle")
    return _svg(520, 58, b)


def _burndown():
    ox, oy = 52, 140
    X = lambda d: ox + d * 42
    Y = lambda p: oy - p * 3
    b = f'<path d="M{ox},{Y(44)} L{ox},{oy} L{X(10) + 10},{oy}" fill="none" stroke="#000" stroke-width="1.3"/>'
    for d in range(0, 11, 2):
        b += _t(X(d), oy + 12, str(d), 8, "400", "middle")
    for p in (0, 10, 20, 30, 40):
        b += _t(ox - 6, Y(p) + 3, str(p), 8, "400", "end")
    b += _t(X(10) + 8, oy + 24, "jours du Sprint →", 8, "700", "end")
    b += _t(ox - 44, 12, "points restants", 8, "700")
    b += f'<path d="M{X(0)},{Y(40)} L{X(10)},{Y(0)}" stroke="#000" stroke-width="1.2" stroke-dasharray="5 4" fill="none"/>'
    real = [40, 38, 36, 36, 30, 28, 24, 20, 14, 8, 2]
    pts = " ".join(f"{X(d)},{Y(p)}" for d, p in enumerate(real))
    b += f'<polyline points="{pts}" fill="none" stroke="#000" stroke-width="2.4"/>'
    b += _t(330, 22, "- - - ligne idéale", 8.2, "700") + _t(330, 36, "——  travail réel restant", 8.2, "700")
    b += _t(X(3) + 4, Y(36) - 6, "plat = bloqué !", 8, "700", "middle")
    b += _t(X(7), Y(2) - 2, "fin du Sprint : il reste 2 points →", 8, "700", "end")
    return _svg(520, 172, b)


def _kanban():
    b = ""
    cols = [("À FAIRE", ["Avis clients", "Fidélité"]), ("EN COURS (max 3)", ["Paiement", "Suivi livraison"]), ("TERMINÉ", ["Menu", "Commande"])]
    for i, (h, cards) in enumerate(cols):
        x = 8 + i * 170
        b += f'<rect x="{x}" y="4" width="160" height="84" fill="#fff" stroke="#000" stroke-width="1.3"/>'
        b += f'<rect x="{x}" y="4" width="160" height="16" fill="#000"/>' + _t(x + 80, 16, h, 8.4, "800", "middle").replace('font-weight="800"', 'font-weight="800" fill="#fff"')
        for j, c in enumerate(cards):
            b += _rect(x + 80, 38 + j * 28, 120, 22, [c], "#efefef", fs=8.4, bold_first=False, rx=3)
    return _svg(520, 94, b)


def _mindmap():
    boxes = [(96, 30, 182, 44, ["3 RESPONSABILITÉS", "Product Owner · Scrum Master", "Developers"]),
             (424, 30, 182, 44, ["5 ÉVÉNEMENTS", "Sprint · Planning · Daily", "Review · Rétrospective"]),
             (90, 106, 170, 38, ["3 ARTEFACTS", "Product Backlog · Sprint", "Backlog · Increment"]),
             (430, 106, 170, 38, ["3 ENGAGEMENTS", "Product Goal · Sprint Goal", "Definition of Done"]),
             (96, 180, 182, 40, ["3 PILIERS", "Transparence · Inspection", "Adaptation"]),
             (424, 180, 182, 40, ["5 VALEURS", "Engagement · Concentration", "Ouverture · Respect · Courage"]),
             (260, 152, 150, 28, ["TIMEBOX", "1 mois · 8 h · 15 min · 4 h · 3 h"])]
    b = "".join(f'<line x1="260" y1="106" x2="{x}" y2="{y}" stroke="#000" stroke-width="1.2"/>' for x, y, *_ in boxes)
    b += '<ellipse cx="260" cy="106" rx="56" ry="24" fill="#000"/>' + _txt(260, 106, ["SCRUM", "سكرام"], 10, True, "#fff")
    for x, y, w, h, l in boxes:
        b += _rect(x, y, w, h, l, "#fff" if "ÉVÉNEMENTS" not in l[0] else "#e6e6e6", fs=8.2)
    return _svg(520, 206, b)


# =================================================================== A commencer ici
A_ = "A · Commencer ici"
add("A1", A_, "Scrum en une histoire : la pizzeria de Karim", f"""
<p>Karim a une pizzeria. Il veut une <b>application</b> pour que ses clients commandent des pizzas sur leur téléphone. Au lieu de tout construire pendant un an puis de tout livrer à la fin (dangereux : et si ça ne lui plaît pas ?), l'équipe construit l'appli <b>petit morceau par petit morceau</b>. Chaque période de 2 semaines s'appelle un <b>Sprint</b>.</p>
{_pizza_growth()}
{T(["Personnage", "Rôle dans Scrum", "Il fait quoi ?", "بالعربية"], [
 ["<b>Karim</b>, le patron", "Partie prenante (client)", "Essaie l'appli et donne son avis", a("صاحب المصلحة: يجرّب ويعطي رأيه")],
 ["<b>Sara</b>", "Product Owner", "Décide <b>QUOI</b> construire et dans quel <b>ordre</b>", a("مالكة المنتج: تقرّر ماذا نصنع أولاً")],
 ["<b>Youssef</b>", "Scrum Master", "Le <b>coach</b> : aide l'équipe à bien travailler", a("المدرّب: يساعد الفريق ويزيل العوائق")],
 ["<b>Ali, Hind, Omar, Lina, Reda</b>", "Developers", "Construisent l'appli, décident <b>COMMENT</b>", a("المطوّرون: يبنون التطبيق")]], [22, 20, 32, 26], cls="t ct")}
{AR("<p>تخيّل أن كريم يملك مطعم بيتزا ويريد تطبيقاً لطلب البيتزا بالهاتف. بدل أن يعمل الفريق سنة كاملة ثم يسلّم كل شيء في النهاية (وهذا خطير: ربما لا يعجبه!)، يبني الفريق التطبيق <b>قطعةً بعد قطعة</b>. كل أسبوعين يسمّى <b>سبرينت (Sprint)</b>. في نهاية كل سبرينت يحصل كريم على جزء صغير <b>يعمل فعلاً</b> (مثلاً: رؤية قائمة البيتزا)، فيجرّبه ويعطي رأيه، ثم يعدّل الفريق ما سيصنعه بعد ذلك.</p>")}
{KEY("Scrum = construire PETIT, montrer SOUVENT, s'améliorer TOUJOURS. Nous suivrons Karim et son équipe dans tout ce PDF.")}
""")

add("A2", A_, "Ton examen SCRUM · comment utiliser ce PDF · plan 7 jours", f"""
{T(["Partie de l'examen (S1 2026-27)", "Points", "Ce qu'on te demande", "Page ici"], [
 ["<b>I</b> Vrai / Faux <b>justifié</b>", "4", "Dire V ou F <b>et</b> donner la règle de Scrum", "J2, X2"],
 ["<b>II</b> Étude de cas", "8", "Écrire un Product Goal, des user stories, un ordre, une DoD, un Sprint Goal", "E, F1, J3"],
 ["<b>III</b> Calculs", "4", "Vélocité moyenne, nombre de Sprints, burndown", "F3, J3"],
 ["<b>IV</b> Situations « vous êtes Scrum Master »", "4", "Que fais-tu ? Pourquoi ? (règle + valeur)", "C3, J1, X1"]], [32, 8, 44, 16], cls="t ct")}
<p class="sm">2 h · documents <b>autorisés</b> (d'après le sujet 2026-27) → imprime ce PDF et le grand PDF. Mais le jour J, tu n'auras pas le temps de chercher : il faut <b>comprendre avant</b>.</p>
{H("Comment lire une page")}
{UL(["<b>Texte simple</b> en français : l'idée.", "<b>★ Comme à un enfant</b> : une image de la vie de tous les jours.",
 "<b>Encadré arabe</b> : la même idée en arabe.", "<b>Schéma</b> : à redessiner de mémoire.", "<b>À RETENIR</b> : la phrase à savoir par cœur."])}
{AR("<p><b>خطة المراجعة في 7 أيام</b> (الامتحان يوم السبت 19/12 من 14:00 إلى 16:00):</p>"
 + OL(["اليوم 1: الجزء A و B (لماذا أجايل؟)", "اليوم 2: الجزء C (الفريق والأدوار)", "اليوم 3: الجزء D (الأحداث الخمسة)",
       "اليوم 4: الجزء E و F (القطع الثلاث والحسابات)", "اليوم 5: المفردات V + الألعاب J", "اليوم 6: الجزء X (طريقة الإجابة) + الامتحان المصحَّح في الملف الكبير",
       "اليوم 7: الملخّص M وأعِد الألعاب بدون النظر إلى الأجوبة"])
 + "<p>الامتحان بالوثائق، لكن لا وقت للبحث: يجب أن <b>تفهم مسبقاً</b>. وكل جواب يجب أن يكون <b>مبرَّراً</b> بقاعدة من سكرام.</p>")}
{KEY("Au prof, une réponse sans justification ne vaut presque rien. Toujours : réponse + règle de Scrum + conséquence.")}
""")

# =================================================================== B pourquoi l'agilité
B_ = "B · Pourquoi l'agilité ?"
add("B1", B_, "Avant Scrum : la cascade contre l'agilité", f"""
<p>Avant, on construisait un logiciel en <b>cascade</b> : une étape après l'autre, et on livre <b>une seule fois</b>, à la fin. Problème : le client découvre le produit trop tard. En <b>agile</b>, on travaille en <b>cycles courts</b> et on livre souvent un produit qui marche.</p>
{_cascade_agile()}
{T(["Mot", "Sens simple", "Exemple"], [
 ["<b>Incrémental</b>", "On <b>ajoute</b> un morceau après l'autre", "Une maison construite pièce par pièce"],
 ["<b>Itératif</b>", "On <b>refait et on améliore</b> en plusieurs tours", "Un dessin : brouillon, puis on corrige, puis on colorie"],
 ["<b>Effet tunnel</b>", "Le client ne voit rien pendant longtemps", "Cascade : 1 an sans rien voir"]], [18, 42, 40], cls="t ct")}
{KID("Tu prépares un gâteau pour l'anniversaire de ta petite sœur. En <b>cascade</b>, tu travailles en secret pendant 3 jours… et le jour J elle dit : « je déteste le chocolat ! ». En <b>agile</b>, tu lui fais goûter un petit morceau chaque jour et tu changes la recette à temps.")}
{AR("<p><b>النموذج الشلالي (Cascade)</b>: نقوم بالمراحل واحدة بعد الأخرى: المتطلبات ← التصميم ← البرمجة ← الاختبار ← التسليم. الزبون لا يرى المنتج إلا في النهاية، وقد يكتشف متأخراً أنه ليس ما يريده (هذا يسمّى «تأثير النفق»).</p>"
 "<p><b>أجايل (Agile)</b>: نعمل في دورات قصيرة، وفي نهاية كل دورة نسلّم جزءاً صغيراً يعمل، نأخذ رأي الزبون، ثم نعدّل. <b>تزايدي</b>: نضيف قطعة بعد قطعة · <b>تكراري</b>: نعيد ونحسّن.</p>")}
{KEY("Agile = livrer tôt et souvent un produit qui marche, pour avoir l'avis du client et changer à temps.")}
""")

add("B2", B_, "Le Manifeste agile : 4 valeurs et 12 principes", f"""
<p class="sm"><b>2001</b>, à Snowbird (USA) : <b>17 experts</b> écrivent le Manifeste agile. Il dit ce qui est le plus important.</p>
{T(["Les 4 valeurs", "En clair", "بالعربية"], [
 ["Les <b>individus et leurs interactions</b> plus que les processus et les outils", "Parler ensemble vaut mieux que suivre un outil à la lettre", a("الأفراد والتواصل بينهم أهمّ من الإجراءات والأدوات")],
 ["Un <b>logiciel qui fonctionne</b> plus qu'une documentation exhaustive", "Un produit qui marche vaut mieux que 200 pages", a("برنامج يعمل أهمّ من توثيق شامل")],
 ["La <b>collaboration avec le client</b> plus que la négociation du contrat", "Travailler AVEC le client, pas contre lui", a("التعاون مع الزبون أهمّ من التفاوض على العقد")],
 ["L'<b>adaptation au changement</b> plus que le suivi d'un plan", "Si le besoin change, on change le plan", a("التكيّف مع التغيير أهمّ من اتّباع الخطة")]], [40, 32, 28], cls="t ct")}
<p class="xs"><b>Piège :</b> « plus que » ≠ « à la place de ». Les éléments de droite (outils, documentation…) restent utiles, mais ceux de gauche sont plus importants.</p>
{T(["N°", "Les 12 principes en une ligne", "بالعربية"], [
 ["1", "Satisfaire le client en livrant <b>tôt et souvent</b> de la valeur", a("إرضاء الزبون بتسليم مبكر ومستمر")],
 ["2", "<b>Accepter les changements</b>, même tard", a("قبول التغيير ولو متأخراً")],
 ["3", "Livrer souvent (toutes les <b>quelques semaines</b>)", a("التسليم كل بضعة أسابيع")],
 ["4", "Métier et développeurs travaillent <b>ensemble chaque jour</b>", a("أهل المهنة والمطوّرون يعملون معاً يومياً")],
 ["5", "Des personnes <b>motivées</b>, à qui on fait confiance", a("أشخاص متحمّسون نثق بهم")],
 ["6", "Parler <b>face à face</b>", a("الحوار وجهاً لوجه")],
 ["7", "Un logiciel qui marche = la vraie <b>mesure du progrès</b>", a("البرنامج الذي يعمل هو مقياس التقدّم")],
 ["8", "Un <b>rythme soutenable</b> (pas d'épuisement)", a("وتيرة عمل يمكن الاستمرار عليها")],
 ["9", "<b>Excellence technique</b> et bonne conception", a("الجودة التقنية والتصميم الجيد")],
 ["10", "<b>Simplicité</b> : ne pas faire le travail inutile", a("البساطة: لا نعمل ما لا فائدة منه")],
 ["11", "Équipes <b>auto-organisées</b>", a("فرق تنظّم نفسها بنفسها")],
 ["12", "<b>S'améliorer</b> régulièrement (rétrospective)", a("التحسين المنتظم لطريقة العمل")]], [6, 58, 36], cls="t ct")}
{KEY("4 valeurs + 12 principes · 2001 · Snowbird · 17 experts.")}
""")

add("B3", B_, "Empirisme : 3 piliers et 5 valeurs", f"""
<p><b>Empirisme</b> = on apprend en <b>essayant</b> et en <b>regardant le résultat</b> ; on décide avec ce qu'on <b>observe</b>, pas en devinant. Scrum utilise aussi le <b>Lean</b> : enlever tout ce qui ne sert à rien (le gaspillage). Scrum est fait pour les <b>problèmes complexes</b> (plus d'inconnu que de connu).</p>
{_temple()}
{T(["Pilier", "★ En cuisine", "Dans Scrum"], [
 ["<b>Transparence</b>", "La recette est affichée au mur : tout le monde la voit", "Backlogs, DoD, avancement visibles pour tous"],
 ["<b>Inspection</b>", "On goûte la sauce souvent", "Les 5 événements = moments pour regarder"],
 ["<b>Adaptation</b>", "Trop salé ? On corrige tout de suite", "On change le plan dès qu'on voit un écart"]], [18, 42, 40], cls="t ct")}
{T(["Valeur", "Je fais quoi ?", "العربية"], [
 ["<b>Engagement</b>", "Je tiens mes promesses envers l'équipe", a("الالتزام")], ["<b>Concentration</b>", "Je travaille sur l'objectif du Sprint, pas sur autre chose", a("التركيز")],
 ["<b>Ouverture</b>", "Je dis la vérité sur le travail et les problèmes", a("الانفتاح")], ["<b>Respect</b>", "Je fais confiance aux autres, compétents et indépendants", a("الاحترام")],
 ["<b>Courage</b>", "J'ose dire « non » ou dire qu'il y a un problème", a("الشجاعة")]], [20, 62, 18], cls="t ct")}
{AR("<p><b>التجريبية</b>: نتعلّم من التجربة، ونأخذ القرارات بناءً على ما نراه فعلاً لا على التخمين. الأعمدة الثلاثة: <b>الشفافية</b> (كل شيء واضح للجميع) · <b>الفحص</b> (ننظر كثيراً إلى العمل) · <b>التكيّف</b> (نصحّح بسرعة). القيم الخمس: الالتزام · التركيز · الانفتاح · الاحترام · الشجاعة.</p>")}
{KEY("3 piliers : Transparence · Inspection · Adaptation. 5 valeurs : Engagement · Concentration · Ouverture · Respect · Courage.")}
""")

# =================================================================== C équipe
C_ = "C · L'équipe Scrum"
add("C1", C_, "La Scrum Team : une petite équipe sans chef", f"""
<p>Une Scrum Team = <b>1 Product Owner + 1 Scrum Master + des Developers</b>, en général <b>10 personnes ou moins</b>. Elle est responsable de livrer à chaque Sprint un morceau utile du produit.</p>
{_team()}
{T(["Mot du Guide", "Sens simple", "العربية"], [
 ["<b>Pluridisciplinaire</b> (cross-functional)", "L'équipe a <b>toutes les compétences</b> pour finir le travail", a("متعدّد التخصصات")],
 ["<b>Autogérée</b> (self-managing)", "Elle décide <b>seule</b> qui fait quoi, quand et comment", a("يسيّر نفسه بنفسه")],
 ["<b>Pas de hiérarchie</b>", "Pas de chef à l'intérieur de l'équipe", a("لا رئيس داخل الفريق")],
 ["<b>Pas de sous-équipes</b>", "Pas d'« équipe test » ou d'« équipe design » à part", a("لا فرق صغيرة منفصلة")],
 ["<b>Redevable</b> (accountable)", "Doit répondre du résultat", a("مسؤول ومحاسَب")]], [30, 48, 22], cls="t ct")}
{KID("On construit une cabane. <b>Sara (PO)</b> dit : « d'abord la porte, puis le toit, la fenêtre plus tard ». Les enfants (<b>Developers</b>) décident eux-mêmes qui scie et qui cloue. <b>Youssef (SM)</b> ne construit pas à leur place : il leur apprend à bien travailler ensemble et enlève les cailloux du chemin.")}
{AR("<p>فريق سكرام = <b>مالك منتج واحد + سكرام ماستر واحد + مطوّرون</b>، عادةً <b>10 أشخاص أو أقل</b>. الفريق <b>متعدّد التخصصات</b> (فيه كل المهارات اللازمة) و<b>يسيّر نفسه بنفسه</b>. لا يوجد رئيس داخل الفريق، ولا فرق صغيرة منفصلة. الجميع مسؤول معاً.</p>")}
{KEY("Scrum Team = 1 PO + 1 SM + Developers · ≤ 10 · pluridisciplinaire · autogérée · ni chef ni sous-équipe.")}
""")

add("C2", C_, "Le Product Owner : celui qui décide QUOI", f"""
{T(["Le Product Owner…", "Détail"], [
 ["est <b>une seule personne</b>", "Pas un comité. Il peut représenter les besoins de plusieurs personnes."],
 ["veut <b>maximiser la valeur</b>", "Faire le produit le plus utile possible pour les clients."],
 ["gère le <b>Product Backlog</b>", "(1) définir et expliquer le <b>Product Goal</b> · (2) créer et expliquer les éléments · (3) les <b>ordonner</b> · (4) rendre le backlog <b>visible et compris</b>."],
 ["peut <b>déléguer</b>", "Il peut demander à d'autres d'écrire des éléments, mais il <b>reste responsable</b>."],
 ["est le <b>seul</b> à pouvoir <b>annuler un Sprint</b>", "Seulement si le Sprint Goal devient inutile (obsolète)."],
 ["doit être <b>respecté</b>", "Pour changer le backlog, il faut <b>convaincre le PO</b>."]], [32, 68], cls="t ct")}
{T(["Il ne fait PAS…", "Qui le fait ?"], [["Dire aux Developers <b>comment</b> coder", "Les Developers"], ["Décider <b>combien</b> de travail entre dans le Sprint", "Les Developers"],
 ["Ajouter du travail de force au milieu du Sprint", "Personne : on négocie sans casser le Sprint Goal"]], [60, 40], cls="t ct")}
{KID("Le PO, c'est la personne qui écrit la <b>liste des courses</b> et met en haut ce qui est le plus important : le lait et le pain avant les bonbons. Il dit <b>QUOI</b> acheter et <b>POURQUOI</b>, mais pas par quel chemin aller au magasin.")}
{AR("<p>مالك المنتج <b>شخص واحد</b> (وليس لجنة). مهمّته أن يجعل المنتج <b>ذا أكبر قيمة</b> ممكنة. هو المسؤول عن <b>قائمة المنتج</b>: يحدّد هدف المنتج، يكتب العناصر ويشرحها، يرتّبها حسب الأهمية، ويجعلها واضحة للجميع. يمكنه أن يطلب من غيره كتابة بعض العناصر لكنه <b>يبقى المسؤول</b>. هو <b>الوحيد</b> الذي يستطيع إلغاء السبرينت. يقرّر <b>ماذا</b> و<b>لماذا</b>، لا <b>كيف</b>.</p>")}
{KEY("PO = une personne · valeur · Product Backlog (Product Goal, éléments, ORDRE) · peut déléguer mais reste responsable · seul à annuler un Sprint.")}
""")

add("C3", C_, "Le Scrum Master : le coach qui aide", f"""
<p>Le Scrum Master est responsable de l'<b>efficacité</b> de la Scrum Team. C'est un <b>leader au service</b> de l'équipe : il aide, il apprend, il protège. Il n'est <b>pas</b> le chef.</p>
{T(["Il aide…", "Comment ?"], [
 ["<b>l'équipe</b>", "Coacher l'autogestion et la pluridisciplinarité · aider à créer des Increments qui respectent la DoD · <b>faire retirer les obstacles</b> · veiller à ce que les événements aient lieu, soient utiles et respectent leur durée"],
 ["<b>le Product Owner</b>", "Techniques pour définir le Product Goal et gérer le Product Backlog · faciliter la collaboration avec les parties prenantes"],
 ["<b>l'organisation</b>", "Former et coacher l'entreprise à Scrum · enlever les barrières entre l'équipe et les parties prenantes"]], [20, 80], cls="t ct")}
{T(["✘ Le SM ne fait pas", "✔ Le SM fait plutôt"], [
 ["Donner des ordres, distribuer les tâches", "Poser des questions pour que l'équipe trouve sa solution"],
 ["Être chef de projet", "Coacher, faciliter (si besoin), enseigner Scrum"],
 ["Faire le travail à la place des autres", "Faire retirer ce qui bloque le travail"],
 ["Décider l'ordre du backlog", "Aider le PO à bien le faire"]], [50, 50], cls="t ct")}
{KID("Le SM est comme un <b>coach de natation</b> : il ne nage pas à ta place et ne te crie pas d'ordres. Il t'apprend les bons gestes… et si un chien bloque la piscine, il le fait sortir pour que tu puisses nager.")}
{AR("<p>سكرام ماستر هو <b>مدرّب</b> الفريق وليس رئيسه. مسؤول عن <b>فعالية</b> الفريق: يعلّم سكرام، يساعد الفريق على تسيير نفسه، <b>يزيل العوائق</b> (كل ما يمنع العمل)، ويتأكّد أن الاجتماعات تحدث وتكون مفيدة وفي وقتها. يساعد أيضاً مالك المنتج والمؤسسة كلها. لا يوزّع المهام ولا يعطي الأوامر.</p>")}
{KEY("SM = coach, leader au service · efficacité de l'équipe · obstacles · événements dans la timebox · jamais un chef.")}
""")

add("C4", C_, "Les Developers · le jeu « qui fait quoi ? »", f"""
<p>Un <b>Developer</b> = toute personne qui fabrique le produit (programmeur, testeur, designer, analyste…). Les Developers : <b>créent le plan du Sprint</b> (Sprint Backlog) · garantissent la <b>qualité</b> (DoD) · <b>adaptent leur plan chaque jour</b> vers le Sprint Goal · se tiennent <b>mutuellement responsables</b>.</p>
{T(["Question", "Qui ?", "من؟"], [
 ["Ordonner le Product Backlog", "<b>PO</b>", a("مالك المنتج")],
 ["Écrire les éléments du Product Backlog", "<b>PO</b> (peut déléguer)", a("مالك المنتج")],
 ["Estimer la taille des éléments", "<b>Developers</b>", a("المطوّرون")],
 ["Choisir combien d'éléments entrent dans le Sprint", "<b>Developers</b>", a("المطوّرون")],
 ["Décider COMMENT faire le travail", "<b>Developers</b>", a("المطوّرون")],
 ["Créer le Sprint Goal", "<b>Toute la Scrum Team</b> (à la Planning)", a("الفريق كله")],
 ["Mettre à jour le Sprint Backlog", "<b>Developers</b>", a("المطوّرون")],
 ["Être présents au Daily Scrum", "<b>Developers</b>", a("المطوّرون")],
 ["Faire retirer un obstacle", "<b>SM</b> (aide l'équipe)", a("سكرام ماستر")],
 ["Annuler le Sprint", "<b>PO seulement</b>", a("مالك المنتج فقط")],
 ["Créer la Definition of Done", "<b>L'organisation</b>, sinon la <b>Scrum Team</b>", a("المؤسسة أو الفريق")],
 ["Veiller au respect de Scrum et des durées", "<b>SM</b>", a("سكرام ماستر")]], [52, 30, 18], cls="t ct")}
{AR("<p><b>المطوّر</b> = كل شخص يصنع المنتج (مبرمج، مختبِر، مصمّم...). المطوّرون يضعون خطة السبرينت، ويضمنون الجودة، ويعدّلون الخطة كل يوم، وكل واحد مسؤول أمام الآخرين. تذكّر: <b>ماذا = مالك المنتج</b> · <b>كيف = المطوّرون</b> · <b>المساعدة = سكرام ماستر</b>.</p>")}
{KEY("QUOI = Product Owner · COMMENT = Developers · AIDE = Scrum Master.")}
""")

# =================================================================== D événements
D_ = "D · Les 5 événements"
add("D1", D_, "Le cycle Scrum en une image", f"""
{_cycle()}
<div class="two"><div>
{OL(["Le PO prépare le <b>Product Backlog</b> (liste ordonnée).", "<b>Sprint Planning</b> : Sprint Goal + éléments + plan = <b>Sprint Backlog</b>.",
 "Pendant le Sprint, chaque jour : <b>Daily Scrum</b> (15 min).", "Résultat : un <b>Increment</b> utilisable, qui respecte la DoD.",
 "<b>Sprint Review</b> : on regarde le résultat avec les parties prenantes.", "<b>Rétrospective</b> : l'équipe s'améliore.", "Le Sprint suivant commence <b>tout de suite</b>."])}
</div><div>
{AR(OL(["مالك المنتج يجهّز قائمة المنتج المرتّبة.", "تخطيط السبرينت: الهدف + العناصر + الخطة = قائمة السبرينت.", "كل يوم: اجتماع يومي 15 دقيقة.",
        "النتيجة: زيادة تعمل وتحترم تعريف المنجز.", "مراجعة السبرينت مع الأطراف المعنية.", "الاسترجاع: الفريق يتحسّن.", "يبدأ السبرينت التالي مباشرة."]), "الدورة بالعربية")}
</div></div>
{T(["Les 5 événements", "Durée max (Sprint d'1 mois)", "Pour qui ?"], [
 ["<b>Sprint</b> (contient tous les autres)", "1 mois", "Toute la Scrum Team"], ["<b>Sprint Planning</b>", "8 h", "Scrum Team"],
 ["<b>Daily Scrum</b>", "15 min", "Developers"], ["<b>Sprint Review</b>", "4 h", "Scrum Team + parties prenantes"], ["<b>Sprint Retrospective</b>", "3 h", "Scrum Team"]], [40, 26, 34], cls="t ct")}
{KEY("Sprint → Planning → Daily (chaque jour) → Review → Rétrospective → Sprint suivant.")}
""")

add("D2", D_, "Le Sprint et la Sprint Planning", f"""
<p>Le <b>Sprint</b> est le « cœur qui bat » de Scrum : une période de durée <b>fixe</b>, <b>1 mois maximum</b> (souvent 2 semaines). Le nouveau Sprint commence <b>juste après</b> la fin du précédent. Tous les autres événements se passent dedans.</p>
{T(["Pendant le Sprint", "Règle"], [
 ["✔ Sprint Goal", "On ne fait <b>aucun changement</b> qui met le Sprint Goal en danger"], ["✔ Qualité", "La qualité <b>ne baisse jamais</b>"],
 ["✔ Product Backlog", "Il est <b>affiné</b> (précisé) au besoin"], ["✔ Périmètre", "Le « quoi exactement » peut être clarifié et <b>renégocié avec le PO</b>"],
 ["✘ Annulation", "Seulement par le <b>PO</b>, si le Sprint Goal devient inutile"]], [24, 76], cls="t ct")}
{H("Sprint Planning (8 h max) : 3 questions")}
{T(["Sujet", "Question", "Résultat"], [
 ["1. <b>Pourquoi ?</b>", "Pourquoi ce Sprint a-t-il de la valeur ?", "<b>Sprint Goal</b> (le PO propose, toute l'équipe décide)"],
 ["2. <b>Quoi ?</b>", "Quels éléments du Product Backlog ?", "Choisis par les <b>Developers</b> avec le PO"],
 ["3. <b>Comment ?</b>", "Comment faire le travail ?", "Un <b>plan</b> : éléments découpés en tâches (souvent ≤ 1 jour)"]], [16, 40, 44], cls="t ct")}
<p class="sm">Sprint Goal + éléments choisis + plan = <b>Sprint Backlog</b>. Toute la Scrum Team participe (on peut inviter des experts).</p>
{KID("Avant les vacances, la famille décide <b>pourquoi</b> on part (se reposer), <b>quoi</b> visiter (la plage, la médina) et <b>comment</b> y aller (en train, à 8 h). Ça, c'est une Sprint Planning !")}
{AR("<p><b>السبرينت</b> = دورة عمل بمدة ثابتة، <b>شهر واحد كحد أقصى</b> (غالباً أسبوعان)، ويبدأ الجديد مباشرة بعد السابق. خلاله لا نغيّر شيئاً يهدّد هدف السبرينت، ولا نخفض الجودة. <b>مالك المنتج وحده</b> يمكنه إلغاؤه. <b>تخطيط السبرينت</b> (8 ساعات كحد أقصى): <b>لماذا؟</b> (هدف السبرينت) · <b>ماذا؟</b> (العناصر) · <b>كيف؟</b> (الخطة). النتيجة: <b>قائمة السبرينت</b>.</p>")}
{KEY("Sprint ≤ 1 mois, durée fixe, jamais prolongé. Planning = Pourquoi (Sprint Goal) · Quoi · Comment.")}
""")

add("D3", D_, "Le Daily Scrum et la Sprint Review", f"""
{H("Daily Scrum : 15 minutes, chaque jour")}
{UL(["Même heure, même endroit, <b>15 min</b>, pour les <b>Developers</b> (le PO et le SM participent s'ils travaillent sur le Sprint Backlog).",
 "But : regarder si on avance vers le <b>Sprint Goal</b> et <b>adapter le plan</b> des prochaines 24 h.",
 "Forme <b>libre</b> : les « 3 questions » ne sont plus obligatoires.",
 "✘ Ce n'est <b>pas</b> un compte rendu au chef ou au SM. Les longues discussions se font <b>après</b>."])}
{KID("C'est le petit cercle des joueurs <b>avant le match</b> : « Qu'est-ce qu'on fait aujourd'hui ? Quelqu'un est bloqué ? » 15 minutes, et on joue !")}
{H("Sprint Review : 4 heures maximum")}
{UL(["Avant-dernier événement du Sprint. La <b>Scrum Team</b> et les <b>parties prenantes</b> regardent ensemble le résultat (l'Increment).",
 "On discute de ce qui a changé et on décide de la <b>suite</b>.", "C'est une <b>session de travail</b>, pas une simple démonstration.",
 "Résultat : un <b>Product Backlog ajusté</b>."])}
{KID("Tu montres ton dessin à tes parents et tu <b>écoutes leurs idées</b> pour le prochain dessin. Tu ne fais pas juste « regardez ! » puis tu pars.")}
{AR("<p><b>الاجتماع اليومي</b>: 15 دقيقة كل يوم، في نفس الوقت والمكان، <b>للمطوّرين</b>. ننظر هل نقترب من هدف السبرينت ونعدّل خطة اليوم. ليس تقريراً للرئيس.</p>"
 "<p><b>مراجعة السبرينت</b> (4 ساعات كحد أقصى): الفريق والأطراف المعنية ينظرون معاً إلى ما تمّ إنجازه ويقرّرون ما يأتي بعده. هي <b>جلسة عمل</b> وليست مجرد عرض. النتيجة: <b>قائمة منتج معدَّلة</b>.</p>")}
{KEY("Daily = 15 min, Developers, adapter le plan. Review = 4 h, avec les parties prenantes, session de travail → Product Backlog ajusté.")}
""")

add("D4", D_, "La Rétrospective · retenir les durées", f"""
{H("Sprint Retrospective : 3 heures maximum")}
{UL(["<b>Dernier</b> événement du Sprint, pour la <b>Scrum Team</b> seulement.",
 "On regarde <b>comment</b> le Sprint s'est passé : les personnes, les relations, la méthode, les outils, la DoD.",
 "Qu'est-ce qui a bien marché ? Quels problèmes ? On choisit les <b>améliorations</b> les plus utiles (elles peuvent entrer dans le prochain Sprint Backlog)."])}
{T(["", "Sprint Review", "Sprint Retrospective"], [["On regarde…", "le <b>PRODUIT</b> (ce qu'on a fait)", "la <b>FAÇON DE TRAVAILLER</b>"],
 ["Avec qui ?", "Scrum Team + parties prenantes", "Scrum Team seule"], ["Résultat", "Product Backlog ajusté", "Améliorations choisies"]], [20, 40, 40], cls="t ct")}
{H("Les durées maximales en une image")}
{_timeboxes()}
<p class="sm"><b>Astuce : 8 · 15 · 4 · 3</b>, dans l'ordre du Sprint : Planning <b>8 h</b> → Daily <b>15 min</b> → Review <b>4 h</b> → Rétro <b>3 h</b>. Sprint plus court → durées en général plus courtes (sauf le Daily : toujours 15 min).</p>
<p class="sm"><b>Refinement</b> (affinage du backlog) : ce n'est <b>pas</b> un événement, c'est une activité <b>continue</b>.</p>
{AR("<p><b>الاسترجاع</b>: آخر حدث في السبرينت (3 ساعات كحد أقصى)، للفريق فقط. نسأل: ماذا نجح؟ ما المشاكل؟ كيف نعمل أفضل؟ احفظ: <b dir='ltr'>8 · 15 · 4 · 3</b> = التخطيط 8 ساعات · اليومي 15 دقيقة · المراجعة 4 ساعات · الاسترجاع 3 ساعات. <b>التنقيح</b> ليس حدثاً بل نشاط مستمر.</p>")}
{KEY("Review = le produit avec les clients. Rétro = notre façon de travailler, entre nous. 8 · 15 · 4 · 3.")}
""")

# =================================================================== E artefacts
E_ = "E · Les 3 artefacts"
add("E1", E_, "Les 3 artefacts et leurs 3 engagements", f"""
<p>Un <b>artefact</b> = un objet de travail <b>visible</b> (une liste, un produit). Chaque artefact a un <b>engagement</b> : un objectif qui dit si on avance bien.</p>
{_artefacts()}
{T(["Artefact", "C'est quoi ?", "Engagement", "Qui s'en occupe ?"], [
 ["<b>Product Backlog</b>", "Liste <b>ordonnée</b> de tout ce qu'il faut pour améliorer le produit", "<b>Product Goal</b> : l'objectif à long terme", "PO"],
 ["<b>Sprint Backlog</b>", "Sprint Goal + éléments choisis + plan", "<b>Sprint Goal</b> : le seul objectif du Sprint", "Developers"],
 ["<b>Increment</b>", "Ce qui est <b>terminé et utilisable</b>", "<b>Definition of Done</b> : le niveau de qualité", "Developers"]], [20, 36, 30, 14], cls="t ct")}
{KID("Le <b>Product Backlog</b> = ta liste de <b>tous</b> tes souhaits d'anniversaire. Le <b>Sprint Backlog</b> = ce que tu vas faire <b>cette semaine</b>. L'<b>Increment</b> = le jouet <b>monté et qui marche</b>, pas les pièces dans la boîte.")}
{AR("<p><b>قائمة المنتج</b> = كل ما نحتاجه لتحسين المنتج، مرتّب حسب الأهمية، والتزامها <b>هدف المنتج</b>. <b>قائمة السبرينت</b> = هدف السبرينت + العناصر المختارة + الخطة، والتزامها <b>هدف السبرينت</b>. <b>الزيادة</b> = ما تمّ إنجازه ويمكن استعماله، والتزامها <b>تعريف المنجز</b>.</p>")}
{KEY("Product Backlog ↔ Product Goal · Sprint Backlog ↔ Sprint Goal · Increment ↔ Definition of Done.")}
""")

add("E2", E_, "Product Backlog et Sprint Backlog (exemple PizzaApp)", f"""
{H("Product Backlog")}
{UL(["Liste <b>ordonnée</b> : le plus important en haut. <b>Émergente</b> : elle change tout le temps.", "C'est la <b>seule source</b> du travail de l'équipe.",
 "Les éléments du haut sont <b>petits et clairs</b> (prêts pour un Sprint). La <b>taille</b> est estimée par les <b>Developers</b>.",
 "<b>Product Goal</b> : un seul à la fois ; il est atteint (ou abandonné) avant de passer au suivant."])}
{T(["Rang", "Élément (user story)", "Taille"], [["1", "En tant que client, je veux <b>voir le menu</b> avec les prix", "3"],
 ["2", "En tant que client, je veux <b>commander</b> une pizza", "5"], ["3", "En tant que client, je veux <b>payer en ligne</b>", "8"],
 ["4", "En tant que client, je veux <b>suivre la livraison</b>", "5"], ["5", "En tant que client, je veux laisser un <b>avis</b>", "3"],
 ["6", "Programme de <b>fidélité</b> (trop gros : à découper)", "13"]], [10, 76, 14], cls="t ct")}
{H("Sprint Backlog du Sprint 1")}
{UL(["<b>Sprint Goal</b> : « Un client peut voir le menu et commander une pizza. »", "<b>Éléments</b> : rangs 1 et 2 (3 + 5 = 8 points).",
 "<b>Plan</b> : page menu · base de données des pizzas · page panier · enregistrer la commande · tests.", "Appartient aux <b>Developers</b> ; mis à jour <b>chaque jour</b>."])}
{AR("<p><b>قائمة المنتج</b>: قائمة مرتّبة (الأهم في الأعلى) تتغيّر دائماً، وهي المصدر الوحيد للعمل. العناصر في الأعلى صغيرة وواضحة، والمطوّرون يقدّرون حجمها. <b>قائمة السبرينت</b>: ملك للمطوّرين، فيها هدف السبرينت والعناصر المختارة وخطة العمل، ويحدّثونها كل يوم.</p>")}
{KEY("Product Backlog = ordonné, émergent, géré par le PO. Sprint Backlog = par et pour les Developers.")}
""")

add("E3", E_, "L'Increment et la Definition of Done (DoD)", f"""
{H("Increment")}
{UL(["Un vrai pas vers le <b>Product Goal</b>, qui s'ajoute aux Increments précédents.", "Il doit être <b>utilisable</b> et vérifié.",
 "On peut faire <b>plusieurs</b> Increments dans un Sprint, et les livrer <b>avant</b> la fin du Sprint."])}
{H("Definition of Done : la checklist de qualité")}
<p class="sm">Description <b>formelle</b> de ce que veut dire « <b>terminé</b> ». Si un élément ne la respecte pas, il n'est <b>pas terminé</b> : on ne le montre pas à la Review et il <b>retourne</b> dans le Product Backlog. Créée par l'<b>organisation</b>, sinon par la <b>Scrum Team</b>.</p>
{T(["DoD de PizzaApp (exemple)", ""], [["☐ Le code est relu par un autre Developer", "☐ Les tests automatiques passent"],
 ["☐ Testé sur Android et iPhone", "☐ Aucun bug bloquant"], ["☐ Installé sur le serveur de test", "☐ Le PO a vérifié les critères d'acceptation"]], [50, 50], cls="t ct")}
{T(["", "Definition of Done", "Critères d'acceptation"], [["Pour…", "<b>TOUS</b> les éléments", "<b>UNE</b> user story"],
 ["Exemple", "« code relu, tests OK »", "« je reçois un numéro de commande »"]], [16, 42, 42], cls="t ct")}
{KID("Maman dit : « ta chambre est <b>rangée</b> quand le lit est fait, les jouets sont dans la boîte et rien n'est par terre ». S'il reste une chaussette par terre, ce n'est <b>pas</b> rangé. Ça, c'est une DoD !")}
{AR("<p><b>الزيادة</b> = خطوة حقيقية نحو هدف المنتج، تُضاف إلى ما سبق، ويمكن استعمالها. <b>تعريف المنجز</b> = قائمة شروط الجودة التي يجب أن يحقّقها كل عنصر ليُعتبر «منتهياً». إذا لم يحقّقها فهو غير منتهٍ: لا نعرضه في المراجعة ويعود إلى قائمة المنتج.</p>")}
{KEY("Pas de DoD respectée = pas terminé = pas dans l'Increment. La qualité ne baisse jamais.")}
""")

# =================================================================== F pratiques
F_ = "F · Pratiques et calculs"
add("F1", F_, "User story, critères d'acceptation, INVEST", f"""
<p>Une <b>user story</b> décrit un besoin du point de vue de l'utilisateur : <b>« En tant que</b> [qui]<b>, je veux</b> [quoi]<b> afin de</b> [pourquoi]<b> »</b>. Les <b>critères d'acceptation</b> disent comment vérifier qu'elle marche : <b>Étant donné</b>… <b>lorsque</b>… <b>alors</b>…</p>
{_story_card()}
{T(["Lettre", "Une bonne story est…", "Sens simple", "العربية"], [
 ["<b>I</b>", "Indépendante", "On peut la faire seule", a("مستقلة")], ["<b>N</b>", "Négociable", "On peut discuter les détails", a("قابلة للنقاش")],
 ["<b>V</b>", "de Valeur", "Elle apporte quelque chose à l'utilisateur", a("ذات قيمة")], ["<b>E</b>", "Estimable", "On peut deviner sa taille", a("يمكن تقدير حجمها")],
 ["<b>S</b>", "Small (petite)", "Elle tient dans un Sprint", a("صغيرة")], ["<b>T</b>", "Testable", "On peut vérifier qu'elle marche", a("قابلة للاختبار")]], [9, 24, 45, 22], cls="t ct")}
<p class="sm"><b>Epic</b> = story trop grosse pour un Sprint → on la <b>découpe</b>. Exemple : « programme de fidélité » → gagner des points · voir mes points · utiliser mes points.</p>
{AR("<p><b>قصة المستخدم</b> = طلب مكتوب من وجهة نظر المستخدم: «بصفتي ... أريد ... لكي ...». <b>معايير القبول</b> = شروط نتحقّق بها أن هذه القصة تعمل (بافتراض ... عندما ... إذن ...). القصة الكبيرة جداً اسمها <b>Epic</b> ويجب تقسيمها. القصة الجيدة تحترم <b>INVEST</b>.</p>")}
{KEY("En tant que… je veux… afin de… · Étant donné… lorsque… alors… · INVEST.")}
""")

add("F2", F_, "Estimer : story points, Fibonacci, Planning Poker", f"""
<p>Un <b>story point</b> mesure la <b>taille relative</b> d'une story : effort + difficulté + inconnu. Ce n'est <b>pas</b> un nombre d'heures. On compare les stories entre elles.</p>
{KID("Tu ne pèses pas les fruits : tu dis juste « la pastèque est <b>8 fois</b> plus grosse que la pomme ». Les story points, c'est pareil : on compare, on ne mesure pas au gramme près.")}
<p class="sm"><b>Suite de Fibonacci</b> : 1, 2, 3, 5, 8, 13, 21… Les écarts grandissent parce que plus une story est grosse, moins on est précis.</p>
{H("Planning Poker : les cartes")}
{_cards()}
{OL(["Le PO lit la story ; l'équipe pose ses questions.", "Chaque Developer choisit une carte <b>en secret</b>.", "On retourne les cartes <b>tous ensemble</b>.",
 "Celui qui a mis la plus <b>haute</b> et celui qui a mis la plus <b>basse</b> expliquent pourquoi.", "On revote jusqu'à un <b>accord</b> (consensus). <b>Jamais de moyenne.</b>"])}
<p class="xs">« ? » = je ne sais pas · « pause » = on fait une pause. Ce sont les <b>Developers</b> qui estiment (ceux qui font le travail).</p>
{AR("<p><b>نقاط القصة</b> = حجم <b>نسبي</b> (الجهد + الصعوبة + الغموض) وليس عدد ساعات. نقارن القصص فيما بينها كما نقارن الفواكه دون ميزان. نستعمل أرقام <b>فيبوناتشي</b> (1، 2، 3، 5، 8، 13...) لأن الأعمال الكبيرة أقل دقة. <b>بوكر التخطيط</b>: كل واحد يختار بطاقة سراً، ثم نكشفها معاً؛ صاحب أكبر رقم وصاحب أصغر رقم يشرحان، ونعيد حتى نتفق. لا نحسب المتوسط أبداً.</p>")}
{KEY("Story point = taille relative · Fibonacci · Planning Poker = cartes secrètes, on explique les extrêmes, consensus.")}
""")

add("F3", F_, "Vélocité, prévision et burndown (avec calculs)", f"""
<p><b>Vélocité</b> = somme des points des stories <b>TERMINÉES</b> (DoD respectée) pendant un Sprint. Une story finie à 90 % = <b>0 point</b>.</p>
<div class="calc">Sprint 1 : 20 pts · Sprint 2 : 24 pts · Sprint 3 : 22 pts<br>
Vélocité moyenne = (20 + 24 + 22) ÷ 3 = 66 ÷ 3 = <b>22 points par Sprint</b><br>
Il reste 110 points → 110 ÷ 22 = <b>5 Sprints</b> → 5 × 2 semaines = <b>10 semaines</b><br>
Fourchette : 110 ÷ 24 = 4,6 → <b>5 Sprints</b> · 110 ÷ 20 = 5,5 → <b>6 Sprints</b> → entre 5 et 6 Sprints (10 à 12 semaines)</div>
<p class="sm"><b>Toujours arrondir au Sprint supérieur</b> (on ne fait pas un demi-Sprint). Vélocité et burndown sont des <b>pratiques complémentaires</b> : utiles pour prévoir, pas obligatoires dans le Guide, et on ne compare pas la vélocité de deux équipes.</p>
{H("Burndown : le travail qui reste, jour après jour")}
{_burndown()}
{T(["La courbe réelle est…", "Ça veut dire"], [["au-dessus de la ligne idéale", "l'équipe est en <b>retard</b>"], ["en dessous", "l'équipe est en <b>avance</b>"],
 ["plate", "rien n'est terminé : un <b>blocage</b> à regarder au Daily"]], [40, 60], cls="t ct")}
{AR("<p><b>سرعة الفريق</b> = مجموع نقاط القصص <b>المنتهية فعلاً</b> في سبرينت واحد (القصة غير المنتهية = صفر). العمل المتبقي ÷ متوسط السرعة = عدد السبرينتات، ونقرّب دائماً إلى العدد الأعلى. <b>مخطط العمل المتبقي</b>: فوق الخط المثالي = تأخّر · تحته = تقدّم · خط مستوٍ = توقّف.</p>")}
""")

add("F4", F_, "Prioriser et visualiser : MoSCoW, Kanban, Starfish", f"""
{T(["MoSCoW", "Sens", "Exemple PizzaApp", "العربية"], [
 ["<b>M</b>ust", "Indispensable", "Commander une pizza", a("ضروري")], ["<b>S</b>hould", "Important, mais on peut attendre un peu", "Payer en ligne", a("مهم")],
 ["<b>C</b>ould", "Bonus si on a le temps", "Avis clients", a("إضافي إن أمكن")], ["<b>W</b>on't", "Pas cette fois", "Programme de fidélité", a("ليس هذه المرة")]], [14, 36, 30, 20], cls="t ct")}
{H("Kanban : un tableau pour voir le travail")}
{_kanban()}
<p class="sm">Chaque carte avance de gauche à droite. On <b>limite le travail en cours</b> (ici 3) : finir avant de commencer autre chose. Une carte qui ne bouge pas = un blocage visible.</p>
{H("Rétrospective « Starfish » (étoile de mer) et 1-2-4-All")}
{T(["Start", "Stop", "More", "Less", "Keep"], [["Commencer", "Arrêter", "Faire plus", "Faire moins", "Garder"], [a("ابدأ"), a("توقّف"), a("أكثر"), a("أقل"), a("حافظ")]], [20, 20, 20, 20, 20], cls="t ct")}
<p class="sm"><b>1-2-4-All</b> : 1 min seul → 2 min à deux → 4 min à quatre → partage avec tous. Tout le monde parle, même les timides.</p>
{AR("<p><b>MoSCoW</b> لترتيب الأولويات: ضروري · مهم · إضافي · ليس الآن. <b>كانبان</b>: لوحة مرئية فيها «للإنجاز · قيد الإنجاز · منجز»، ونحدّد عدد الأعمال الجارية. <b>Starfish</b>: في الاسترجاع نسأل ماذا نبدأ، نوقف، نزيد، ننقص، ونحافظ عليه.</p>")}
{KEY("Ces pratiques ne sont PAS obligatoires dans le Scrum Guide : Scrum est volontairement incomplet.")}
""")

# =================================================================== V vocabulaire
V_ = "V · Vocabulaire EN · FR · AR"
add("V1", V_, "Vocabulaire 1 : l'agilité et les bases", VOC([
 ("Agile", "agile", "رشيق / أجايل", "s'adapter vite, livrer par petits morceaux"),
 ("Agile Manifesto", "Manifeste agile", "البيان الرشيق", "4 valeurs + 12 principes (2001)"),
 ("Framework", "cadre de travail", "إطار عمل", "règles minimales, pas une méthode complète"),
 ("Empiricism", "empirisme", "التجريبية", "décider avec ce qu'on observe"),
 ("Lean thinking", "pensée Lean", "التفكير الرشيق (Lean)", "enlever le gaspillage"),
 ("Waste", "gaspillage", "الهدر", "travail ou temps sans valeur"),
 ("Complex problem", "problème complexe", "مشكلة معقّدة", "plus d'inconnu que de connu"),
 ("Transparency", "transparence", "الشفافية", "tout est visible"),
 ("Inspection", "inspection", "الفحص", "regarder souvent"),
 ("Adaptation", "adaptation", "التكيّف", "corriger vite"),
 ("Commitment", "engagement", "الالتزام", "tenir ses promesses"),
 ("Focus", "concentration", "التركيز", "travailler sur l'objectif"),
 ("Openness", "ouverture", "الانفتاح", "dire la vérité"),
 ("Respect", "respect", "الاحترام", "faire confiance aux autres"),
 ("Courage", "courage", "الشجاعة", "oser dire non"),
 ("Waterfall", "cascade", "النموذج الشلالي", "étapes l'une après l'autre"),
 ("Incremental", "incrémental", "تزايدي", "ajouter morceau par morceau"),
 ("Iterative", "itératif", "تكراري", "refaire et améliorer en cycles"),
 ("Value", "valeur", "القيمة", "ce qui est utile au client"),
 ("Feedback", "retour, avis", "الرأي / التغذية الراجعة", "ce que pense l'utilisateur"),
]))

add("V2", V_, "Vocabulaire 2 : l'équipe et les rôles", VOC([
 ("Scrum Team", "équipe Scrum", "فريق سكرام", "PO + SM + Developers, ≤ 10"),
 ("Product Owner", "propriétaire du produit", "مالك المنتج", "décide QUOI et l'ordre"),
 ("Scrum Master", "Scrum Master", "سكرام ماستر (المدرّب)", "coach, fait retirer les obstacles"),
 ("Developers", "développeurs", "المطوّرون", "construisent l'Increment"),
 ("Stakeholders", "parties prenantes", "الأطراف المعنية", "clients, utilisateurs, direction"),
 ("Customer", "client", "الزبون", "celui qui achète ou commande"),
 ("User", "utilisateur", "المستخدم", "celui qui utilise le produit"),
 ("Accountability", "responsabilité", "المسؤولية", "ce dont on doit répondre"),
 ("Accountable", "redevable", "مسؤول ومحاسَب", "répond du résultat"),
 ("Self-managing", "autogérée", "يسيّر نفسه بنفسه", "décide seule qui, quand, comment"),
 ("Cross-functional", "pluridisciplinaire", "متعدّد التخصصات", "a toutes les compétences"),
 ("Servant leader", "leader au service", "القائد الخادم", "aide au lieu de commander"),
 ("Impediment", "obstacle", "عائق", "ce qui bloque le travail"),
 ("Coach", "coacher, accompagner", "يدرّب / يرافق", "apprendre aux autres"),
 ("Facilitate", "faciliter", "ييسّر", "aider une réunion à bien marcher"),
 ("Delegate", "déléguer", "يفوّض", "confier un travail à un autre"),
 ("Hierarchy", "hiérarchie", "التسلسل الإداري", "chefs et subordonnés (pas dans l'équipe)"),
 ("Sub-team", "sous-équipe", "فريق فرعي", "interdit dans Scrum"),
]))

add("V3", V_, "Vocabulaire 3 : événements et artefacts", VOC([
 ("Event", "événement", "حدث", "réunion officielle de Scrum"),
 ("Sprint", "Sprint", "سبرينت (دورة عمل)", "cycle fixe ≤ 1 mois"),
 ("Sprint Planning", "planification du Sprint", "تخطيط السبرينت", "≤ 8 h : pourquoi, quoi, comment"),
 ("Daily Scrum", "mêlée quotidienne", "الاجتماع اليومي", "15 min, Developers"),
 ("Sprint Review", "revue de Sprint", "مراجعة السبرينت", "≤ 4 h, avec les parties prenantes"),
 ("Sprint Retrospective", "rétrospective", "الاسترجاع", "≤ 3 h, s'améliorer"),
 ("Timebox", "boîte de temps", "مدة قصوى محدّدة", "durée maximale"),
 ("Artifact", "artefact", "قطعة عمل مرئية", "objet de travail visible"),
 ("Product Backlog", "carnet de produit", "قائمة المنتج", "liste ordonnée de tout le travail"),
 ("PBI (Backlog Item)", "élément du backlog", "عنصر في القائمة", "une ligne de la liste"),
 ("Sprint Backlog", "carnet de Sprint", "قائمة السبرينت", "plan du Sprint des Developers"),
 ("Increment", "incrément", "الزيادة", "morceau terminé et utilisable"),
 ("Product Goal", "objectif de produit", "هدف المنتج", "but à long terme"),
 ("Sprint Goal", "objectif de Sprint", "هدف السبرينت", "seul objectif du Sprint"),
 ("Definition of Done", "définition de « terminé »", "تعريف المنجز", "checklist de qualité"),
 ("Done / Undone", "terminé / non terminé", "منجز / غير منجز", "respecte (ou non) la DoD"),
 ("Refinement", "affinage", "التنقيح", "préciser, découper, estimer"),
 ("Cancel", "annuler", "يلغي", "seul le PO annule un Sprint"),
]))

add("V4", V_, "Vocabulaire 4 : pratiques et mesures", VOC([
 ("User story", "récit utilisateur", "قصة المستخدم", "« En tant que… je veux… afin de… »"),
 ("Acceptance criteria", "critères d'acceptation", "معايير القبول", "conditions d'UNE story"),
 ("Epic", "épopée", "قصة كبيرة", "story trop grosse, à découper"),
 ("Task", "tâche", "مهمّة", "petit travail (≤ 1 jour)"),
 ("Estimate", "estimer", "يقدّر", "deviner la taille"),
 ("Story point", "point d'effort", "نقطة القصة", "taille relative"),
 ("Planning Poker", "Planning Poker", "بوكر التخطيط", "estimer avec des cartes"),
 ("Velocity", "vélocité", "سرعة الفريق", "points terminés par Sprint"),
 ("Capacity", "capacité", "الطاقة المتاحة", "disponibilité de l'équipe"),
 ("Forecast", "prévision", "التوقّع", "estimer la date de fin"),
 ("Burndown chart", "graphique d'avancement", "مخطط العمل المتبقي", "travail restant par jour"),
 ("Burn-up chart", "graphique burn-up", "مخطط العمل المنجز", "travail fait, cumulé"),
 ("MoSCoW", "MoSCoW", "MoSCoW", "Must · Should · Could · Won't"),
 ("Kanban", "Kanban", "كانبان", "tableau visuel du flux"),
 ("WIP", "travail en cours", "العمل الجاري", "à limiter"),
 ("Technical debt", "dette technique", "الدَّين التقني", "raccourcis à payer plus tard"),
 ("Release", "version, mise en production", "إصدار", "livrer aux vrais utilisateurs"),
 ("Product vision", "vision produit", "رؤية المنتج", "l'idée du produit dans le futur"),
]))

add("V5", V_, "Les mots français difficiles du cours", T(["Mot du cours", "Sens simple", "العربية"], [
 ["<b>à l'issue de</b>", "à la fin de", a("في نهاية")], ["<b>ajuster</b>", "modifier un peu", a("يعدّل")],
 ["<b>cadence</b>", "rythme régulier", a("الوتيرة / الإيقاع")], ["<b>cahier des charges</b>", "document qui décrit tout le besoin", a("دفتر التحمّلات")],
 ["<b>chiffrer</b>", "estimer (en points, en jours)", a("يقدّر / يحسب")], ["<b>contrainte</b>", "limite à respecter", a("قيد / شرط")],
 ["<b>échéance</b>", "date limite", a("الأجل / الموعد النهائي")], ["<b>émergent</b>", "qui apparaît et change avec le temps", a("يظهر ويتطوّر")],
 ["<b>exhaustif</b>", "complet, qui dit tout", a("شامل")], ["<b>exigence</b>", "ce qui est obligatoire", a("متطلَّب")],
 ["<b>livrer / livrable</b>", "donner au client / ce qu'on donne", a("يسلّم / المُخرَج")], ["<b>mettre en production</b>", "rendre disponible aux vrais utilisateurs", a("النشر للاستعمال الفعلي")],
 ["<b>obsolète</b>", "qui ne sert plus", a("لم يعد صالحاً")], ["<b>ordonner</b>", "mettre dans un ordre", a("يرتّب")],
 ["<b>périmètre</b>", "ce qui est inclus dans le travail", a("نطاق العمل")], ["<b>prévision</b>", "ce qu'on pense qui va arriver", a("توقّع")],
 ["<b>redevable</b>", "qui doit répondre du résultat", a("مسؤول ومحاسَب")], ["<b>renégocier</b>", "discuter de nouveau pour changer", a("يعيد التفاوض")],
 ["<b>valeur ajoutée</b>", "ce qui rend le produit plus utile", a("قيمة مضافة")], ["<b>viser</b>", "avoir pour but", a("يهدف إلى")],
 ["<b>parties prenantes</b>", "personnes concernées par le produit", a("الأطراف المعنية")], ["<b>entraver</b>", "bloquer, gêner", a("يعرقل")],
 ["<b>affiner</b>", "rendre plus précis", a("يدقّق / ينقّح")], ["<b>justifier</b>", "dire pourquoi, avec une règle", a("يبرّر")]], [28, 46, 26], cls="t vo"))

# =================================================================== J jeux
J_ = "J · Jeux pour s'entraîner (corrigés)"
add("J1", J_, "Jeu 1 : qui doit agir ? (14 situations)", T(["Situation", "Qui ?", "Pourquoi (règle)"], [
 ["« Mettons le paiement avant les avis clients. »", "<b>PO</b>", "Il ordonne le Product Backlog"],
 ["« Cette story fait 8 points. »", "<b>Developers</b>", "Ceux qui font le travail estiment"],
 ["Le serveur de test est en panne depuis 3 jours et personne ne réagit.", "<b>SM</b>", "Il fait retirer les obstacles"],
 ["Le client a changé de stratégie : le Sprint Goal n'a plus de sens.", "<b>PO</b>", "Seul le PO peut annuler le Sprint"],
 ["« On découpe la story en tâches : API, écran, tests. »", "<b>Developers</b>", "Le COMMENT leur appartient"],
 ["Le directeur veut ajouter une grosse fonction au milieu du Sprint.", "<b>PO</b> + Developers", "On passe par le PO ; on ne casse pas le Sprint Goal"],
 ["Le Daily dure 45 minutes.", "<b>SM</b> (coache)", "Timebox : 15 min, les détails après"],
 ["Combien d'éléments prendre dans le Sprint ?", "<b>Developers</b>", "Ils connaissent leur capacité"],
 ["Qui crée le Sprint Goal ?", "<b>Scrum Team</b>", "Ensemble, à la Sprint Planning"],
 ["Qui doit être présent au Daily ?", "<b>Developers</b>", "C'est leur événement"],
 ["L'entreprise n'a pas de DoD : qui l'écrit ?", "<b>Scrum Team</b>", "Sinon, celle de l'organisation"],
 ["Qui retire un élément du Product Backlog ?", "<b>PO</b>", "Il gère le contenu du backlog"],
 ["Un Developer veut changer la façon de tester.", "<b>Les Developers</b>", "Autogestion, en respectant la DoD"],
 ["Qui aide l'entreprise à comprendre Scrum ?", "<b>SM</b>", "Il sert aussi l'organisation"]], [50, 18, 32], cls="t ct")
 + AR("<p>القاعدة الذهبية: <b>الترتيب والقيمة</b> ← مالك المنتج · <b>التقدير وطريقة العمل</b> ← المطوّرون · <b>العوائق واحترام سكرام</b> ← سكرام ماستر. وفي الامتحان: لا تقل «الرئيس يقرّر»، فلا رئيس في فريق سكرام.</p>"))

add("J2", J_, "Jeu 2 : vrai ou faux ? (pièges du prof)", T(["Affirmation", "V/F", "Pourquoi", "العربية"], [
 ["Le Scrum Master est le chef de l'équipe.", "<b>F</b>", "C'est un coach, leader au service", a("مدرّب وليس رئيساً")],
 ["Un Sprint peut durer 6 semaines.", "<b>F</b>", "1 mois maximum", a("شهر كحد أقصى")],
 ["Le Daily Scrum est pour les Developers.", "<b>V</b>", "Ils adaptent leur plan", a("للمطوّرين")],
 ["Le Refinement est un événement Scrum.", "<b>F</b>", "Activité continue", a("نشاط مستمر")],
 ["Le PO peut être un comité de 3 personnes.", "<b>F</b>", "Une seule personne", a("شخص واحد")],
 ["On peut baisser la qualité pour finir à temps.", "<b>F</b>", "La DoD ne baisse jamais", a("الجودة لا تنقص")],
 ["On peut livrer plusieurs Increments dans un Sprint.", "<b>V</b>", "Oui, même avant la fin", a("ممكن")],
 ["La Review est seulement une démo.", "<b>F</b>", "Session de travail", a("جلسة عمل")],
 ["Une story finie à 90 % compte dans la vélocité.", "<b>F</b>", "Seulement « Done »", a("المنتهية فقط")],
 ["Le Product Backlog ne change plus après le début.", "<b>F</b>", "Il est émergent", a("يتغيّر دائماً")],
 ["Les Developers estiment la taille des éléments.", "<b>V</b>", "Ils font le travail", a("المطوّرون")],
 ["Le Scrum Master peut annuler le Sprint.", "<b>F</b>", "Seulement le PO", a("مالك المنتج فقط")],
 ["Scrum oblige à utiliser des user stories.", "<b>F</b>", "Pratique complémentaire", a("ممارسة اختيارية")],
 ["La Rétrospective sert à améliorer la façon de travailler.", "<b>V</b>", "Personnes, méthode, outils, DoD", a("تحسين طريقة العمل")],
 ["On peut prolonger un Sprint de 2 jours pour finir.", "<b>F</b>", "Durée fixe ; le reste retourne au backlog", a("مدة ثابتة")]], [44, 7, 29, 20], cls="t ct")
 + KEY("À l'examen, ne jamais écrire seulement « V » ou « F » : ajoute la règle (colonne « Pourquoi »)."))

add("J3", J_, "Jeu 3 : mini étude de cas PizzaApp (corrigée)", f"""
<p class="sm"><b>Énoncé</b> : Karim veut l'appli <b>dans 2 mois</b>. 5 Developers, Sprints de <b>2 semaines</b>. Les clients doivent voir le menu, commander, payer et suivre la livraison.</p>
{T(["Question", "Réponse modèle"], [
 ["<b>Q1.</b> Product Goal", "« Dans 2 mois, permettre aux clients de la pizzeria de <b>commander et payer</b> leurs pizzas <b>depuis leur téléphone</b>. » (un état futur, une date, une valeur)"],
 ["<b>Q2.</b> 3 user stories + 1 exigence non fonctionnelle", "En tant que client, je veux voir le menu avec les prix afin de choisir ma pizza · En tant que client, je veux payer par carte afin de ne pas payer en espèces · En tant que livreur, je veux voir l'adresse sur une carte afin de livrer vite · <b>Non fonctionnel</b> : chaque page s'affiche en moins de 2 secondes."],
 ["<b>Q3.</b> Ordre", "Menu → commande → paiement → suivi. Pourquoi : <b>valeur</b> (sans commande, rien ne marche), <b>dépendances</b> (on paie une commande qui existe), <b>risque</b> (paiement = difficile, on le fait tôt)."],
 ["<b>Q4.</b> DoD (5 points)", "Code relu · tests automatiques OK · testé sur Android et iPhone · aucun bug bloquant · installé sur le serveur de test."],
 ["<b>Q5.</b> Sprint Goal du Sprint 1", "« Un client peut voir le menu et passer une commande (paiement à la livraison). »"],
 ["<b>Q6.</b> Vélocités 18, 22, 20 ; il reste 80 points", "Moyenne = 60 ÷ 3 = 20 → 80 ÷ 20 = <b>4 Sprints = 8 semaines</b>. Fourchette : 80 ÷ 22 = 3,6 → 4 · 80 ÷ 18 = 4,4 → 5 → <b>4 à 5 Sprints (8 à 10 semaines)</b>."]], [26, 74], cls="t ct")}
{AR("<p><b>طريقة حلّ دراسة الحالة</b>: (1) سطّر الأرقام في النص (المدة، عدد المطوّرين، مدة السبرينت). (2) هدف المنتج = حالة مستقبلية + موعد + قيمة. (3) قصص المستخدم بصيغة «بصفتي... أريد... لكي...». (4) برّر الترتيب بالقيمة والارتباط والمخاطرة. (5) في الحساب: القانون ← الأرقام ← النتيجة ← التقريب إلى الأعلى ← الأسابيع.</p>")}
""")

# =================================================================== X examen
X_ = "X · Réussir l'examen"
add("X1", X_, "Méthode de réponse pour chaque partie", f"""
{T(["Partie", "Gabarit à recopier", "بالعربية"], [
 ["<b>I</b> Vrai / Faux", "« <b>Faux.</b> Selon le Scrum Guide, [règle]. Donc [ce qui se passe vraiment / qui décide]. »", a("الجواب + القاعدة + النتيجة")],
 ["<b>II</b> Étude de cas", "Respecter <b>exactement</b> le format demandé (tableau Rang / Élément / Taille) + 1 phrase d'explication.", a("احترم الشكل المطلوب بالضبط")],
 ["<b>III</b> Calcul", "Formule → valeurs → résultat → <b>arrondi au Sprint supérieur</b> → semaines → hypothèse.", a("القانون ← الأرقام ← النتيجة ← التقريب")],
 ["<b>IV</b> Vous êtes SM", "« <b>Je</b> [action, sans ordonner]. <b>Parce que</b> [règle / événement / artefact]. Cela respecte [pilier ou valeur]. <b>Je ne</b> [mauvaise réaction] <b>pas</b>. »", a("أفعل... لأن... وهذا يحترم... ولا أفعل...")]], [16, 60, 24], cls="t ct")}
{H("Exemple complet (partie IV)")}
<div class="box"><b>Situation</b> : le directeur demande à un Developer d'ajouter une fonction urgente en plein Sprint.<br>
<b>Réponse</b> : « <b>Je</b> rappelle au directeur que les demandes passent par le <b>Product Owner</b>, qui gère le Product Backlog. <b>Parce que</b> pendant le Sprint, on ne fait aucun changement qui met en danger le <b>Sprint Goal</b>. Le PO peut ajouter la demande au Product Backlog et l'ordonner pour le prochain Sprint ; si elle est vraiment urgente, le PO et les Developers négocient le périmètre. Cela respecte la <b>transparence</b> et le <b>courage</b>. <b>Je ne</b> laisse <b>pas</b> le directeur donner des ordres directement à l'équipe. »</div>
{AR("<p>في كل سؤال، المصحّح يبحث عن <b>القاعدة</b>. الجواب بدون تبرير لا يأخذ النقطة كاملة. اكتب جملاً قصيرة وواضحة، واستعمل كلمات الدليل بالفرنسية: <span dir='ltr'>Product Owner, Sprint Goal, Definition of Done, transparence, autogérée</span>. إذا لم تعرف، ابحث عن «من المسؤول؟» أولاً.</p>")}
{KEY("Toujours : QUI est responsable ? QUELLE règle ? QUELLE valeur ou QUEL pilier ? Puis une solution concrète.")}
""")

add("X2", X_, "Phrases toutes faites à écrire le jour J", T(["Phrase à recopier", "معناها بالعربية"], [
 ["« Faux. Selon le Scrum Guide, … »", a("خطأ. حسب دليل سكرام...")],
 ["« Cette décision appartient au Product Owner, car il est responsable de l'ordre du Product Backlog. »", a("القرار لمالك المنتج لأنه مسؤول عن ترتيب القائمة")],
 ["« Les Developers sont autogérés : ils décident eux-mêmes comment réaliser le travail. »", a("المطوّرون يسيّرون أنفسهم ويقرّرون طريقة العمل")],
 ["« Le Scrum Master ne donne pas d'ordres ; il coache l'équipe et aide à retirer l'obstacle. »", a("سكرام ماستر لا يأمر، بل يدرّب ويساعد على إزالة العائق")],
 ["« La qualité ne baisse pas : la Definition of Done doit être respectée. »", a("الجودة لا تنقص: يجب احترام تعريف المنجز")],
 ["« Le périmètre peut être renégocié avec le Product Owner sans changer l'Objectif de Sprint. »", a("يمكن إعادة التفاوض على النطاق دون تغيير هدف السبرينت")],
 ["« Un élément qui ne respecte pas la DoD n'est pas terminé : il retourne dans le Product Backlog. »", a("العنصر غير المنجز يعود إلى قائمة المنتج")],
 ["« Le Sprint dure au maximum un mois ; on ne le prolonge pas. »", a("السبرينت شهر كحد أقصى ولا نمدّده")],
 ["« Seul le Product Owner peut annuler le Sprint, si l'Objectif de Sprint devient obsolète. »", a("مالك المنتج وحده يلغي السبرينت إذا أصبح الهدف بلا فائدة")],
 ["« Le Daily Scrum n'est pas un compte rendu au manager : c'est le moment des Developers pour adapter leur plan. »", a("الاجتماع اليومي ليس تقريراً للمدير")],
 ["« La Sprint Review est une session de travail avec les parties prenantes, pas une simple démonstration. »", a("المراجعة جلسة عمل وليست مجرد عرض")],
 ["« Je propose d'en parler à la prochaine Rétrospective pour améliorer notre façon de travailler. »", a("أقترح مناقشة ذلك في الاسترجاع القادم")],
 ["« Cela respecte le pilier de la transparence / de l'inspection / de l'adaptation. »", a("هذا يحترم عمود الشفافية / الفحص / التكيّف")],
 ["« Cela montre la valeur de courage / d'ouverture / de respect / d'engagement / de concentration. »", a("هذا يبيّن قيمة الشجاعة / الانفتاح / الاحترام...")],
 ["« La vélocité moyenne est de … points ; il faut donc … Sprints, soit … semaines. »", a("متوسط السرعة ... نقطة، إذن ... سبرينت، أي ... أسابيع")],
 ["« J'arrondis au Sprint supérieur, car on ne fait pas un demi-Sprint. »", a("أقرّب إلى الأعلى لأنه لا يوجد نصف سبرينت")]], [64, 36], cls="t ct"))

add("X3", X_, "Les nombres à connaître · checklist de la veille", f"""
{T(["Nombre", "C'est quoi ?", "بالعربية"], [
 ["<b>1 · 1 · ≤ 10</b>", "1 PO · 1 SM · équipe de 10 personnes ou moins", a("مالك منتج · سكرام ماستر · 10 أو أقل")],
 ["<b>3 · 5 · 3</b>", "3 responsabilités · 5 événements · 3 artefacts", a("3 أدوار · 5 أحداث · 3 قطع")],
 ["<b>3 · 5</b>", "3 piliers · 5 valeurs", a("3 أعمدة · 5 قيم")], ["<b>3</b>", "3 engagements : Product Goal · Sprint Goal · DoD", a("3 التزامات")],
 ["<b>1 mois</b>", "durée maximale d'un Sprint", a("أقصى مدة للسبرينت")], ["<b>8 · 15 · 4 · 3</b>", "Planning 8 h · Daily 15 min · Review 4 h · Rétro 3 h", a("المدد القصوى")],
 ["<b>4 · 12</b>", "4 valeurs et 12 principes du Manifeste", a("4 قيم و12 مبدأ")], ["<b>2001 · 17</b>", "année du Manifeste · nombre d'experts", a("سنة البيان · عدد الخبراء")],
 ["<b>6</b>", "lettres d'INVEST", a("6 حروف")], ["<b>4</b>", "catégories MoSCoW", a("4 فئات")]], [20, 56, 24], cls="t ct")}
{H("Checklist de la veille")}
{UL(['<span class="cb"></span>Je sais dessiner le cycle Scrum de mémoire (D1).', '<span class="cb"></span>Je sais dire QUI fait quoi : PO / SM / Developers (C4, J1).',
 '<span class="cb"></span>Je connais les 3 piliers et les 5 valeurs (B3).', '<span class="cb"></span>Je sais 8 · 15 · 4 · 3 et « Sprint ≤ 1 mois » (D4).',
 '<span class="cb"></span>Je sais écrire un Product Goal, une user story, une DoD, un Sprint Goal (J3).', '<span class="cb"></span>Je sais calculer une vélocité et une fourchette (F3).',
 '<span class="cb"></span>Je sais justifier un V/F avec une règle (J2, X2).', '<span class="cb"></span>J\'ai imprimé ce PDF et le grand PDF SCRUM, avec des onglets.'])}
{AR("<p>ليلة الامتحان: لا تتعلّم أشياء جديدة. أعِد الرسم (D1)، والجدول «من يفعل ماذا» (C4)، والأرقام في هذه الصفحة، والجمل الجاهزة (X2). نَم جيداً. يوم الامتحان: اقرأ كل سؤال مرتين، وابدأ بما تعرفه، وبرّر كل جواب.</p>")}
""")

# =================================================================== M résumés
M_ = "M · Résumés"
add("M1", M_, "Tout Scrum sur une page", f"""
{T(["Bloc", "À savoir par cœur"], [
 ["<b>Scrum</b>", "Cadre <b>léger</b>, volontairement incomplet, basé sur l'<b>empirisme</b> et le <b>Lean</b>, pour les problèmes complexes"],
 ["<b>3 piliers</b>", "Transparence · Inspection · Adaptation"],
 ["<b>5 valeurs</b>", "Engagement · Concentration · Ouverture · Respect · Courage"],
 ["<b>Scrum Team</b>", "1 PO + 1 SM + Developers · ≤ 10 · pluridisciplinaire · autogérée · sans chef ni sous-équipe"],
 ["<b>Product Owner</b>", "Une personne · valeur · Product Backlog (Product Goal, éléments, ordre) · seul à annuler un Sprint"],
 ["<b>Scrum Master</b>", "Efficacité de l'équipe · coach · leader au service · obstacles · aide l'équipe, le PO, l'organisation"],
 ["<b>Developers</b>", "Sprint Backlog · qualité (DoD) · adaptent le plan chaque jour · estiment"],
 ["<b>Sprint</b>", "≤ 1 mois, durée fixe, contient tous les événements"],
 ["<b>Planning</b>", "≤ 8 h · Pourquoi (Sprint Goal) · Quoi · Comment"],
 ["<b>Daily</b>", "15 min · Developers · progression vers le Sprint Goal"],
 ["<b>Review</b>", "≤ 4 h · avec les parties prenantes · session de travail → backlog ajusté"],
 ["<b>Rétrospective</b>", "≤ 3 h · Scrum Team · améliorer la façon de travailler"],
 ["<b>Artefacts</b>", "Product Backlog ↔ Product Goal · Sprint Backlog ↔ Sprint Goal · Increment ↔ DoD"],
 ["<b>Pratiques</b>", "User story · INVEST · Planning Poker · Fibonacci · vélocité · burndown · MoSCoW · Kanban (non obligatoires)"]], [20, 80], cls="t ct")}
{AR("<p><b>سكرام في سطور</b>: إطار عمل خفيف يعتمد على التجربة. فريق صغير (مالك منتج + سكرام ماستر + مطوّرون) يعمل في سبرينتات لا تتجاوز شهراً. في كل سبرينت: تخطيط، اجتماع يومي، مراجعة مع الزبائن، واسترجاع لتحسين العمل. ثلاث قوائم/قطع: قائمة المنتج، قائمة السبرينت، والزيادة. والهدف دائماً: تسليم شيء مفيد يعمل، بانتظام.</p>")}
""")

add("M2", M_, "La carte mentale de Scrum", f"""
{_mindmap()}
{T(["Si on te demande…", "Pense à…"], [["« Qui décide ? »", "QUOI = PO · COMMENT = Developers · AIDE = SM"], ["« Combien de temps ? »", "1 mois · 8 h · 15 min · 4 h · 3 h"],
 ["« Qu'est-ce qui est terminé ? »", "Ce qui respecte la Definition of Done"], ["« Pourquoi Scrum marche ? »", "Empirisme : transparence, inspection, adaptation"],
 ["« Que fait le SM face à un problème ? »", "Il coache, il facilite, il fait retirer l'obstacle ; il ne commande pas"]], [36, 64], cls="t ct")}
{AR("<p>إذا تذكّرت هذه الخريطة، تذكّرت سكرام كله: <b>3 أدوار · 5 أحداث · 3 قطع · 3 التزامات · 3 أعمدة · 5 قيم</b>. ارسمها بيدك على ورقة بيضاء قبل الامتحان. بالتوفيق!</p>")}
{KEY("Redessine cette carte de mémoire la veille de l'examen. Si tu peux la refaire, tu connais Scrum.")}
""")

# =================================================================== index
DOC.index = [
 ("1-2-4-All", "F4"), ("Adaptation", "B3"), ("Agile (définition)", "B1"), ("Annuler un Sprint", "C2 D2"), ("Artefacts", "E1"),
 ("Autogérée", "C1"), ("Burndown", "F3"), ("Calcul de vélocité", "F3 J3"), ("Carte mentale", "M2"), ("Cascade", "B1"),
 ("Critères d'acceptation", "F1 E3"), ("Daily Scrum", "D3"), ("Definition of Done", "E3"), ("Developers", "C4"), ("Durées (timebox)", "D4 X3"),
 ("Empirisme", "B3"), ("Epic", "F1"), ("Étude de cas", "J3"), ("Événements", "D1"), ("Examen (méthode)", "A2 X1"),
 ("Fibonacci", "F2"), ("Increment", "E3"), ("INVEST", "F1"), ("Itératif / incrémental", "B1"), ("Kanban", "F4"),
 ("Manifeste agile", "B2"), ("Mots français difficiles", "V5"), ("MoSCoW", "F4"), ("Nombres à connaître", "X3"), ("Phrases d'examen", "X2"),
 ("Piliers (3)", "B3"), ("Planning Poker", "F2"), ("Product Backlog", "E2"), ("Product Goal", "E1 J3"), ("Product Owner", "C2"),
 ("Qui fait quoi ?", "C4 J1"), ("Refinement", "D4"), ("Résumé", "M1"), ("Rétrospective", "D4"), ("Scrum Master", "C3"),
 ("Scrum Team", "C1"), ("Sprint", "D2"), ("Sprint Backlog", "E2"), ("Sprint Goal", "E1 E2"), ("Sprint Planning", "D2"),
 ("Sprint Review", "D3"), ("Starfish", "F4"), ("Story points", "F2"), ("User story", "F1"), ("Valeurs (5)", "B3"),
 ("Vocabulaire", "V1-V4"), ("Vrai / faux", "J2"),
]
