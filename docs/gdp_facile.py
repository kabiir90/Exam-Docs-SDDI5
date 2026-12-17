# -*- coding: utf-8 -*-
"""GDP facile : Gestion de Projet IT expliquée très simplement, en français facile + arabe. Build: py make_pdf.py gdp_facile

Public : débutant en gestion de projet et en français. Chaque notion = explication simple + analogie « comme à un enfant »
+ encadré en arabe + schéma + « à retenir ». Contenu conforme aux supports du Pr Mbida et à docs/gdp.py (aide-mémoire complet,
examens réels corrigés). Ici : comprendre, retenir, s'entraîner (jeux, toutes les questions réelles en court, examen blanc).
"""
from pdfgen import COVER, Doc, H, KEY, OL, T, UL

DOC = Doc(
    title="GDP facile · français + arabe",
    footer="Gestion de Projet IT facile · FR + العربية",
    pdf="GDP_Facile_FR_AR_Comprendre.pdf",
    toc_panels=2,
    cover=COVER(
        kicker="Comprendre · réviser · réussir", year="2026 – 2027",
        title="GESTION<br>DE PROJET<br>FACILE", badge="FR · عربي", title_size="42", title_lh=".95", title_ls="-.03",
        subtitle="Tous les outils du Pr Mbida expliqués simplement · français facile + شرح بالعربية · schémas · calculs pas à pas · vocabulaire · jeux corrigés · toutes les questions réelles · examen blanc corrigé",
        boxes=("<b>5e année SDDI · parcours GL</b><br>Gestion de Projet IT · Pr. Mohamed MBIDA", "<b>Sam. 19/12/2026 · 16h30 – 18h30</b><br>2 h · questions + exercice en 4 étapes"),
        howto_title="MODE D'EMPLOI",
        howto="Chaque page : <b>explication simple</b> → <b>★ comme à un enfant</b> → <b>encadré en arabe</b> → <b>schéma</b> → <b>À RETENIR</b>. Lis <b>A → D</b>, puis le cas <b>E</b>. Mot inconnu ? Vocabulaire <b>V</b>. Entraîne-toi avec <b>J</b>, <b>Q</b> (toutes les vraies questions) et l'<b>examen blanc S</b>. La veille : <b>X</b> et <b>M</b>.",
        legend="<b>A</b> Commencer ici · <b>B</b> Le projet et qui décide · <b>C</b> Les outils de décision · <b>D</b> Les risques · <b>E</b> Le cas d'examen · <b>V</b> Vocabulaire · <b>J</b> Jeux corrigés · <b>Q</b> Questions réelles · <b>S</b> Examen blanc · <b>X</b> Réussir l'examen · <b>M</b> Résumés",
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
table.vt td{text-align:center}table.vt td:first-child{text-align:left}
.toc a{padding:.05mm 0 !important}
.calc{font-family:Consolas,"Courier New",monospace;font-size:7pt;background:#efefef;padding:1mm 1.6mm;margin:0 0 1.6mm;line-height:1.35}
.ans p{margin:.3mm 0}
""",
)
add = DOC.add


# ------------------------------------------------------------------ helpers
def AR(t, title="بالعربية · شرح بسيط"):
    return f'<div class="ar"><div class="art">{title}</div>{t}</div>'


def KID(t):
    return f'<div class="kid">{t}</div>'


def a(t):
    return f'<div class="a">{t}</div>'


def L(t):
    """Texte latin ou chiffres à l'intérieur de l'arabe."""
    return f"<span dir='ltr'>{t}</span>"


def Q(n, title):
    return f'<div class="q">{n}. {title}</div>'


def A(html):
    return f'<div class="ans">{html}</div>'


def VOC(rows):
    return T(["Mot du cours", "Sens très simple", "العربية"], [[f"<b>{f}</b>", s, a(r)] for f, s, r in rows], [26, 48, 26], cls="t vo")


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


def _oval(cx, cy, w, h, t, fs=8.6):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{w / 2}" ry="{h / 2}" fill="#000" stroke="#000"/>' + _txt(cx, cy, [t], fs, True, "#fff")


def _diam(cx, cy, w, h, lines, fs=8.2):
    pts = f"{cx},{cy - h / 2} {cx + w / 2},{cy} {cx},{cy + h / 2} {cx - w / 2},{cy}"
    return f'<polygon points="{pts}" fill="#e6e6e6" stroke="#000" stroke-width="1.3"/>' + _txt(cx, cy, lines, fs, True)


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
def _chain():
    """La chaîne de décision du cours : du problème à la réalisation."""
    steps = [["1. QQOQCP", "décrire le", "problème"], ["2. 5 POURQUOI", "trouver la", "vraie cause"], ["3. BRAINSTORM", "trouver des", "solutions"],
             ["4. VOTE PONDÉRÉ", "pré-classer", "(notes 1-5)"], ["5. MATRICE", "décider", "(notes 1-10, %)"]]
    b = ""
    for i, s in enumerate(steps):
        cx = 52 + i * 104
        b += _rect(cx, 30, 94, 44, s, "#000" if i in (1, 4) else "#fff", "#fff" if i in (1, 4) else "#000", fs=8, rx=4)
        if i < 4:
            b += _ar(f"M{cx + 47},30 L{cx + 57},30")
    steps2 = [["6. SWOT", "vérifier la", "solution"], ["7. WBS + PLAN", "découper,", "planifier"], ["8. RISQUES", "RBS,", "criticité"],
              ["9. LOGIGRAMME", "dessiner", "le flux"], ["10. CAPITALISER", "garder les", "leçons"]]
    b += _ar("M468,52 L468,64 L52,64 L52,74")
    for i, s in enumerate(steps2):
        cx = 52 + i * 104
        b += _rect(cx, 98, 94, 44, s, "#e6e6e6", fs=8, rx=4)
        if i < 4:
            b += _ar(f"M{cx + 47},98 L{cx + 57},98")
    b += _t(260, 134, "COMPRENDRE (1-2) → CHERCHER (3) → CHOISIR (4-6) → RÉALISER en maîtrisant les risques (7-9) → APPRENDRE (10)", 8, "700", "middle")
    return _svg(520, 140, b)


def _triangle():
    b = '<polygon points="160,10 40,130 280,130" fill="#f2f2f2" stroke="#000" stroke-width="1.6"/>'
    b += _txt(160, 76, ["PROJET", "réussi"], 10, True)
    b += _rect(160, 12, 92, 22, ["DÉLAI · الوقت"], "#000", "#fff", fs=8.4, rx=3)
    b += _rect(52, 130, 96, 22, ["COÛT · التكلفة"], "#000", "#fff", fs=8.4, rx=3)
    b += _rect(268, 130, 104, 22, ["QUALITÉ · الجودة"], "#000", "#fff", fs=8.4, rx=3)
    b += _t(340, 40, "Si on tire un coin,", 8.4, "700") + _t(340, 54, "les deux autres bougent :", 8.4, "700")
    b += _t(340, 74, "• plus vite → plus cher", 8.2) + _t(340, 88, "  ou moins bon", 8.2)
    b += _t(340, 104, "• moins cher → plus lent", 8.2) + _t(340, 118, "  ou moins bon", 8.2)
    return _svg(520, 146, b)


def _power():
    names = [("Fonctionnelle", 1), ("Facilitateur", 0), ("Coordonnateur", 2), ("Matricielle", 3), ("Par projets", 5)]
    b = _t(4, 12, "Pouvoir du chef de projet  (سلطة رئيس المشروع)", 9, "800")
    for i, (n, p) in enumerate(names):
        y = 26 + i * 22
        b += _t(4, y + 12, n, 8.6, "700")
        b += f'<rect x="110" y="{y}" width="300" height="16" fill="#fff" stroke="#000"/>'
        if p:
            b += f'<rect x="110" y="{y}" width="{p * 60}" height="16" fill="#000"/>'
        lab = ["très faible", "aucun : il motive et fait communiquer", "moyen : il NÉGOCIE", "partagé : 2 chefs", "FORT : équipe à lui"][i]
        b += _t(418, y + 12, lab, 7.8)
    return _svg(560, 140, b)


def _why():
    rows = ["PROBLÈME : les modifications sont écrasées", "Pourquoi ? → deux personnes enregistrent la même tâche",
            "Pourquoi ? → la 2e sauvegarde remplace la 1re", "Pourquoi ? → l'UPDATE ne vérifie pas l'état d'avant",
            "Pourquoi ? → aucune gestion des accès simultanés prévue"]
    b = ""
    for i, r in enumerate(rows):
        x = 10 + i * 22
        b += _rect(x + 150, 14 + i * 24, 300, 20, [r], "#000" if i == 0 else "#fff", "#fff" if i == 0 else "#000", fs=7.8, rx=3)
        b += _ar(f"M{x + 8},{24 + i * 24} L{x + 8},{36 + i * 24} L{x + 28},{36 + i * 24}")
    b += _rect(260, 140, 330, 22, ["CAUSE RACINE : pas de contrôle de version → on corrige ÇA"], "#000", "#fff", fs=8.2, rx=3)
    return _svg(520, 156, b)


def _swot():
    b = ""
    cells = [(0, 0, "S · FORCES", "ce qu'on fait bien", "نقاط القوة", "#000", "#fff"), (1, 0, "W · FAIBLESSES", "ce qui nous manque", "نقاط الضعف", "#d6d6d6", "#000"),
             (0, 1, "O · OPPORTUNITÉS", "chances à saisir dehors", "الفرص", "#fff", "#000"), (1, 1, "T · MENACES", "dangers venant de dehors", "التهديدات", "#fff", "#000")]
    for c, r, t1, t2, t3, fill, fg in cells:
        x, y = 90 + c * 210, 22 + r * 58
        b += f'<rect x="{x}" y="{y}" width="200" height="52" fill="{fill}" stroke="#000" stroke-width="1.3" stroke-dasharray="{"4 3" if (c, r) == (1, 1) else "0"}"/>'
        b += _txt(x + 100, y + 26, [t1, t2, t3], 8.4, True, fg)
    b += _t(4, 52, "INTERNE", 9, "800") + _t(4, 64, "(dedans,", 7.6) + _t(4, 74, "on contrôle)", 7.6)
    b += _t(4, 110, "EXTERNE", 9, "800") + _t(4, 122, "(dehors, on", 7.6) + _t(4, 132, "ne contrôle pas)", 7.6)
    b += _t(190, 14, "POSITIF (aide)", 8.4, "800", "middle") + _t(400, 14, "NÉGATIF (gêne)", 8.4, "800", "middle")
    return _svg(520, 140, b)


def _wbs():
    b = _rect(260, 16, 230, 22, ["0 · Corriger les écrasements (projet)"], "#000", "#fff", fs=8.2, rx=3)
    blocks = [["1.0 Gestion", "planifier", "suivre"], ["2.0 Conception", "champ version", "message"], ["3.0 Dévelop.", "lire version", "contrôler"],
              ["4.0 Tests", "2 éditions", "en même temps"], ["5.0 Livraison", "mise en prod", "doc, bilan"]]
    b += _ar("M260,27 L260,40")
    b += '<line x1="52" y1="40" x2="468" y2="40" stroke="#000" stroke-width="1.3"/>'
    for i, bl in enumerate(blocks):
        cx = 52 + i * 104
        b += _ar(f"M{cx},40 L{cx},52")
        b += _rect(cx, 78, 94, 50, bl, "#fff", fs=8, rx=3)
    b += _t(260, 122, "Niveau 0 = projet · niveau 1 = grands blocs · niveau 2 = tâches (un verbe + un responsable)", 8, "700", "middle")
    return _svg(520, 128, b)


def _rbs():
    b = _rect(260, 16, 150, 22, ["RBS · les risques"], "#000", "#fff", fs=8.6, rx=3)
    fam = [["TECHNIQUES", "bug, panne,", "piratage"], ["ORGANISATION", "budget, délai,", "coordination"], ["HUMAINS", "absence, pas formé,", "erreur"],
           ["ENVIRONNEMENT", "électricité,", "fournisseur en panne"]]
    b += _ar("M260,27 L260,40") + '<line x1="66" y1="40" x2="454" y2="40" stroke="#000" stroke-width="1.3"/>'
    for i, f in enumerate(fam):
        cx = 66 + i * 129
        b += _ar(f"M{cx},40 L{cx},52")
        b += _rect(cx, 76, 118, 46, f, "#e6e6e6" if i % 2 else "#fff", fs=8.2, rx=3)
    return _svg(520, 104, b)


def _crit():
    """Matrice probabilité × gravité avec 4 zones N1-N4."""
    b = _t(4, 12, "Probabilité ↑", 8.4, "800")
    shades = {1: "#ffffff", 2: "#d9d9d9", 3: "#9a9a9a", 4: "#000000"}
    for p in range(5, 0, -1):
        for g in range(1, 6):
            s = p * g
            z = 1 if s <= 4 else 2 if s <= 9 else 3 if s <= 15 else 4
            x, y = 60 + (g - 1) * 46, 18 + (5 - p) * 24
            b += f'<rect x="{x}" y="{y}" width="46" height="24" fill="{shades[z]}" stroke="#000" stroke-width=".8"/>'
            b += _txt(x + 23, y + 12, [f"N{z}"], 8, True, "#fff" if z >= 3 else "#000")
        b += _t(48, 18 + (5 - p) * 24 + 16, str(p), 8.4, "700", "middle")
    for g in range(1, 6):
        b += _t(60 + (g - 1) * 46 + 23, 150, str(g), 8.4, "700", "middle")
    b += _t(175, 162, "Impact / gravité →", 8.4, "800", "middle")
    for i, (z, t) in enumerate([(1, "N1 acceptable → on surveille"), (2, "N2 risque projet → on agit"), (3, "N3 risque entreprise → on alerte"), (4, "N4 inacceptable → on change le plan")]):
        y = 30 + i * 26
        b += f'<rect x="320" y="{y}" width="16" height="14" fill="{shades[z]}" stroke="#000"/>' + _t(342, y + 11, t, 8)
    b += _t(320, 150, "(illustration : l'échelle exacte", 7.4) + _t(320, 160, "dépend du projet)", 7.4)
    return _svg(520, 168, b)


def _risk_cycle():
    steps = [["1 IDENTIFIER", "brainstorming", "+ check-list → RBS"], ["2 ÉVALUER", "gravité ×", "probabilité"], ["3 TRAITER", "éliminer, réduire,", "transférer, accepter"],
             ["4 PILOTER", "suivre état et", "tendance"], ["5 CAPITALISER", "noter les leçons", "pour la suite"]]
    b = ""
    for i, s in enumerate(steps):
        cx = 52 + i * 104
        b += _rect(cx, 30, 94, 46, s, "#000" if i == 4 else "#fff", "#fff" if i == 4 else "#000", fs=8, rx=4)
        if i < 4:
            b += _ar(f"M{cx + 47},30 L{cx + 57},30")
    b += _ar("M468,53 L468,70 L52,70 L52,53", dash=True)
    b += _t(260, 84, "la capitalisation nourrit la check-list du PROCHAIN projet (risques connus)", 8, "700", "middle")
    return _svg(520, 90, b)


def _logi():
    X = 140
    b = _oval(X, 16, 90, 22, "DÉBUT")
    b += _ar(f"M{X},27 L{X},38")
    b += _rect(X, 52, 170, 26, ["Charger la tâche", "+ son n° de version (v5)"], fs=8)
    b += _ar(f"M{X},65 L{X},76")
    b += _rect(X, 88, 170, 22, ["L'utilisateur modifie"], fs=8)
    b += _ar(f"M{X},99 L{X},110")
    b += _rect(X, 122, 170, 22, ["Envoyer données + v5"], fs=8)
    b += _ar(f"M{X},133 L{X},146")
    b += _diam(X, 172, 150, 50, ["Version en base", "toujours v5 ?"])
    b += _ar(f"M{X + 75},172 L282,172", "OUI", 250, 166)
    b += _rect(360, 172, 152, 30, ["Enregistrer, passer en v6", "+ confirmation"], fs=8)
    b += _ar("M436,172 L458,172") + _oval(486, 172, 52, 22, "FIN")
    b += _ar(f"M{X},197 L{X},216", "NON", X + 18, 211, "start")
    b += _rect(X, 232, 190, 30, ["REFUSER : message clair", "+ montrer la nouvelle version"], "#e6e6e6", fs=8)
    b += _ar(f"M{X + 95},232 L486,232 L486,184", "ou abandonne", 360, 226)
    b += _ar(f"M{X - 95},232 L22,232 L22,88 L{X - 85},88", dash=True)
    b += _t(28, 256, "↺ boucle : l'utilisateur reprend son édition avec les nouvelles données", 7.8, "700")
    return _svg(520, 262, b)


def _vp_mmc():
    b = _rect(130, 40, 230, 66, ["VOTE PONDÉRÉ (VP)", "notes 1 à 5 × coefficients donnés", "(×5, ×4, ×3, ×2)", "= PRÉ-CLASSEMENT rapide"], "#fff", fs=8.2, rx=4)
    b += _ar("M247,40 L275,40", "puis", 261, 34)
    b += _rect(390, 40, 230, 66, ["MATRICE MULTICRITÈRE (MMC)", "notes 1 à 10 × poids en %", "(tirés du texte, total 100 %)", "= DÉCISION finale"], "#000", "#fff", fs=8.2, rx=4)
    return _svg(520, 80, b)


def _mindmap():
    b = _rect(260, 100, 120, 34, ["GESTION DE", "PROJET IT"], "#000", "#fff", fs=9, rx=6)
    nodes = [(80, 26, ["PROJET", "délai · coût · qualité", "3 piliers"]), (260, 24, ["QUI DÉCIDE ?", "5 structures", "facilitateur / coordo."]),
             (440, 26, ["COMPRENDRE", "QQOQCP", "5 Pourquoi"]), (440, 100, ["CHOISIR", "brainstorming", "VP → MMC · SWOT"]),
             (440, 178, ["RÉALISER", "WBS · plan d'action", "logigramme"]), (260, 184, ["RISQUES", "RBS · G = Ic+Id+Iq", "C = G × P"]),
             (80, 178, ["APPRENDRE", "capitalisation", "retour d'expérience"]), (80, 100, ["BONUS", "analyse transac.", "Karpman"])]
    for x, y, lines in nodes:
        b += f'<line x1="260" y1="100" x2="{x}" y2="{y}" stroke="#000" stroke-width="1"/>'
    b += _rect(260, 100, 120, 34, ["GESTION DE", "PROJET IT"], "#000", "#fff", fs=9, rx=6)
    for x, y, lines in nodes:
        b += _rect(x, y, 140, 40, lines, "#fff", fs=8, rx=4)
    return _svg(520, 206, b)


# =================================================================== A commencer ici
A_ = "A · Commencer ici"

add("A1", A_, "La gestion de projet en une histoire : l'appli FlowTask", f"""
<p class="sm">Une petite entreprise utilise une application de tâches, <b>FlowTask</b>. Un jour, <b>Ali</b> et <b>Sara</b> modifient la même tâche en même temps. Sara enregistre après Ali… et <b>le travail d'Ali disparaît</b>, sans message. C'est un <b>problème</b>. Le chef de projet doit le régler avec <b>un seul développeur</b>, <b>2 semaines</b> et <b>peu d'argent</b>. Pour ne pas se tromper, il suit une <b>chaîne d'outils</b> : c'est TOUT le cours.</p>
{_chain()}
{KID("Tu as mal au ventre. Le médecin ne donne pas un médicament au hasard : il <b>pose des questions</b> (QQOQCP), cherche <b>la vraie cause</b> (5 Pourquoi), pense à <b>plusieurs remèdes</b> (brainstorming), les <b>compare</b> (vote, matrice), choisit le meilleur, prévoit ce qui peut <b>mal tourner</b> (risques) et note tout dans ton <b>dossier</b> pour la prochaine fois (capitalisation).")}
{AR(f"<p>إدارة المشروع = تنظيم عمل يُنجز مرة واحدة، بهدف واضح، في وقت محدد وبميزانية محددة.</p><p>في الامتحان، الأستاذ يعطي <b>مشكلة</b> في تطبيق (مثل {L('FlowTask')}) ويطلب منك اتباع السلسلة: وصف المشكلة ← إيجاد السبب الحقيقي ← اقتراح حلول ← مقارنتها بالتنقيط ← اختيار الأفضل ← رسم مخطط الحل.</p>")}
{KEY("Le prof suit toujours ce même chemin. Si tu connais la chaîne, tu sais où tu en es dans chaque question.")}
""")

add("A2", A_, "Ton examen · comment utiliser ce PDF · plan sur 3 jours", f"""
{T(["Partie de l'examen", "Ce qu'il demande", "Pages pour réviser"], [
 ["<b>I. Questions de compréhension</b> (10 + 1 bonus)", "Une question = un outil : définir, dire à quoi il sert, donner un exemple IT", "B, C, D · toutes les vraies questions en <b>Q1-Q3</b>"],
 ["<b>II. Exercice en 4 étapes</b>", "Un cas (bug d'une appli) : 1) trier 10 solutions · 2) vote pondéré · 3) matrice multicritère · 4) logigramme (ou WBS)", "C3, C4, C7, <b>E1-E3</b>, examen blanc <b>S</b>"]], [28, 46, 26])}
{AR(f"<p><b>الامتحان:</b> السبت {L('19/12')} من {L('16h30')} إلى {L('18h30')}، ساعتان.</p><ol><li>جزء أول: 10 أسئلة فهم قصيرة + سؤال إضافي (تعريف + فائدة + مثال).</li><li>جزء ثاني: تمرين تطبيقي من 4 مراحل: تصنيف الحلول، التصويت المرجّح، المصفوفة متعددة المعايير، ثم المخطط ({L('logigramme')}).</li></ol><p>في امتحان {L('2026-27')} كانت الوثائق <b>غير مسموحة</b>: يجب أن تحفظ.</p>")}
{H("Plan de révision sur 3 jours")}
{T(["Jour", "Matin", "Après-midi", "Soir"], [
 ["<b>Mer. 16/12</b>", "A, B (projet, structures)", "C1-C4 (5 Pourquoi, VP, MMC)", "Vocabulaire V1-V2 + jeu J1"],
 ["<b>Jeu. 17/12</b>", "C5-C7 (SWOT, WBS, logigramme)", "D1-D3 (risques, calculs)", "Le cas E1-E3 + jeu J2-J3"],
 ["<b>Ven. 18/12</b>", "Toutes les vraies questions Q1-Q3 (cache la réponse)", "<b>Examen blanc S1</b> en 2 h, puis corrigé S2-S4", "X1-X3 + résumés M1-M2, dormir tôt"]], [16, 28, 30, 26])}
{KEY("Samedi matin : seulement M1 (une page) et les formules de X3. Pas de nouveau contenu le jour J.")}
""")

# =================================================================== B projet et qui décide
B_ = "B · Le projet et qui décide"

add("B1", B_, "C'est quoi un projet ? Les 3 critères et les 3 piliers", f"""
<p class="sm">Un <b>projet</b> est un travail <b>temporaire</b> (il a un début et une fin) qui produit un résultat <b>unique</b>, avec un <b>objectif</b> précis, un <b>délai</b> et un <b>budget</b>. Ce n'est pas une <b>opération</b> (travail répété tous les jours).</p>
{KID("Organiser <b>ton anniversaire</b> = un projet (une seule fois, une date, un budget, un but : une belle fête). Faire la vaisselle chaque soir = une opération.")}
{_triangle()}
{T(["Les 3 piliers", "Question simple", "Exemple FlowTask"], [["<b>Technique</b>", "Est-ce que ça marche bien ?", "le code, les tests, la qualité"],
 ["<b>Fonctionnel</b>", "Est-ce bien organisé et géré ?", "planning de 2 semaines, réunions, suivi"], ["<b>Financier</b>", "Qui paie, combien ?", "le budget donné par la direction"]], [22, 38, 40])}
{AR(f"<p><b>المشروع</b> = عمل مؤقت (له بداية ونهاية) ينتج نتيجة فريدة، بهدف ووقت وميزانية.</p><p><b>معايير النجاح الثلاثة</b>: احترام الوقت، احترام التكلفة، والجودة (الأداء). إذا غيّرت واحدًا يتأثر الآخران.</p><p><b>الركائز الثلاث</b>: تقنية، وظيفية (التسيير والتنظيم)، مالية.</p>")}
{T(["Mot", "Sens simple"], [["<b>Livrable</b>", "ce qu'on remet (code, document)"], ["<b>Jalon</b>", "date-clé de contrôle (« fin des tests vendredi »)"], ["<b>Parties prenantes</b>", "toutes les personnes concernées"], ["<b>Sponsor</b>", "celui qui paie et soutient"], ["<b>Efficace / efficient</b>", "atteindre le but / sans gaspiller"]], [26, 74])}
{KEY("Projet = temporaire + unique + objectif + délai + budget. Réussite = délai + coût + qualité.")}
""")

add("B2", B_, "Qui commande ? Les 5 structures d'organisation", f"""
<p class="sm">La <b>structure organisationnelle</b> dit <b>qui commande qui</b> dans l'entreprise. Elle décide si le chef de projet peut <b>ordonner</b> ou s'il doit <b>convaincre</b>.</p>
{_power()}
{T(["Structure", "Image simple", "À retenir pour l'examen"], [
 ["<b>Fonctionnelle</b>", "chaque service dans son coin (info, compta…)", "le projet passe d'un service à l'autre, lent"],
 ["<b>Facilitateur</b>", "un animateur", "<b>aucune autorité</b> : il garde la <b>communication et la motivation</b>"],
 ["<b>Coordonnateur</b>", "un délégué de la direction", "rattaché à la <b>direction générale</b> → peut <b>négocier</b> avec les chefs de service"],
 ["<b>Matricielle</b>", "chaque personne a 2 chefs", "pouvoir <b>partagé</b>, conflits de priorités"],
 ["<b>Par projets</b>", "une équipe entière pour le projet", "autorité <b>la plus forte</b>, sur l'équipe affectée au projet"]], [20, 32, 48])}
{KID("Facilitateur = le <b>délégué de classe</b> : il ne peut punir personne, il motive et fait passer les messages. Chef par projets = le <b>capitaine</b> d'une équipe de foot : c'est lui qui décide pour son équipe.")}
{AR(f"<p>كلما كانت سلطة رئيس المشروع أقوى، كانت القرارات أسرع.</p><ul><li><b>{L('Facilitateur')}</b>: لا سلطة له، يحافظ على التواصل والتحفيز.</li><li><b>{L('Coordonnateur')}</b>: تابع للإدارة العامة، يستطيع التفاوض مع رؤساء المصالح.</li><li><b>{L('Par projets')}</b>: أقوى سلطة، على أعضاء فريق المشروع.</li></ul>")}
{KEY("Piège : facilitateur ≠ coordonnateur. Facilitateur = 0 pouvoir. Coordonnateur = négocie. Par projets = pouvoir fort.")}
""")

add("B3", B_, "Les rôles · le chef de projet · le PMBOK", f"""
{T(["Rôle", "Ce qu'il fait, en une phrase", "العربية"], [
 ["<b>Chef de projet</b>", "organise, planifie, suit, communique, décide au quotidien", a("رئيس المشروع: ينظم ويخطط ويتابع")],
 ["<b>Client</b>", "exprime le besoin et utilisera le résultat", a("الزبون: صاحب الحاجة")],
 ["<b>Sponsor</b>", "finance et soutient le projet à la direction", a("الممول: يدفع ويدعم")],
 ["<b>Équipe projet</b>", "réalise les tâches (développeurs, testeurs)", a("فريق المشروع: ينجز المهام")],
 ["<b>Facilitateur</b> (en atelier)", "anime la réunion, donne la parole, note tout, reste neutre", a("المنشط: يدير الاجتماع بحياد")]], [22, 52, 26], cls="t ct")}
{H("Les qualités d'un bon chef de projet")}
{UL(["<b>Leader</b> : motiver et guider l'équipe.", "<b>Communicant</b> : informer chaque partie prenante au bon moment.", "<b>Négociateur</b> : obtenir les ressources, gérer les conflits.", "<b>Organisé</b> : planifier, suivre, anticiper les risques."])}
{H("Le PMBOK en simple")}
<p class="sm">Le <b>PMBOK</b> est le <b>guide de référence</b> du PMI (association mondiale des chefs de projet). Il découpe le métier en <b>domaines de connaissances</b> : intégration, contenu, <b>délais</b>, <b>coûts</b>, <b>qualité</b>, ressources humaines, <b>communication</b>, <b>risques</b>, approvisionnements.</p>
{KID("Le PMBOK, c'est le <b>livre de recettes</b> du chef de projet : chaque chapitre explique comment bien gérer une partie (le temps, l'argent, les risques…).")}
{AR(f"<p>{L('PMBOK')} = دليل مرجعي عالمي لإدارة المشاريع، يقسم العمل إلى مجالات: الوقت، التكلفة، الجودة، التواصل، المخاطر...</p>")}
{KEY("Question « pourquoi connaître la structure de l'entreprise ? » → savoir QUI valide, COMMENT obtenir des ressources et QUELS conflits prévoir.")}
""")

# =================================================================== C outils de décision
C_ = "C · Les outils de décision"

add("C1", C_, "QQOQCP et les 5 Pourquoi : trouver la VRAIE cause", f"""
<p class="sm"><b>QQOQCP</b> = 7 questions pour <b>bien décrire</b> un problème : <b>Qui ? Quoi ? Où ? Quand ? Comment ? Combien ? Pourquoi ?</b> Ensuite les <b>5 Pourquoi</b> (méthode Toyota) : on demande « Pourquoi ? » environ 5 fois, avec des <b>faits</b>, jusqu'à la <b>cause racine</b>.</p>
{_why()}
{OL(["Écrire le problème de façon <b>précise et mesurable</b>.", "Réunir l'équipe ; on ne cherche <b>pas de coupable</b>.", "Demander « Pourquoi ? » et répondre par un <b>fait</b>.", "<b>Valider</b> : « si on corrige cette cause, le problème disparaît-il ? »", "<b>Documenter</b>."])}
{KID("Ta plante meurt. Pourquoi ? Elle n'a pas d'eau. Pourquoi ? Tu oublies de l'arroser. Pourquoi ? Elle est cachée derrière le rideau. <b>Vraie cause</b> : on ne la voit pas → on la met près de la table. Acheter une nouvelle plante = un <b>quick-fix</b> : elle mourra aussi.")}
{AR(f"<p><b>{L('QQOQCP')}</b>: سبعة أسئلة لوصف المشكلة: من؟ ماذا؟ أين؟ متى؟ كيف؟ كم؟ لماذا؟</p><p><b>{L('5 Pourquoi')}</b>: نسأل «لماذا؟» خمس مرات تقريبًا حتى نصل إلى <b>السبب الجذري</b>. الحل السريع ({L('quick-fix')}) يعالج العَرَض فقط، فتعود المشكلة.</p>")}
{KEY("Symptôme = ce qu'on voit. Cause racine = ce qui le provoque. Quick-fix = soigner le symptôme → le problème revient. Remède : 5 Pourquoi.")}
""")

add("C2", C_, "Brainstorming et tri des solutions en 3 familles", f"""
<p class="sm">Le <b>brainstorming</b> (remue-méninges) : en groupe, on donne <b>beaucoup d'idées</b>, vite, <b>sans critiquer</b>. Après seulement, on trie.</p>
{T(["Règle du brainstorming", "Pourquoi"], [["Problème bien défini au départ", "tout le monde cherche la même chose"], ["<b>Pas de jugement</b>, pas de critique", "les timides parlent aussi"], ["<b>Quantité &gt; qualité</b>", "plus d'idées = plus de chances d'en avoir une bonne"],
 ["Rebondir sur les idées des autres", "les idées se combinent"], ["Le facilitateur note tout, garde le temps, reste neutre", "personne ne domine"]], [44, 56])}
{H("Trier : 3 questions → 3 familles (étape 1 de l'exercice)")}
{T(["Famille", "Comment la reconnaître", "Exemple FlowTask"], [
 ["<b>A. Règle vraiment</b>", "supprime la cause racine sans gros effet négatif", "vérifier le n° de version (verrou optimiste)"],
 ["<b>B. Temporaire / palliatif</b>", "informe, prévient, réduit… mais le problème peut encore arriver", "email, bouton désactivé, afficher la date"],
 ["<b>C. Crée de nouveaux problèmes</b>", "règle peut-être, mais bloque, ralentit, complique ou fait perdre des données", "bloquer la fiche, file d'attente, recharger la page"]], [24, 44, 32])}
{KID("Ta chambre est en désordre. <b>A</b> : ranger et mettre des boîtes (fini le désordre). <b>B</b> : fermer la porte pour que maman ne voie pas (le désordre reste). <b>C</b> : tout jeter par la fenêtre (plus de désordre… mais un gros nouveau problème !).")}
{AR(f"<p><b>العصف الذهني</b>: نعطي أكبر عدد من الأفكار دون انتقاد، ثم نصنفها.</p><ol><li>حل حقيقي يعالج السبب الجذري.</li><li>حل مؤقت يخفف أو ينبه فقط.</li><li>حل يخلق مشاكل جديدة (بطء، تعقيد، حجب المستخدمين).</li></ol>")}
{KEY("Pour chaque solution, écris UNE ligne de justification : « traite / ne traite pas la cause » + « effet secondaire ».")}
""")

add("C3", C_, "Le vote pondéré pas à pas (notes 1 à 5)", f"""
<p class="sm">On note chaque solution sur chaque critère de <b>1 (très mauvais) à 5 (excellent)</b>. Certains critères <b>comptent plus</b> : on <b>multiplie</b> par leur coefficient, puis on <b>additionne</b>. Le plus grand total gagne. C'est un <b>premier classement rapide</b>.</p>
{OL(["Lire les <b>coefficients donnés</b> (ex. Résolution ×5, Expérience utilisateur ×4, Simplicité ×3, Performance ×2).", "Traduire le texte du prof en notes 1-5 (tableau ci-dessous).", "<b>Multiplier</b> chaque note par son coefficient.", "<b>Additionner</b> → total ; maximum = 5 × (5 + 4 + 3 + 2) = 70.", "<b>Classer</b> et commenter."])}
{T(["Le texte dit…", "Note"], [["« excellent », « parfaitement », « élégant »", "<b>5</b>"], ["« bonne », « correcte », « acceptable »", "<b>4</b>"], ["« moyenne », « modérée »", "<b>3</b>"], ["« lourde », « médiocre », « complexe »", "<b>2</b>"], ["« très mauvaise », « ne résout pas », « extrêmement complexe »", "<b>1</b>"]], [80, 20])}
<p class="sm">⚠ <b>Simplicité</b> : 5 = <b>très simple</b> (« aucun développement » = 5). On note toujours « 5 = favorable ».</p>
<div class="calc">Verrou optimiste : (5×5) + (4×4) + (3×3) + (5×2) = 25 + 16 + 9 + 10 = 60 / 70<br>Afficher la date : (2×5) + (3×4) + (5×3) + (5×2) = 10 + 12 + 15 + 10 = 47 / 70</div>
{KID("Choisir un vélo : solidité compte ×3, couleur compte ×1. Vélo A : solide 5, couleur 2 → 5×3 + 2×1 = 17. Vélo B : solide 2, couleur 5 → 2×3 + 5×1 = 11. A gagne : la solidité compte plus.")}
{AR(f"<p><b>التصويت المرجّح</b>: نعطي نقطة من {L('1')} إلى {L('5')} لكل حل في كل معيار، نضربها في معامل المعيار ثم نجمع. المجموع الأكبر يفوز. هو ترتيب أولي سريع.</p>")}
{KEY("Erreur n°1 : additionner sans multiplier. Écris toujours UNE ligne de calcul complète dans ta copie.")}
""")

add("C4", C_, "La matrice multicritère pas à pas (notes 1 à 10 et %)", f"""
<p class="sm">La <b>matrice multicritère (MMC)</b> sert à la <b>décision finale</b>. Tu choisis toi-même <b>4 critères</b> à partir du <b>paragraphe</b> du sujet, tu leur donnes un <b>poids en %</b> (total <b>100 %</b>), tu notes de <b>1 à 10</b>, tu multiplies, tu additionnes : note sur 10.</p>
{T(["Si le texte dit…", "… le critère est", "… poids"], [["« priorité absolue », « avant tout »", "ce sujet (ex. intégrité des données)", "<b>le plus fort</b> (≈ 40 %)"],
 ["« budget serré », « 2 semaines », « un seul développeur »", "simplicité / maintenabilité", "fort (≈ 30 %)"], ["« simple d'utilisation », « réactive »", "expérience utilisateur / performance", "moyen (10-20 %)"]], [40, 36, 24])}
<div class="calc">Score = (note C1 × 0,40) + (note C2 × 0,30) + (note C3 × 0,20) + (note C4 × 0,10)<br>Verrou optimiste : 10×0,4 + 7×0,3 + 7×0,2 + 9×0,1 = 4 + 2,1 + 1,4 + 0,9 = 8,4 / 10</div>
{_vp_mmc()}
{T(["", "Vote pondéré", "Matrice multicritère"], [["Rôle", "pré-classer vite", "décider objectivement"], ["Critères", "généraux, <b>donnés</b>", "tirés du <b>contexte</b>"], ["Poids", "coefficients ×5, ×4…", "<b>%</b>, total 100 %"], ["Notes", "1 à 5", "1 à 10"]], [20, 40, 40])}
{AR(f"<p><b>المصفوفة متعددة المعايير</b> هي القرار النهائي: نستخرج {L('4')} معايير من نص الوضعية، نعطيها أوزانًا بالنسبة المئوية مجموعها {L('100 %')}، ننقط من {L('1')} إلى {L('10')}، نضرب ونجمع.</p><p>الأستاذ يهتم بـ<b>ترتيب الأولويات</b> أكثر من الأرقام الدقيقة.</p>")}
{KEY("Le VP peut mettre en haut une solution simple qui ne règle rien : c'est sa LIMITE. La MMC corrige ça. Dis-le dans ta copie !")}
""")

add("C5", C_, "Le SWOT : regarder dedans et dehors", f"""
<p class="sm">Le <b>SWOT</b> est un outil de <b>diagnostic</b> : avant de décider, on regarde nos <b>forces</b> et <b>faiblesses</b> (dedans, <b>interne</b>) et les <b>opportunités</b> et <b>menaces</b> (dehors, <b>externe</b>).</p>
{_swot()}
{T(["Exemple : la solution « verrou optimiste »", "Positif", "Négatif"], [["<b>Interne</b>", "Forces : aucune perte, simple, rapide", "Faiblesses : l'utilisateur doit parfois ressaisir"],
 ["<b>Externe</b>", "Opportunités : technique connue, documentée", "Menaces : beaucoup de conflits si les utilisateurs augmentent"]], [30, 35, 35])}
{H("Quand l'utiliser en gestion de projet IT ?")}
{UL(["<b>Avant le projet</b> : faut-il le lancer ?", "<b>Pour vérifier la solution choisie</b> après la matrice (pas de faiblesse grave ?).", "<b>Pour trouver des risques</b> : les faiblesses et menaces deviennent des risques (RBS)."])}
{T(["Limites du SWOT (question possible)"], [["mots un peu flous · ne pas l'utiliser seul · prend du temps · frontière interne / externe pas toujours claire · on sous-estime les concurrents"]])}
{KID("Avant un match : <b>forces</b> = on court vite ; <b>faiblesses</b> = notre gardien est petit ; <b>opportunités</b> = il fait beau, terrain parfait ; <b>menaces</b> = l'autre équipe a un grand attaquant.")}
{AR(f"<p>{L('SWOT')}: نقاط القوة ونقاط الضعف (داخلية، نتحكم فيها) + الفرص والتهديدات (خارجية، لا نتحكم فيها). نستعمله قبل المشروع، للتحقق من الحل المختار، ولاكتشاف المخاطر.</p>")}
{KEY("S et W = INTERNE. O et T = EXTERNE. Ne mélange jamais.")}
""")

add("C6", C_, "Découper le travail : WBS et plan d'action", f"""
<p class="sm">La <b>WBS</b> (Work Breakdown Structure) est l'<b>arbre de tout le travail</b> : le projet en haut, les grands blocs, puis les petites tâches. Elle dit <b>QUOI</b> faire, <b>sans dates</b> (elle est <b>statique</b>).</p>
{_wbs()}
{H("Pourquoi faire une WBS ? (question réelle 2025-26)")}
{UL(["<b>Ne rien oublier</b> (tout le travail est listé).", "<b>Estimer</b> le temps et le <b>budget</b>, contrôler les coûts.", "Base du <b>planning</b> (PERT, Gantt).", "Donner <b>un responsable</b> à chaque tâche.", "Voir les tâches <b>critiques</b>, décider <b>faire ou sous-traiter</b>.", "<b>Suivre</b> l'avancement."])}
{T(["", "WBS", "Plan d'action"], [["Contient", "toutes les tâches, en arbre", "les actions dans l'ordre"], ["Le temps ?", "<b>non</b>", "<b>oui</b> : dates, durées"], ["Répond à", "QUOI faire ?", "QUI ? QUAND ? AVEC QUOI ? comment savoir si c'est réussi ?"]], [18, 36, 46])}
{KID("Préparer un couscous : WBS = <b>la liste</b> (acheter, éplucher, cuire la viande, cuire la semoule, servir). Plan d'action = <b>qui fait quoi et à quelle heure</b> (maman cuit la viande à 11 h, toi tu épluches à 10 h).")}
{AR(f"<p>{L('WBS')} = شجرة تقسم كل العمل إلى كتل ثم مهام صغيرة، بدون تواريخ. فائدتها: عدم نسيان أي عمل، تقدير الوقت والميزانية، تعيين مسؤول لكل مهمة، المتابعة. <b>خطة العمل</b> تضيف: من؟ متى؟ بأي وسائل؟ وكيف نقيس النجاح؟</p>")}
{KEY("WBS = arbre, pas de temps. Plan d'action = dates + responsables + ressources + mesure du succès.")}
""")

add("C7", C_, "Le logigramme : dessiner le chemin (étape 4)", f"""
<p class="sm">Un <b>logigramme</b> est un <b>dessin</b> d'un processus, étape par étape, avec les <b>décisions</b>. Formes à connaître : <b>ovale</b> = début / fin · <b>rectangle</b> = action · <b>losange</b> = question OUI / NON · <b>flèche</b> = ordre.</p>
{_logi()}
{OL(["Toujours un ovale <b>DÉBUT</b> et un ovale <b>FIN</b>.", "Une action = un rectangle avec un <b>verbe</b>.", "Une question = un losange avec deux sorties <b>OUI</b> et <b>NON</b>.", "Montrer les <b>deux chemins</b> : succès et conflit (erreur).", "Prévoir le <b>retour</b> (reprendre l'édition)."])}
{AR(f"<p>المخطط ({L('logigramme')}): بيضوي = بداية/نهاية، مستطيل = فعل، معين = سؤال بنعم/لا، أسهم = الترتيب. يجب إظهار طريقين: النجاح والخطأ.</p><p>متى نستعمله؟ لتحليل عملية موجودة وإيجاد مكان الخلل، أو لتصميم الحل الجديد وشرحه للفريق.</p>")}
{KEY("Le prof note : formes correctes · les 4 étapes du texte dans l'ordre · chemin succès (v5 → v6) · chemin conflit (refus + message + reprise).")}
""")

# =================================================================== D risques
D_ = "D · Les risques"

add("D1", D_, "Les risques : définition, les 5 étapes, la RBS", f"""
<p class="sm">Un <b>risque</b> est un problème qui <b>pourrait arriver</b> (pas encore arrivé). Un <b>problème</b> est déjà là. Gérer les risques = « les <b>gérer plutôt que les subir</b> », du début du projet jusqu'à la mise en production.</p>
{_risk_cycle()}
{H("La RBS : ranger les risques en 4 familles")}
{_rbs()}
{KID("Avant un voyage en voiture : on <b>liste</b> ce qui peut arriver (pneu crevé, pas d'essence, bouchons), on voit ce qui est <b>grave</b> et <b>probable</b>, on <b>agit</b> (roue de secours, plein d'essence), on <b>surveille</b> pendant la route, et on <b>note</b> pour le prochain voyage.")}
{AR(f"<p><b>الخطر</b> = مشكلة قد تقع مستقبلًا. مراحل التسيير: تحديد ← تقييم ← معالجة ← قيادة ومتابعة ← رسملة الدروس.</p><p><b>{L('RBS')}</b> = شجرة تصنف المخاطر إلى 4 عائلات: تقنية، تنظيمية، بشرية، بيئية. فائدتها: عدم نسيان أي خطر، وتنظيم التقييم، وقائمة تحقق للمشاريع القادمة.</p>")}
{KEY("Identifier = brainstorming (risques nouveaux) + check-list (risques connus), rangés dans la RBS.")}
""")

add("D2", D_, "Calculer : gravité et criticité (avec exemples)", f"""
<div class="calc">GRAVITÉ   = Impact coût (Ic) + Impact délai (Id) + Impact qualité (Iq)      chaque impact de 1 à 5<br>CRITICITÉ = GRAVITÉ × PROBABILITÉ (P)                                     P de 1 à 5</div>
{T(["Risque", "Ic", "Id", "Iq", "Gravité", "P", "Criticité"], [["Le seul développeur est malade", "3", "5", "2", "3+5+2 = 10", "2", "10×2 = <b>20</b>"],
 ["La correction crée un nouveau bug", "2", "3", "4", "9", "3", "<b>27</b>"], ["Perte de données (race condition)", "2", "2", "5", "9", "4", "<b>36</b>"]], [34, 7, 7, 7, 16, 7, 22], cls="t vt")}
{_crit()}
{H("Exercice éclair (fais-le, puis regarde)")}
<p class="sm">Ic = 2, Id = 4, Iq = 3, P = 3 → gravité = <b>2 + 4 + 3 = 9</b> → criticité = <b>9 × 3 = 27</b> → risque important : action <b>préventive</b> (baisser P) + plan de secours.</p>
{KID("Tomber dans les escaliers : <b>gravité</b> = à quel point ça fait mal ; <b>probabilité</b> = est-ce que ça arrive souvent. Un risque qui fait très mal ET arrive souvent = <b>très critique</b>.")}
{AR(f"<p><b>الخطورة</b> = أثر التكلفة + أثر الوقت + أثر الجودة.</p><p><b>الحرجية</b> = الخطورة × الاحتمال. كلما كانت الحرجية أكبر، كان الخطر أولى بالمعالجة.</p>")}
{KEY("Gravité = ADDITION des 3 impacts. Criticité = MULTIPLICATION par la probabilité. Ne pas inverser.")}
""")

add("D3", D_, "Traiter, piloter, capitaliser · bonus : analyse transactionnelle", f"""
{T(["Ordre du cours", "Action", "Exemple"], [["1. Peut-on le <b>supprimer</b> ?", "<b>Éliminer</b>", "ne pas migrer les données : juste ajouter une colonne"],
 ["2. Sinon, <b>moins probable</b> ?", "action <b>préventive</b>", "tests automatiques avant livraison"], ["3. Sinon, <b>moins grave</b> ?", "action <b>curative</b>", "plan de retour arrière prêt"],
 ["4. Sinon ?", "<b>transférer</b> (assurance, prestataire) ou <b>accepter</b>", "support externe d'astreinte"]], [30, 32, 38])}
<p class="sm"><b>Piloter</b> = suivre chaque risque : état (latent / actif), traitement (non traité / en réduction / maîtrisé), tendance (mieux / pire). <b>Capitaliser</b> = écrire ce qui s'est passé et ce qui a marché : au projet suivant, ces risques sont <b>déjà connus</b>, mieux estimés, et les solutions déjà testées.</p>
{AR(f"<p><b>الرسملة</b> = تسجيل الدروس المستفادة (المخاطر التي وقعت، الحلول التي نجحت) في قائمة مرجعية. في المشروع القادم نعرف المخاطر مسبقًا ونقدّرها أفضل ونعالجها أسرع.</p>")}
{H("Bonus : analyse transactionnelle (Eric Berne)")}
{T(["État du moi", "Comment il parle", "العربية"], [["<b>Parent</b>", "règles, jugement ou protection : « Il faut… », « Tu aurais dû… »", a("الوالد: أوامر وأحكام")],
 ["<b>Adulte</b>", "faits, calme, raisonnement : « Regardons les chiffres »", a("الراشد: وقائع وعقل")], ["<b>Enfant</b>", "émotions, spontanéité : « C'est pas juste ! »", a("الطفل: مشاعر وعفوية")]], [18, 58, 24], cls="t ct")}
<p class="sm"><b>Triangle de Karpman</b> (à éviter en réunion) : <b>Persécuteur</b> (« c'est ta faute »), <b>Sauveur</b> (fait le travail des autres), <b>Victime</b> (« on ne peut rien faire »). Pour en sortir : parler en <b>Adulte</b>, des <b>faits</b>, chercher une <b>cause</b> pas un coupable, donner à chacun sa responsabilité.</p>
{KEY("Ordre de traitement : éliminer → prévenir (P) → corriger (impact) → transférer / accepter → capitaliser.")}
""")

# =================================================================== E le cas d'examen
E_ = "E · Le cas d'examen (FlowTask = TeamTrack)"

add("E1", E_, "Le cas expliqué simplement · étape 1 : trier les 10 solutions", f"""
<p class="sm">Même cas en <b>2025-26 (TeamTrack)</b> et <b>2026-27 (FlowTask)</b> : deux personnes modifient la même tâche ; la 2e efface le travail de la 1re sans prévenir (<b>race condition</b>, « conflit d'écriture »). Cause : un <b>UPDATE simple</b> qui ne vérifie pas l'état d'avant.</p>
<div class="calc">10 h 00  Ali ouvre la tâche          Sara ouvre la même tâche<br>10 h 02  Ali change le titre, enregistre ✔<br>10 h 03  Sara change la description, enregistre ✔ … avec l'ANCIEN titre → le travail d'Ali est perdu</div>
{T(["Solution", "En une phrase", "Famille"], [
 ["1 Verrou <b>optimiste</b>", "vérifier le n° de version avant d'enregistrer", "<b>A ✔ règle</b>"], ["2 Dernier écrit gagne", "ne rien changer", "B ✘ statu quo"],
 ["3 Verrou <b>pessimiste</b>", "bloquer la fiche pendant qu'un autre l'édite", "C ~ blocages"], ["4 Journalisation", "tout garder, fusionner à la main", "C ~ très lourd"],
 ["5 Désactiver le bouton", "empêche le double-clic d'UNE personne", "B ✘ palliatif"], ["6 Email", "prévenir les autres… trop tard", "B ✘ palliatif"],
 ["7 Fusion automatique", "mélanger les 2 versions", "C ~ risqué"], ["8 File d'attente", "traiter un enregistrement à la fois", "C ~ lent, lourd"],
 ["9 Recharger toutes les 10 s", "fait perdre ce qu'on tape", "C ✘"], ["10 Afficher la date", "informe seulement", "B ✘ palliatif"]], [26, 50, 24], cls="t ct")}
{AR(f"<p>المشكلة: شخصان يعدلان نفس المهمة في نفس الوقت، فيمحو الثاني عمل الأول دون أن يعلم. الحل الأفضل: <b>القفل المتفائل</b>: لكل مهمة رقم نسخة، وعند الحفظ نتحقق أن الرقم لم يتغير، وإلا نرفض ونُعلم المستخدم.</p>")}
{KEY("Seule solution propre : 1. Les 3, 4, 8 règlent mais avec un coût (C). Les 2, 5, 6, 10 ne traitent pas la cause (B).")}
""")

add("E2", E_, "Étapes 2 et 3 : vote pondéré puis matrice (résultats)", f"""
{T(["Solution", "Résol. ×5", "UX ×4", "Simpl. ×3", "Perf. ×2", "VP /70"], [["1 Verrou optimiste", "5", "4", "3", "5", "<b>60</b>"], ["10 Horodatage", "2", "3", "5", "5", "47"],
 ["4 Journalisation", "5", "2", "1", "3", "42"], ["5 Désactiver bouton", "1", "3", "5", "5", "42"], ["3 Verrou pessimiste", "5", "1", "2", "2", "39"], ["2 Dernier écrit gagne", "1", "1", "5", "5", "34"]], [36, 13, 13, 13, 13, 12], cls="t vt")}
<p class="sm"><b>Commentaire qui rapporte des points</b> : l'horodatage (2e) et le bouton ne règlent rien, mais la simplicité ×3 et la performance ×2 les poussent en haut → <b>limite du VP</b> → on fait la MMC.</p>
{T(["Critère tiré du paragraphe « TaskSync »", "Mot du texte", "Poids"], [["C1 Intégrité des données", "« priorité : garantir l'intégrité (plus de perte) »", "<b>40 %</b>"],
 ["C2 Simplicité / maintenabilité", "« budget serré », « 2 semaines », « un seul développeur »", "<b>30 %</b>"], ["C3 Expérience utilisateur", "« interface simple »", "<b>20 %</b>"], ["C4 Performance", "« interface réactive »", "<b>10 %</b>"]], [34, 52, 14])}
<div class="calc">Optimiste : 10×0,4 + 7×0,3 + 7×0,2 + 9×0,1 = 8,40 / 10   ← 1er<br>Pessimiste : 9×0,4 + 4×0,3 + 2×0,2 + 3×0,1 = 5,50 · Journalisation : 9×0,4 + 2×0,3 + 4×0,2 + 5×0,1 = 5,50</div>
{AR(f"<p>النتيجة: القفل المتفائل الأول في التصويت المرجّح ({L('60/70')}) وفي المصفوفة ({L('8,4/10')}). المعيار الأهم هو سلامة البيانات ({L('40 %')}) لأن النص يقول إنها الأولوية.</p>")}
{KEY("Décision : verrouillage optimiste, 1er dans les DEUX méthodes, écart net (+2,9).")}
""")

add("E3", E_, "Étape 4 et variantes possibles le jour J", f"""
<p class="sm"><b>Étape 4</b> : dessiner le logigramme du verrou optimiste (page <b>C7</b>) : charger tâche + version → modifier → envoyer données + version → <b>losange</b> « même version ? » → OUI : enregistrer, version +1 (v5 → v6), confirmer → FIN · NON : refuser, message clair + nouvelles données, proposer de reprendre.</p>
{H("Ce qui peut changer au prochain examen")}
{T(["Élément", "Possibilités", "Comment réagir"], [
 ["Le problème", "double paiement · surbooking · lenteur d'une API · plantages · panne réseau", "même chaîne : cause → tri → VP → MMC → conception"],
 ["Étape ajoutée", "<b>5 Pourquoi</b> (cause non donnée)", "page C1 : 5 « pourquoi » factuels + validation"],
 ["Dernière étape", "WBS · RBS · plan d'action · logigramme", "pages C6, D1, C7"],
 ["Les coefficients / %", "différents", "toujours : multiplier puis additionner ; total 100 %"]], [20, 44, 36])}
{H("Mots de l'énoncé à repérer")}
{T(["Mot", "Sens simple", "العربية"], [["race condition / conflit d'écriture", "deux écritures en même temps, l'une efface l'autre", a("تعارض الكتابة المتزامنة")],
 ["verrouillage optimiste", "on vérifie la version au moment d'enregistrer", a("القفل المتفائل")], ["verrouillage pessimiste", "on bloque la fiche dès qu'on l'ouvre", a("القفل المتشائم")],
 ["intégrité des données", "aucune donnée perdue ou fausse", a("سلامة البيانات")], ["maintenable", "facile à corriger et faire évoluer", a("سهل الصيانة")], ["statu quo", "on ne change rien", a("إبقاء الوضع كما هو")]], [32, 44, 24], cls="t vo")}
{KEY("Le cas a été le MÊME deux années de suite : connais-le par cœur. Si le cas change, applique la même méthode.")}
""")

# =================================================================== V vocabulaire
V_ = "V · Vocabulaire FR → sens simple → arabe"

add("V1", V_, "Vocabulaire 1 : le projet, les rôles, l'organisation", VOC([
 ("Projet", "travail unique et temporaire, avec objectif, délai, budget", "مشروع"), ("Opération", "travail répété tous les jours", "عملية روتينية"),
 ("Objectif", "ce qu'on veut obtenir, mesurable", "هدف"), ("Livrable", "ce qu'on remet (code, document)", "مُخرَج / منتوج مسلَّم"),
 ("Jalon", "date-clé de contrôle", "معلم زمني"), ("Délai", "le temps donné pour finir", "الأجل / المدة"), ("Coût / budget", "l'argent prévu et dépensé", "التكلفة / الميزانية"),
 ("Qualité / performance", "le résultat fait bien ce qui est demandé", "الجودة / الأداء"), ("Parties prenantes", "toutes les personnes concernées", "الأطراف المعنية"),
 ("Sponsor", "celui qui paie et soutient", "الممول / الراعي"), ("Chef de projet", "celui qui organise et suit", "رئيس المشروع"),
 ("Structure organisationnelle", "qui commande qui", "الهيكل التنظيمي"), ("Autorité hiérarchique", "le droit de donner des ordres", "السلطة التسلسلية"),
 ("Facilitateur", "anime, sans pouvoir", "المُيسِّر / المنشط"), ("Coordonnateur", "relie les services, peut négocier", "المنسق"),
 ("Matricielle", "deux chefs pour une personne", "مصفوفية"), ("Négocier", "discuter pour se mettre d'accord", "التفاوض"),
 ("Ressources", "personnes, temps, argent, outils", "الموارد"), ("Contrainte", "une limite à respecter", "قيد"), ("Efficace / efficient", "atteindre le but / sans gaspiller", "فعال / ناجع"),
]))

add("V2", V_, "Vocabulaire 2 : les outils, les calculs, les risques", VOC([
 ("Cause racine", "la vraie cause, au fond", "السبب الجذري"), ("Symptôme", "ce qu'on voit du problème", "العَرَض"), ("Quick-fix", "réparation rapide du symptôme", "حل سريع ترقيعي"),
 ("Brainstorming", "chercher beaucoup d'idées sans critiquer", "العصف الذهني"), ("Critère", "un point de comparaison", "معيار"), ("Pondération / poids", "l'importance d'un critère", "الترجيح / الوزن"),
 ("Coefficient", "nombre par lequel on multiplie", "معامل"), ("Vote pondéré", "notes × coefficients, pré-classement", "التصويت المرجّح"), ("Matrice multicritère", "notes × %, décision finale", "مصفوفة متعددة المعايير"),
 ("Diagnostic interne / externe", "regarder dedans / dehors", "تشخيص داخلي / خارجي"), ("Décomposer", "couper en petits morceaux", "تفكيك / تقسيم"), ("Logigramme", "dessin d'un processus avec décisions", "مخطط انسيابي"),
 ("Risque", "problème qui pourrait arriver", "خطر"), ("Probabilité", "la chance que ça arrive", "الاحتمال"), ("Impact", "les dégâts si ça arrive", "الأثر"),
 ("Gravité", "Ic + Id + Iq", "الخطورة"), ("Criticité", "gravité × probabilité", "الحرجية"), ("Préventif / curatif", "avant (baisser P) / après (baisser l'impact)", "وقائي / علاجي"),
 ("Transférer", "donner le risque à un autre (assurance)", "نقل الخطر"), ("Capitalisation", "garder les leçons pour la suite", "رسملة الخبرة"),
 ("Retour d'expérience", "ce qu'on a appris du projet", "الدروس المستفادة"), ("Justifier", "dire POURQUOI", "التعليل"),
]))

add("V3", V_, "Les mots des consignes d'examen (pour bien comprendre la question)", T(["Mot de la consigne", "Ce que le prof veut", "العربية"], [
 ["<b>Définissez</b>", "donner le sens exact en 1-2 phrases", a("عرِّف")], ["<b>Expliquez</b>", "dire comment ça marche et pourquoi", a("اشرح")],
 ["<b>Citez</b>", "donner une liste, sans long texte", a("اذكر")], ["<b>Décrivez brièvement</b>", "2-3 lignes par élément", a("صِف باختصار")],
 ["<b>Justifiez</b>", "donner la raison (avec un mot du texte)", a("علِّل / برِّر")], ["<b>Comparez / différence</b>", "points communs et différences (tableau)", a("قارن / ما الفرق")],
 ["<b>Proposez</b>", "donner votre solution ou définition", a("اقترح")], ["<b>Représentez à l'aide d'un schéma</b>", "faire un dessin avec flèches", a("مثِّل برسم تخطيطي")],
 ["<b>Distinguez</b>", "séparer en catégories", a("ميِّز / صنِّف")], ["<b>Extrayez</b>", "prendre les informations dans le texte", a("استخرج")],
 ["<b>Attribuez une pondération</b>", "donner un % à chaque critère", a("أعطِ وزنًا")], ["<b>Concevez</b>", "construire (ex. un logigramme)", a("صمِّم")],
 ["<b>Pertinent</b>", "bien adapté, utile ici", a("ملائم / مناسب")], ["<b>Préalable</b>", "qui vient avant", a("مسبق")], ["<b>Ne se valent pas</b>", "ne sont pas toutes aussi bonnes", a("ليست متساوية")],
 ["<b>À compléter</b>", "remplir le tableau du sujet", a("أكمل")]], [30, 46, 24], cls="t vo"))

# =================================================================== J jeux
J_ = "J · Jeux corrigés"

add("J1", J_, "Jeu 1 : quel outil pour cette situation ?", T(["Situation", "Outil", "Pourquoi"], [
 ["On ne sait pas bien décrire le problème", "<b>QQOQCP</b>", "7 questions pour cadrer"], ["Le serveur plante, on redémarre chaque jour", "<b>5 Pourquoi</b>", "on soigne le symptôme : chercher la cause"],
 ["Il faut trouver beaucoup d'idées de solutions", "<b>Brainstorming</b>", "quantité, sans juger"], ["15 idées : faire un premier tri rapide", "<b>Vote pondéré</b>", "notes 1-5 × coefficients"],
 ["Choisir la solution finale selon le budget et les priorités", "<b>Matrice multicritère</b>", "critères du contexte, %"], ["Lancer ou non un nouveau produit sur le marché", "<b>SWOT</b>", "interne + externe"],
 ["Lister tout le travail à faire", "<b>WBS</b>", "arbre des tâches"], ["Savoir qui fait quoi et quand", "<b>Plan d'action</b>", "dates, responsables"],
 ["Montrer à l'équipe le chemin d'un traitement avec ses décisions", "<b>Logigramme</b>", "ovale, rectangle, losange"], ["Ranger tous les risques possibles", "<b>RBS</b>", "4 familles"],
 ["Savoir quel risque traiter en premier", "<b>Criticité</b>", "gravité × probabilité"], ["Ne pas refaire les mêmes erreurs au prochain projet", "<b>Capitalisation</b>", "retour d'expérience"],
 ["Réunion tendue : « c'est sa faute ! »", "<b>Analyse transactionnelle</b>", "parler en Adulte, sortir de Karpman"]], [50, 22, 28], cls="t ct"))

add("J2", J_, "Jeu 2 : vrai ou faux ? (pièges)", T(["Affirmation", "V/F", "Correction"], [
 ["Le facilitateur a une forte autorité sur l'équipe", "<b>F</b>", "aucune autorité ; il motive et fait communiquer"], ["Dans la structure par projets, le chef a l'autorité la plus forte", "<b>V</b>", "équipe dédiée sous son autorité"],
 ["La WBS donne les dates des tâches", "<b>F</b>", "elle est statique ; les dates = planning / plan d'action"], ["Gravité = Ic × Id × Iq", "<b>F</b>", "c'est une ADDITION : Ic + Id + Iq"],
 ["Criticité = gravité × probabilité", "<b>V</b>", "formule du cours"], ["Opportunités et menaces sont internes", "<b>F</b>", "elles sont EXTERNES"],
 ["En brainstorming, on critique les mauvaises idées tout de suite", "<b>F</b>", "pas de jugement, quantité d'abord"], ["Le vote pondéré sert à la décision finale", "<b>F</b>", "pré-classement ; la décision = MMC"],
 ["Dans la MMC, le total des poids = 100 %", "<b>V</b>", "obligatoire"], ["Un quick-fix règle définitivement le problème", "<b>F</b>", "il traite le symptôme, le problème revient"],
 ["Désactiver le bouton règle le conflit entre deux utilisateurs", "<b>F</b>", "il n'aide qu'UN utilisateur (double-clic)"], ["Un logigramme montre le succès ET l'erreur", "<b>V</b>", "deux chemins obligatoires"],
 ["La capitalisation se fait au début du projet", "<b>F</b>", "à la fin ; elle sert au projet SUIVANT"], ["Un risque est un problème déjà arrivé", "<b>F</b>", "un risque PEUT arriver"],
 ["Les poids exacts comptent plus que l'ordre des priorités", "<b>F</b>", "l'ORDRE compte le plus (NB du prof)"]], [52, 8, 40], cls="t ct"))

add("J3", J_, "Jeu 3 : calculs à refaire (cache la réponse)", f"""
{Q("C1", "Risque : Ic = 4, Id = 3, Iq = 5, P = 2. Gravité ? Criticité ?")}{A("Gravité = 4 + 3 + 5 = <b>12</b> · Criticité = 12 × 2 = <b>24</b>.")}
{Q("C2", "Risque : Ic = 1, Id = 2, Iq = 1, P = 5. Lequel est plus critique, C1 ou C2 ?")}{A("Gravité = 4 · criticité = 4 × 5 = <b>20</b> &lt; 24 → C1 est plus critique (même si C2 arrive plus souvent).")}
{Q("C3", "Vote pondéré (Fiabilité ×5, UX ×4, Simplicité ×3, Coût ×2) : notes 4, 3, 5, 2")}{A("4×5 + 3×4 + 5×3 + 2×2 = 20 + 12 + 15 + 4 = <b>51 / 70</b>.")}
{Q("C4", "Matrice (40 %, 30 %, 20 %, 10 %) : notes 8, 6, 9, 5")}{A("8×0,4 + 6×0,3 + 9×0,2 + 5×0,1 = 3,2 + 1,8 + 1,8 + 0,5 = <b>7,3 / 10</b>.")}
{Q("C5", "Poids proposés : 50 %, 30 %, 30 %, 10 %. Correct ?")}{A("<b>Non</b> : total = 120 %. Corriger, par ex. 40 / 30 / 20 / 10 = 100 %.")}
{Q("C6", "Texte : « priorité absolue : aucun double paiement ; petite équipe ; délai 3 semaines ; paiement rapide ». Ordre des critères ?")}{A("1 Fiabilité financière (le plus fort) · 2 Simplicité / délai · 3 Expérience client (rapidité) · 4 Coût. Ex. 40 / 25 / 20 / 15 %.")}
{AR(f"<p>تذكر: الخطورة = <b>جمع</b> الآثار الثلاثة. الحرجية = الخطورة <b>×</b> الاحتمال. التصويت المرجّح: النقطة × المعامل ثم الجمع. المصفوفة: النقطة × النسبة ثم الجمع، والمجموع {L('100 %')}.</p>")}
{KEY("Écris toujours la formule, puis le calcul, puis le résultat : même avec une erreur de calcul, la méthode donne des points.")}
""")

# =================================================================== Q questions réelles
Q_ = "Q · Toutes les questions réelles (réponses courtes)"

add("Q1", Q_, "Examen 2026-27 : les 11 questions (FlowTask)", T(["Question réelle", "Réponse courte à développer (4-6 lignes)"], [
 ["1. Deux contextes où utiliser le SWOT en GDP IT", "(1) avant-projet : décider de lancer le projet ; (2) vérifier la solution choisie / trouver des risques (faiblesses + menaces → RBS)"],
 ["2. Utilité du QQOQCP", "cadrer un problème de façon complète et factuelle (qui, quoi, où, quand, comment, combien, pourquoi) avant d'analyser ; 1re étape des 5 Pourquoi"],
 ["3. Rôle d'un facilitateur", "structure : aucune autorité, garde la communication et la motivation ; en atelier : anime, donne la parole, note toutes les idées, garde le temps, reste neutre"],
 ["4. Plan d'action vs WBS", "WBS = arbre statique de TOUT le travail, sans dates ; plan d'action = actions ordonnées avec responsables, dates, ressources, risques, mesures de succès"],
 ["5. Méthode d'évaluation des risques + formule", "matrice de criticité : Gravité = Ic + Id + Iq ; Criticité = Gravité × Probabilité ; zones N1 à N4"],
 ["6. MMC avec critères différents du VP ?", "OUI : VP = pré-classement, critères généraux ; MMC = décision, critères et % tirés du contexte de l'entreprise"],
 ["7. Deux usages du logigramme", "(1) analyser un processus existant pour voir où il casse ; (2) concevoir et expliquer le nouveau flux à l'équipe (succès / conflit)"],
 ["8. Pourquoi connaître la structure de l'entreprise ?", "savoir qui décide et valide, comment obtenir les ressources (ordonner ou négocier), quels conflits prévoir"],
 ["9. Mesurer la gravité d'un risque, intérêt", "Gravité = Ic + Id + Iq ; avec la probabilité → criticité ; intérêt : classer les risques et traiter les plus graves d'abord"],
 ["10. Apport de la capitalisation", "les leçons vont dans la check-list : risques connus au projet suivant, mieux estimés, solutions déjà testées → moins de surprises"],
 ["Bonus. Sortir du triangle de Karpman", "Persécuteur / Sauveur / Victime → parler en Adulte, faits, cause pas coupable, chacun sa responsabilité"]], [34, 66], cls="t ct"))

add("Q2", Q_, "Examen 2025-26 : les 10 questions (TeamTrack)", T(["Question réelle", "Réponse courte à développer"], [
 ["1. Schéma de la séquence des outils de GDP", "dessiner la chaîne : QQOQCP → 5 Pourquoi → brainstorming → VP → MMC → SWOT → WBS / plan → risques → logigramme → capitalisation (page A1)"],
 ["2. Besoin auquel répondent les 5 Pourquoi", "trouver la CAUSE RACINE au lieu de traiter le symptôme ; questions factuelles, puis validation"],
 ["3. Structure où le chef a le plus d'autorité ; sur qui ?", "structure PAR PROJETS ; sur les membres de l'équipe projet affectés au projet et sur les ressources du projet"],
 ["4. Objectifs / avantages de la WBS", "ne rien oublier · estimer temps et budget · base du planning · un responsable par tâche · tâches critiques · faire ou sous-traiter · suivi"],
 ["5. Définition personnelle du SWOT + étape d'utilisation", "grille qui croise forces / faiblesses internes et opportunités / menaces externes pour décider ; avant-projet, choix de solution, identification des risques"],
 ["6. Conséquence d'un quick-fix ; outil pour corriger", "le problème revient (symptôme traité, dette, coûts) ; outil : 5 Pourquoi pour la cause racine, puis brainstorming → VP → MMC"],
 ["7. Critères et pondération : VP vs MMC", "VP : critères généraux, coefficients ×5…, notes 1-5, pré-sélection · MMC : critères du contexte, % total 100, notes 1-10, décision"],
 ["8. Deux situations où un logigramme est utile", "analyser l'existant (où ça casse) · concevoir / communiquer la nouvelle solution ; aussi documenter une procédure"],
 ["9. Calcul de la criticité ; apport de la RBS", "C = (Ic + Id + Iq) × P ; RBS = arbre des risques par familles : identification complète, organisée, check-list réutilisable"],
 ["10. Capitalisation et maîtrise des risques", "les retours d'expérience alimentent le référentiel : risques connus, estimations meilleures, parades déjà testées"]], [34, 66], cls="t ct"))

add("Q3", Q_, "Les questions probables (pas encore tombées)", T(["Question possible", "Réponse courte"], [
 ["Définissez un projet ; ses critères de réussite", "temporaire, unique, objectif, délai, budget ; réussite = délai + coût + qualité"],
 ["Les 3 piliers d'un projet + exemple IT", "technique (tests, sécurité) · fonctionnel (planning, réunions) · financier (budget serveurs, licences)"],
 ["Facilitateur vs coordonnateur", "facilitateur : aucune autorité, communication / motivation · coordonnateur : rattaché à la direction, peut négocier"],
 ["Règles du brainstorming", "problème défini · pas de jugement · quantité &gt; qualité · rebondir · facilitateur neutre qui note tout"],
 ["Interne / externe dans le SWOT ; 2 limites", "interne = S, W (ressources, compétences) ; externe = O, T (marché, concurrence) · limites : flou, pas seul, coûteux, frontière floue"],
 ["Construire la RBS d'un projet web", "techniques (bug, panne), organisationnels (budget, délai), humains (départ d'un dev), environnementaux (panne fournisseur)"],
 ["Les stratégies de traitement d'un risque", "éliminer · réduire la probabilité (préventif) · réduire l'impact (curatif) · transférer · sinon accepter"],
 ["Pourquoi le VP ne suffit pas ?", "coefficients non liés au contexte : une solution simple qui ne règle rien peut être en haut → MMC"],
 ["Le PMBOK", "guide de référence du PMI ; domaines : intégration, contenu, délais, coûts, qualité, RH, communication, risques, approvisionnements"],
 ["Les états du moi (bonus)", "Parent (règles), Adulte (faits), Enfant (émotions) ; viser Adulte ↔ Adulte en réunion"],
 ["Exercice : trouver la cause par 5 Pourquoi", "5 « pourquoi » factuels, du symptôme à la cause, puis vérifier « si on corrige, ça disparaît ? »"]], [36, 64], cls="t ct"))

# =================================================================== S examen blanc
S_ = "S · Examen blanc corrigé (2 h)"

add("S1", S_, "Sujet : questions + cas « LivraisonExpress »", f"""
<p class="xs muted">Fais-le en 2 h, sans regarder le corrigé (S2-S4). Même forme que le vrai examen.</p>
{H("Partie I — compréhension (10 points)")}
{OL(["Définissez un projet et ses trois critères de réussite.", "Quelle structure donne le moins d'autorité au chef de projet ? Que fait-il alors ?", "Différence entre un symptôme et une cause racine. Donnez un exemple IT.",
 "Citez 4 règles du brainstorming.", "Un risque a Ic = 3, Id = 4, Iq = 2 et P = 4. Calculez gravité et criticité.", "Citez les 4 familles d'une RBS avec un exemple chacune.",
 "Pourquoi fait-on une matrice multicritère après un vote pondéré ?", "Donnez les formes d'un logigramme et leur sens.", "À quoi sert la WBS ? Différence avec le planning.",
 "<b>Bonus</b> : en réunion, un collègue dit « tout est la faute du testeur ». Quel rôle de Karpman ? Comment réagir ?"])}
{H("Partie II — cas « LivraisonExpress » (10 points)")}
<p class="sm">L'application de livraison <b>plante chaque lundi entre 8 h et 9 h</b>. Les clients ne peuvent plus commander. On a constaté : la mémoire du serveur est pleine le lundi matin ; à 8 h, une tâche génère les <b>rapports de la semaine</b> sur le <b>même serveur</b> que les commandes. Équipe : <b>1 développeur + 1 administrateur système</b>, <b>2 semaines</b>, <b>budget serré</b>. La direction dit : « la <b>disponibilité pour les clients</b> est la <b>priorité absolue</b> ; la solution doit rester <b>simple à maintenir</b> ».</p>
{T(["Étape", "Mission"], [["1", "Faites les <b>5 Pourquoi</b> et donnez la cause racine."],
 ["2", "Triez les 8 solutions en 3 familles : 1 lancer les rapports la nuit sur un serveur séparé · 2 redémarrer le serveur chaque lundi à 7 h 55 · 3 ajouter de la mémoire · 4 envoyer les rapports dans une file d'attente traitée en arrière-plan avec peu de mémoire · 5 afficher « réessayez plus tard » · 6 interdire les commandes le lundi 8 h-9 h · 7 réécrire toute l'appli en microservices · 8 mettre les rapports en cache"],
 ["3", "<b>Vote pondéré</b> : Résolution ×5, Expérience client ×4, Simplicité ×3, Coût ×2 (notes 1-5)."],
 ["4", "<b>Matrice multicritère</b> : 4 critères tirés du texte + poids (total 100 %), notes /10, décision."],
 ["5", "<b>Logigramme</b> du traitement des rapports de la solution choisie."]], [10, 90])}
""")

add("S2", S_, "Corrigé partie I", T(["Q", "Réponse attendue"], [
 ["1", "Travail <b>temporaire</b> (début, fin) pour un résultat <b>unique</b>, avec objectif, délai et budget. Réussite : <b>délai</b> respecté, <b>coût</b> respecté, <b>qualité</b> / performance atteinte."],
 ["2", "Structure <b>facilitateur</b> (aussi fonctionnelle : très faible) : aucune autorité ; il garde la <b>communication</b> et la <b>motivation</b>, il convainc au lieu d'ordonner."],
 ["3", "Symptôme = ce qu'on voit ; cause racine = ce qui le provoque. Ex. symptôme : « le site est lent » ; cause : requête sans index sur la table des commandes. Traiter le symptôme (redémarrer) = quick-fix."],
 ["4", "Problème bien défini · pas de jugement · quantité avant qualité · rebondir sur les idées · un facilitateur neutre qui note tout et garde le temps."],
 ["5", "Gravité = 3 + 4 + 2 = <b>9</b> ; criticité = 9 × 4 = <b>36</b> → risque très critique, à traiter en priorité (préventif + plan de secours)."],
 ["6", "Techniques (panne serveur) · organisationnels (dépassement de délai) · humains (départ du seul développeur) · environnementaux (coupure électrique, fournisseur)."],
 ["7", "Le VP est un pré-classement avec des coefficients généraux : une solution simple qui ne règle rien peut être bien notée. La MMC prend des critères et des % <b>tirés du contexte</b> → décision objective."],
 ["8", "<b>Ovale</b> début / fin · <b>rectangle</b> action · <b>losange</b> décision OUI / NON · <b>flèches</b> ordre ; montrer chemin succès et chemin erreur."],
 ["9", "WBS : arbre de <b>tout</b> le travail (ne rien oublier, budget, responsables, suivi). Elle est <b>statique</b> (sans dates) ; le planning (Gantt, PERT) ajoute durées et ordre."],
 ["Bonus", "Rôle de <b>Persécuteur</b>. Réagir en <b>Adulte</b> : revenir aux faits, chercher la cause dans le processus (5 Pourquoi), pas un coupable ; ne pas jouer le Sauveur ni la Victime."]], [8, 92], cls="t ct"))

S_VP = [("1 Rapports la nuit, serveur séparé", 5, 5, 4, 3), ("2 Redémarrer chaque lundi", 1, 2, 5, 5), ("3 Ajouter de la mémoire", 3, 4, 5, 2), ("4 File d'attente en arrière-plan", 4, 5, 2, 3),
        ("5 Message « réessayez »", 1, 1, 5, 5), ("6 Interdire les commandes 8 h-9 h", 2, 1, 5, 5), ("7 Microservices", 5, 4, 1, 1), ("8 Cache des rapports", 2, 4, 3, 4)]
S_MMC = [("1 Rapports la nuit, serveur séparé", 10, 8, 8, 6), ("2 Redémarrer chaque lundi", 2, 9, 3, 10), ("3 Ajouter de la mémoire", 5, 9, 6, 4), ("4 File d'attente", 8, 4, 7, 6),
         ("5 Message « réessayez »", 1, 10, 1, 10), ("6 Interdire les commandes", 3, 10, 1, 10), ("7 Microservices", 9, 1, 7, 1), ("8 Cache des rapports", 3, 6, 6, 7)]
S_W = (0.40, 0.30, 0.20, 0.10)


def _num(x):
    return f"{x:.2f}".replace(".", ",")


add("S3", S_, "Corrigé partie II : 5 Pourquoi · tri · vote pondéré", f"""
{T(["Pourquoi ?", "Réponse (fait)"], [["Problème", "L'appli plante chaque lundi 8 h-9 h, les clients ne peuvent plus commander"], ["1", "La mémoire du serveur est pleine"],
 ["2", "Les rapports de la semaine sont générés en même temps que les commandes"], ["3", "La tâche des rapports tourne sur le serveur de production à 8 h"],
 ["4", "Elle a été programmée à 8 h au début, quand il y avait peu de clients"], ["<b>Cause racine</b>", "<b>Pas de séparation entre les traitements lourds (rapports) et la production</b>, choix jamais revu avec la croissance"]], [18, 82])}
{T(["Famille", "Solutions"], [["<b>A. Règlent</b>", "1 rapports la nuit sur un serveur séparé (supprime la cause) · 4 file d'attente (règle, un peu plus complexe)"],
 ["<b>B. Temporaires</b>", "2 redémarrer (symptôme) · 3 plus de mémoire (repousse le problème) · 5 message · 8 cache (réduit un peu)"], ["<b>C. Nouveaux problèmes</b>", "6 interdire les commandes (perte de clients) · 7 microservices (énorme, impossible en 2 semaines)"]], [22, 78])}
{T(["Solution", "R ×5", "UX ×4", "S ×3", "C ×2", "VP /70"], [[n, str(r), str(u), str(s), str(c), f"<b>{5 * r + 4 * u + 3 * s + 2 * c}</b>"] for n, r, u, s, c in S_VP], [40, 12, 12, 12, 12, 12], cls="t vt")}
<div class="calc">Sol. 1 : 5×5 + 5×4 + 4×3 + 3×2 = 25 + 20 + 12 + 6 = 63 · Sol. 3 : 15 + 16 + 15 + 4 = 50 · Sol. 2 : 5 + 8 + 15 + 10 = 38</div>
<p class="sm"><b>Commentaire</b> : « ajouter de la mémoire » (3e, 50) est bien classé grâce à la simplicité, mais il ne fait que <b>repousser</b> le problème → limite du VP → matrice.</p>
""")

add("S4", S_, "Corrigé partie II : matrice · décision · logigramme", f"""
{T(["Critère (mot du texte)", "Poids"], [["C1 <b>Disponibilité</b> pour les clients (« priorité absolue »)", "<b>40 %</b>"], ["C2 <b>Simplicité / maintenance</b> (« simple à maintenir », 2 personnes, 2 semaines)", "<b>30 %</b>"],
 ["C3 <b>Expérience client</b> (pouvoir commander normalement)", "<b>20 %</b>"], ["C4 <b>Coût</b> (« budget serré »)", "<b>10 %</b>"]], [86, 14])}
{T(["Solution", "C1 40 %", "C2 30 %", "C3 20 %", "C4 10 %", "Score /10"], [[n] + [str(x) for x in v] + [f"<b>{_num(sum(p * q for p, q in zip(v, S_W)))}</b>"] for n, *v in S_MMC], [36, 12, 12, 12, 12, 16], cls="t vt")}
<div class="calc">Sol. 1 : 10×0,4 + 8×0,3 + 8×0,2 + 6×0,1 = 4 + 2,4 + 1,6 + 0,6 = 8,60   → DÉCISION : solution 1 (1re au VP et à la MMC)</div>
{_svg(520, 124, "".join([
    _oval(44, 26, 76, 20, "DÉBUT", 8), _ar("M82,26 L100,26"),
    _rect(160, 26, 116, 30, ["Nuit 2 h : lancer", "les rapports"], fs=7.8), _ar("M218,26 L236,26"),
    _rect(296, 26, 116, 30, ["Calcul sur le", "serveur séparé"], fs=7.8), _ar("M354,26 L372,26"),
    _diam(430, 26, 112, 44, ["Rapports", "terminés ?"], 7.6),
    _ar("M486,26 L506,26 L506,82 L486,82", "OUI", 501, 62, "end"),
    _rect(420, 82, 130, 28, ["Envoyer les rapports", "à la direction"], fs=7.8), _ar("M420,96 L420,104"), _oval(420, 112, 56, 14, "FIN", 7.4),
    _ar("M430,48 L430,58 L240,58 L240,70", "NON", 340, 54),
    _rect(240, 88, 170, 30, ["Alerter l'admin, relancer", "(jamais sur la production)"], "#e6e6e6", fs=7.6),
    _ar("M155,88 L120,88 L120,41", dash=True),
]))}
{AR(f"<p>القرار: تشغيل التقارير ليلًا على خادم منفصل، لأنه يعالج السبب الجذري (فصل المعالجات الثقيلة عن الإنتاج)، بسيط الصيانة، وحصل على أعلى نقطة في الطريقتين ({L('63/70')} و {L('8,6/10')}).</p>")}
{KEY("Toujours finir par une phrase de décision : « Je retiens la solution X car elle est 1re au VP ET à la MMC, et elle traite la cause racine. »")}
""")

# =================================================================== X réussir
X_ = "X · Réussir l'examen"

add("X1", X_, "Comment répondre à chaque type de question", f"""
{H("Question de cours : 4 à 6 lignes, 4 morceaux")}
{T(["Ligne", "Contenu", "Exemple « WBS »"], [["1", "<b>Définition</b> avec les mots du cours", "« La WBS est la décomposition arborescente de tout le travail du projet… »"],
 ["2-3", "<b>À quoi ça sert</b> en projet IT", "« … elle permet de ne rien oublier, d'estimer le budget, d'affecter un responsable… »"],
 ["4", "<b>Exemple</b> concret", "« Ex. : 3.0 Développement → 3.1 ajouter le champ version »"], ["5", "<b>Limite</b> ou lien avec un autre outil", "« Elle est statique : les dates viennent du planning. »"]], [10, 36, 54])}
{H("Exercice : la check-list de chaque étape")}
{T(["Étape", "Ce qu'il faut écrire"], [["Tri des solutions", "3 familles + 1 ligne de justification par solution (cause traitée ? effet secondaire ?)"],
 ["Vote pondéré", "tableau complet + <b>une ligne de calcul</b> détaillée + classement + <b>commentaire sur la limite du VP</b>"],
 ["Matrice", "4 critères avec le <b>mot du texte</b> qui les justifie + % (total 100) + tableau + calcul + <b>phrase de décision</b>"],
 ["Logigramme", "ovale, rectangle, losange OUI / NON, étapes du texte dans l'ordre, 2 chemins, boucle de reprise"],
 ["5 Pourquoi (si demandé)", "problème précis → 5 « pourquoi » avec des faits → cause racine → validation"]], [22, 78])}
{H("Gestion du temps (2 h = 120 min)")}
{T(["Partie", "Temps"], [["Lire tout le sujet", "5 min"], ["10 questions + bonus (3 min chacune)", "35 min"], ["Tri + vote pondéré", "30 min"], ["Matrice", "25 min"], ["Logigramme / WBS", "15 min"], ["Relire (calculs, totaux 100 %)", "10 min"]], [70, 30])}
{AR(f"<p>لكل سؤال نظري: تعريف ← فائدة ← مثال ← حدّ أو علاقة بأداة أخرى. في التمرين: اكتب دائمًا سطر حساب كامل، وعلّل كل رقم بكلمة من النص، واختم بجملة القرار.</p>")}
""")

add("X2", X_, "Phrases toutes faites à recopier", T(["Phrase en français", "معناها بالعربية"], [
 ["Un projet est une entreprise temporaire visant un résultat unique, avec un objectif, un délai et un budget.", a("المشروع عمل مؤقت يهدف إلى نتيجة فريدة، بهدف ومدة وميزانية.")],
 ["Cette solution traite le symptôme et non la cause racine ; le problème risque de revenir.", a("هذا الحل يعالج العَرَض لا السبب الجذري، فقد تعود المشكلة.")],
 ["Cette solution règle le problème mais introduit de nouveaux problèmes (blocages, complexité).", a("هذا الحل يحل المشكلة لكنه يخلق مشاكل جديدة.")],
 ["Le vote pondéré est un pré-classement ; il ne tient pas compte du contexte de l'entreprise.", a("التصويت المرجّح ترتيب أولي لا يراعي سياق المؤسسة.")],
 ["Le critère C1 reçoit le poids le plus fort car le texte indique qu'il est la priorité absolue.", a("المعيار الأول أخذ أكبر وزن لأن النص يقول إنه الأولوية المطلقة.")],
 ["Le total des pondérations est égal à 100 %.", a("مجموع الأوزان يساوي مئة بالمئة.")],
 ["Je retiens la solution X car elle est classée première dans le vote pondéré et dans la matrice.", a("أختار الحل X لأنه الأول في التصويت والمصفوفة.")],
 ["La gravité est égale à la somme des impacts coût, délai et qualité.", a("الخطورة تساوي مجموع آثار التكلفة والوقت والجودة.")],
 ["La criticité est égale à la gravité multipliée par la probabilité.", a("الحرجية تساوي الخطورة مضروبة في الاحتمال.")],
 ["La WBS est une décomposition statique : elle ne tient pas compte du temps.", a("هيكل تقسيم العمل ثابت: لا يأخذ الوقت بعين الاعتبار.")],
 ["Le facilitateur n'a pas d'autorité ; il maintient la communication et la motivation.", a("المُيسِّر لا سلطة له، يحافظ على التواصل والتحفيز.")],
 ["La capitalisation permet de transformer les risques en risques connus pour les projets suivants.", a("الرسملة تجعل المخاطر معروفة في المشاريع القادمة.")],
 ["Le logigramme présente le scénario nominal (succès) et le scénario alternatif (échec).", a("المخطط يبيّن مسار النجاح ومسار الفشل.")]], [58, 42], cls="t vo"))

add("X3", X_, "Formules, chiffres et checklist de la veille", f"""
<div class="calc">GRAVITÉ       = Ic + Id + Iq                (impacts 1 à 5)<br>CRITICITÉ     = Gravité × Probabilité       (P de 1 à 5)<br>VOTE PONDÉRÉ  = Σ (note 1-5 × coefficient)  max = 5 × somme des coefficients (ex. 70)<br>MATRICE       = Σ (note 1-10 × poids %)      résultat sur 10, poids total = 100 %</div>
{T(["Chiffre / liste", "À savoir"], [["3", "critères de réussite (délai, coût, qualité) · 3 piliers (technique, fonctionnel, financier) · 3 familles de solutions · 3 états du moi · 3 rôles de Karpman"],
 ["4", "familles de la RBS · 4 critères de la MMC · 4 stratégies de traitement · 4 zones N1-N4 · 4 parties du SWOT"], ["5", "structures d'organisation · « 5 » Pourquoi · étapes de gestion des risques"],
 ["7", "questions du QQOQCP"], ["10", "outils de la chaîne (page A1) · 10 solutions de FlowTask"]], [16, 84])}
{H("Checklist de la veille (coche)")}
{UL(["☐ Je sais dessiner la chaîne des outils (A1) sans regarder.", "☐ Je sais dire facilitateur / coordonnateur / par projets.", "☐ Je sais faire 5 Pourquoi sur un exemple.",
 "☐ Je sais calculer gravité et criticité.", "☐ Je sais faire un VP et une MMC (total 100 %).", "☐ Je connais les 4 familles RBS et les 4 parties du SWOT.",
 "☐ Je sais dessiner le logigramme du verrou optimiste.", "☐ J'ai fait l'examen blanc S en 2 h.", "☐ Stylos, règle, calculatrice (si autorisée), pièce d'identité."])}
{AR(f"<p>قبل الامتحان: نم جيدًا. في الصباح: راجع الصفحة {L('M1')} والمعادلات فقط. في الامتحان: اقرأ كل الموضوع أولًا، ابدأ بالأسئلة التي تعرفها، واكتب دائمًا خطوات الحساب.</p>")}
""")

# =================================================================== M résumés
M_ = "M · Résumés"

add("M1", M_, "Toute la gestion de projet IT sur une page", T(["Thème", "L'essentiel"], [
 ["<b>Projet</b>", "temporaire + unique + objectif + délai + budget · réussite = délai + coût + qualité · piliers : technique, fonctionnel, financier"],
 ["<b>Structures</b>", "fonctionnelle (très faible) · facilitateur (0, communication / motivation) · coordonnateur (négocie, direction générale) · matricielle (partagé) · par projets (fort)"],
 ["<b>QQOQCP</b>", "qui, quoi, où, quand, comment, combien, pourquoi : décrire le problème"],
 ["<b>5 Pourquoi</b>", "cause racine, pas le symptôme ; faits ; valider ; quick-fix = le problème revient"],
 ["<b>Brainstorming</b>", "beaucoup d'idées, sans jugement, facilitateur neutre"],
 ["<b>Tri</b>", "A règle vraiment · B temporaire / palliatif · C crée de nouveaux problèmes"],
 ["<b>Vote pondéré</b>", "notes 1-5 × coefficients donnés → pré-classement ; limite : ignore le contexte"],
 ["<b>Matrice</b>", "4 critères du texte, poids % (100), notes 1-10 → décision"],
 ["<b>SWOT</b>", "S, W internes · O, T externes · avant-projet, vérifier la solution, trouver des risques"],
 ["<b>WBS</b>", "arbre de tout le travail, statique · plan d'action = qui, quand, quoi, succès"],
 ["<b>Logigramme</b>", "ovale début / fin, rectangle action, losange OUI / NON, 2 chemins"],
 ["<b>Risques</b>", "identifier (RBS : technique, organisation, humain, environnement) → évaluer (G = Ic+Id+Iq ; C = G × P) → traiter (éliminer, prévenir, corriger, transférer, accepter) → piloter → capitaliser"],
 ["<b>Bonus</b>", "Parent / Adulte / Enfant · Karpman : persécuteur, sauveur, victime → parler en Adulte"],
 ["<b>Cas FlowTask</b>", "race condition · solution : verrou optimiste (n° de version) · VP 60/70 · MMC 8,4/10"]], [20, 80], cls="t ct"))

add("M2", M_, "La carte mentale à redessiner de mémoire", f"""
{_mindmap()}
{AR(f"<p>ارسم هذه الخريطة من الذاكرة على ورقة بيضاء. إذا نسيت فرعًا، ارجع إلى صفحته. عندما تستطيع رسمها كاملة، فأنت جاهز للامتحان.</p>")}
{KEY("Pour les examens réels corrigés en détail (toutes les tables de calcul), ouvre aussi le PDF « 3 - Gestion de Projet IT » (parties X et Y).")}
""")

# ------------------------------------------------------------------ index
DOC.index = [
    ("5 Pourquoi", "C1 S3"), ("Analyse transactionnelle", "D3"), ("Brainstorming", "C2"), ("Capitalisation", "D3 D1"), ("Cause racine", "C1"),
    ("Chaîne des outils", "A1"), ("Coordonnateur", "B2"), ("Criticité", "D2 J3"), ("Examen blanc", "S1-S4"), ("Facilitateur", "B2 B3"),
    ("FlowTask / TeamTrack", "E1-E3"), ("Gravité", "D2"), ("Karpman", "D3"), ("Logigramme", "C7"), ("Matrice multicritère", "C4 E2"),
    ("PMBOK", "B3"), ("Plan d'action", "C6"), ("Projet (définition)", "B1"), ("QQOQCP", "C1"), ("Questions réelles", "Q1 Q2"),
    ("Quick-fix", "C1"), ("RBS", "D1"), ("Risques", "D1-D3"), ("Structures", "B2"), ("SWOT", "C5"),
    ("Tri des solutions", "C2 E1"), ("Verrou optimiste", "E1 C7"), ("Vocabulaire", "V1-V3"), ("Vote pondéré", "C3 E2"), ("WBS", "C6"),
]
