# -*- coding: utf-8 -*-
"""Aide-mémoire Gestion de Projet IT (Pr Mbida Mohamed, ESTEM). Build: py make_pdf.py gdp

Sources : supports du prof dans GestionProjetIT/ (outils initiaux BS/VP/MMC, TD1 bench/vote/matrice,
cours GDP 2024, SWOT, cours 4 « 5 Pourquoi », gestion des risques RBS, TD2 risques, exercice global,
exemple WBS) + examen S1 2026-27 (photos) + examen 2025-26 « TeamTrack » (partie Y).
"""
from pdfgen import BOX, CALC, CHAIN, COVER, Doc, FLOW, GLOSS, H, KEY, METHODE, OL, PIEGES, PR, REF, RESUME, SUJET, T, UL

DOC = Doc(
    title="Gestion de Projet IT · aide-mémoire",
    footer="Gestion de Projet IT · aide-mémoire",
    pdf="GDP_IT_Gestion_Projet_Aide_Examen.pdf",
    toc_panels=2,
    flow=True,
    cover=COVER(
        kicker="Révision · examen sans documents", year="2026 – 2027",
        title="GESTION<br>DE PROJET IT", badge="GDP IT", title_size="40", title_lh=".95", title_ls="-.03", badge_ls="-.02",
        subtitle="Examen S1 2026-27 corrigé (FlowTask) · moule du prof · cours condensé · atelier corrigé · sujet probable v2",
        boxes=("<b>5e année SDDI</b><br>Pr. Mohamed MBIDA · ESTEM", "<b>2 h · documents NON autorisés</b><br>11 questions + exercice applicatif en 4 étapes"),
        howto_title="MODE D'EMPLOI (RÉVISION)",
        howto="Chaque partie commence par <b>x0</b> = résumé en 1 page (schéma + points clés). Les pages <b>xS</b> = sujet d'examen <b>sans réponse</b> : fais-le seul au brouillon, puis lis le corrigé. (0) Débutant ? <b>E1-E9</b>, calculs <b>CA1-CA5</b> (exemple réel VP/MMC en CA3-CA5), lexique <b>L</b> → (1) moule du prof <b>A</b> → (2) examen <b>X</b> : chaque sujet <b>XS</b> est suivi de son corrigé → (3) fiches <b>B</b> + mémo <b>M</b> → (4) atelier <b>CS1</b> puis <b>C</b> → (5) sujet probable <b>V</b> (sujet → corrigé).",
        legend="<b>A</b> Stratégie du prof · <b>E</b> Comprendre pas à pas (+ <b>CA</b> méthode de calcul) · <b>X</b> Examen S1 2026-27 corrigé · <b>Y</b> Examen 2025-26 corrigé · <b>L</b> Lexique (définitions) · <b>B</b> Cours condensé · <b>C</b> Atelier corrigé du prof · <b>V</b> Sujet probable v2 + corrigé · <b>M</b> Mémo par cœur · <b>x0</b> résumé de la partie · <b>xS</b> sujet sans réponse (à faire avant le corrigé)",
    ),
    extra_css="""
svg.dg{display:block;width:100%;height:auto;margin:.4mm 0 1.4mm}
svg.dg text{font-family:"Segoe UI",Arial,sans-serif}
.ans p{margin:.3mm 0}
.idx{column-count:2;column-gap:4mm}
.mq{display:grid;grid-template-columns:1fr 1fr;gap:1.4mm;margin:0 0 1.6mm}
.mq div{border:1.1pt solid #000;padding:1mm 1.4mm;font-size:7.4pt;line-height:1.25}
.mq div b.l{display:block;font-size:8.2pt}
.mq div.m{background:#000;color:#fff}.mq div.s{background:#d6d6d6}.mq div.w{border-style:dashed}
.calc{font-family:Consolas,"Courier New",monospace;font-size:7.2pt;background:#efefef;padding:1mm 1.6mm;margin:0 0 1.6mm;line-height:1.3}
table.vt td{text-align:center}table.vt td:first-child{text-align:left}
/* lisibilité : aucun texte courant sous 7 pt */
table.gl td{font-size:7.4pt;line-height:1.24;padding:.5mm 1.2mm}
table.t th{font-size:7.1pt}.rt{font-size:7.1pt}.sujet .sf{font-size:7.1pt}.ref{font-size:7.1pt}
.clc th,.clc td{font-size:7.3pt}.flow .st{font-size:7.2pt}.flow .dec{font-size:7pt}.prac th{font-size:7.1pt}
.ans ul{margin:.2mm 0 .6mm;padding-left:4mm}.ans li{margin:.15mm 0}
.ra{margin:.3mm 0 .4mm}.ra b.k{display:inline-block;background:#000;color:#fff;font-size:7pt;padding:0 1.2mm;margin-right:1.2mm;border-radius:.6mm}
""",
)
add = DOC.add


# ------------------------------------------------------------------ helpers schémas (SVG noir & blanc)
ARROW = '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#000"/></marker></defs>'


def _txt(cx, cy, lines, fs=9, bold_first=False, fg="#000"):
    out, n = [], len(lines)
    for i, t in enumerate(lines):
        y = cy + (i - (n - 1) / 2) * (fs + 2) + fs / 3
        fw = "800" if (bold_first and i == 0) else "400"
        out.append(f'<text x="{cx}" y="{y:.1f}" text-anchor="middle" font-size="{fs}" font-weight="{fw}" fill="{fg}">{t}</text>')
    return "".join(out)


def _rect(cx, cy, w, h, lines, fill="#fff", fg="#000", bold_first=False):
    return (f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" fill="{fill}" stroke="#000" stroke-width="1.3"/>'
            + _txt(cx, cy, lines, 9.8, bold_first, fg))


def _oval(cx, cy, w, h, t):
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{w / 2}" ry="{h / 2}" fill="#000"/>'
            + _txt(cx, cy, [t], 10.4, True, "#fff"))


def _diam(cx, cy, w, h, lines):
    pts = f"{cx},{cy - h / 2} {cx + w / 2},{cy} {cx},{cy + h / 2} {cx - w / 2},{cy}"
    return f'<polygon points="{pts}" fill="#e6e6e6" stroke="#000" stroke-width="1.4"/>' + _txt(cx, cy, lines, 9.8, True)


def _ar(d, label="", lx=0, ly=0, anchor="middle"):
    s = f'<path d="{d}" fill="none" stroke="#000" stroke-width="1.4" marker-end="url(#ah)"/>'
    if label:
        s += f'<text x="{lx}" y="{ly}" font-size="10" font-weight="900" text-anchor="{anchor}">{label}</text>'
    return s


def _logigramme():
    L, R = 165, 405
    s = ARROW
    s += _oval(L, 16, 110, 24, "DÉBUT")
    s += _ar(f"M{L},28 L{L},40")
    s += _rect(L, 56, 260, 30, ["1. Chargement : lire la tâche", "+ son numéro de version actuel (ex. v5)"], bold_first=True)
    s += _ar(f"M{L},71 L{L},84")
    s += _rect(L, 100, 260, 30, ["2. Édition locale", "titre, description… dans le navigateur"], bold_first=True)
    s += _ar(f"M{L},115 L{L},128")
    s += _rect(L, 144, 260, 30, ["3. Soumission : envoyer les données", "+ la version récupérée au chargement (v5)"], bold_first=True)
    s += _ar(f"M{L},159 L{L},172")
    s += _rect(L, 188, 260, 30, ["4. Le serveur lit la version", "actuelle de la tâche en base"], bold_first=True)
    s += _ar(f"M{L},203 L{L},216")
    s += _diam(L, 252, 230, 70, ["Version reçue =", "version en base ?"])
    # chemin succès
    s += _ar(f"M{L},287 L{L},308", "OUI", L + 18, 301, "start")
    s += _rect(L, 326, 260, 34, ["Appliquer la mise à jour", "version incrémentée v5 → v6"], fill="#fff", bold_first=True)
    s += _ar(f"M{L},343 L{L},358")
    s += _rect(L, 374, 260, 30, ["Envoyer la confirmation", "à l'utilisateur (succès)"], bold_first=True)
    s += _ar(f"M{L},389 L{L},420")
    s += _oval(L, 432, 110, 24, "FIN")
    # chemin conflit
    s += _ar(f"M{L + 115},252 L{R},252 L{R},300", "NON", L + 140, 246, "start")
    s += _rect(R, 318, 200, 34, ["Rejeter la mise à jour", "(conflit : modifiée entre-temps)"], fill="#000", fg="#fff", bold_first=True)
    s += _ar(f"M{R},335 L{R},350")
    s += _rect(R, 368, 200, 34, ["Message d'erreur clair +", "nouvelles données (post-modif)"], bold_first=True)
    s += _ar(f"M{R},385 L{R},398")
    s += _diam(R, 424, 170, 50, ["Reprendre", "l'édition ?"])
    s += _ar(f"M{R + 85},424 L512,424 L512,100 L{L + 132},100", "OUI", 506, 412, "end")
    s += _ar(f"M{R - 85},424 L{L + 57},432", "NON", R - 92, 418, "end")
    s += f'<text x="{R}" y="200" text-anchor="middle" font-size="9.8" font-style="italic">chemin CONFLIT</text>'
    s += f'<text x="{L - 128}" y="300" font-size="9.8" font-style="italic">chemin SUCCÈS</text>'
    return f'<svg class="dg" viewBox="0 0 520 448">{s}</svg>'


def _maitrise():
    """Schéma du cours : analyse → gestion → maîtrise → capitalisation (boucle vers le référentiel)."""
    s = ARROW
    boxes = [(50, "Identifier", "brainstorming", "+ check-list"), (153, "Évaluer", "P × gravité", "= criticité"),
             (256, "Gérer", "éliminer, réduire", "ou accepter"), (359, "Piloter", "transfert, parade", "plans secours"),
             (466, "CAPITALISER", "leçons apprises", "parades efficaces")]
    for i, (x, a, b, c) in enumerate(boxes):
        fill, fg = ("#000", "#fff") if i == 4 else ("#fff", "#000")
        s += _rect(x, 40, 96 if i < 4 else 104, 48, [a, b, c], fill=fill, fg=fg, bold_first=True)
        if i < 4:
            s += _ar(f"M{x + 48},40 L{x + 55},40")
    s += _ar("M466,64 L466,82 L50,82 L50,65", "retour au référentiel : les risques « connus » du prochain projet", 258, 98)
    return f'<svg class="dg" viewBox="0 0 520 104">{s}</svg>'


def _karpman():
    s = ARROW
    s += '<polygon points="130,20 70,92 190,92" fill="#efefef" stroke="#000" stroke-width="1.6"/>'
    s += _txt(130, 11, ["PERSÉCUTEUR"], 10, True) + _txt(70, 105, ["SAUVEUR"], 10, True) + _txt(190, 105, ["VICTIME"], 10, True)
    s += _txt(130, 70, ["dramatique"], 9.8)
    s += '<polygon points="390,20 330,92 450,92" fill="#fff" stroke="#000" stroke-width="1.6" stroke-dasharray="5 3"/>'
    s += _txt(390, 11, ["ASSERTIF"], 10, True) + _txt(330, 105, ["SOUTIEN"], 10, True) + _txt(450, 105, ["RESPONSABLE"], 10, True)
    s += _txt(390, 70, ["efficacité"], 9.8)
    s += _ar("M215,60 L305,60", "sortir (Adulte)", 260, 52)
    return f'<svg class="dg" viewBox="0 0 520 114">{s}</svg>'


SVG_LOGI = _logigramme()
SVG_MAITRISE = _maitrise()
SVG_KARPMAN = _karpman()


# ------------------------------------------------------------------ schémas des pages résumé (repris de gdp_facile, sans l'arabe)
def _rx(cx, cy, w, h, lines, fill="#fff", fg="#000", bold_first=True, fs=8.6, rx=0):
    return (f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="#000" stroke-width="1.3"/>'
            + _txt(cx, cy, lines, fs, bold_first, fg))


def _t(x, y, t, fs=8.4, w="400", anchor="start"):
    return f'<text x="{x}" y="{y}" font-size="{fs}" font-weight="{w}" text-anchor="{anchor}">{t}</text>'


def _svg(w, h, body):
    return f'<svg class="dg" viewBox="0 0 {w} {h}">{ARROW}{body}</svg>'


def _chain():
    """La chaîne de décision du cours : du problème à la réalisation."""
    steps = [["1. QQOQCP", "décrire le", "problème"], ["2. 5 Pourquoi", "trouver la", "vraie cause"], ["3. Brainstorm", "trouver des", "solutions"],
             ["4. Vote pondéré", "pré-classer", "(notes 1-5)"], ["5. Matrice", "décider", "(notes 1-10, %)"]]
    b = ""
    for i, s in enumerate(steps):
        cx = 52 + i * 104
        b += _rx(cx, 30, 96, 46, s, "#000" if i in (1, 4) else "#fff", "#fff" if i in (1, 4) else "#000", fs=9.8, rx=4)
        if i < 4:
            b += _ar(f"M{cx + 47},30 L{cx + 57},30")
    steps2 = [["6. SWOT", "vérifier la", "solution"], ["7. WBS + plan", "découper,", "planifier"], ["8. Risques", "RBS,", "criticité"],
              ["9. Logigramme", "dessiner", "le flux"], ["10. Capitaliser", "garder les", "leçons"]]
    b += _ar("M468,53 L468,65 L52,65 L52,75")
    for i, s in enumerate(steps2):
        cx = 52 + i * 104
        b += _rx(cx, 99, 96, 46, s, "#e6e6e6", fs=9.8, rx=4)
        if i < 4:
            b += _ar(f"M{cx + 47},98 L{cx + 57},98")
    b += _t(260, 138, "COMPRENDRE (1-2) → CHERCHER (3) → CHOISIR (4-6)", 9.8, "700", "middle")
    b += _t(260, 151, "→ RÉALISER en maîtrisant les risques (7-9) → APPRENDRE (10)", 9.8, "700", "middle")
    return _svg(520, 156, b)


def _crit():
    """Matrice probabilité × impact avec 4 zones N1-N4 (illustration)."""
    b = _t(4, 12, "Probabilité ↑", 10, "800")
    shades = {1: "#ffffff", 2: "#d9d9d9", 3: "#9a9a9a", 4: "#000000"}
    for p in range(5, 0, -1):
        for g in range(1, 6):
            s = p * g
            z = 1 if s <= 4 else 2 if s <= 9 else 3 if s <= 15 else 4
            x, y = 46 + (g - 1) * 42, 18 + (5 - p) * 24
            b += f'<rect x="{x}" y="{y}" width="42" height="24" fill="{shades[z]}" stroke="#000" stroke-width=".8"/>'
            b += _txt(x + 21, y + 12, [f"N{z}"], 10, True, "#fff" if z >= 3 else "#000")
        b += _t(36, 18 + (5 - p) * 24 + 16, str(p), 10, "700", "middle")
    for g in range(1, 6):
        b += _t(46 + (g - 1) * 42 + 21, 152, str(g), 10, "700", "middle")
    b += _t(151, 166, "Impact →", 10, "800", "middle")
    for i, (z, t) in enumerate([(1, "N1 acceptable → on surveille"), (2, "N2 risque projet → on agit"), (3, "N3 risque entreprise → on alerte"), (4, "N4 inacceptable → on change le plan")]):
        y = 26 + i * 26
        b += f'<rect x="272" y="{y}" width="16" height="14" fill="{shades[z]}" stroke="#000"/>' + _t(294, y + 11, t, 10)
    b += _t(272, 140, "(illustration : les seuils exacts", 9.8) + _t(272, 153, "dépendent de l'échelle du projet)", 9.8)
    return _svg(520, 172, b)


def _vp_mmc():
    b = _rx(130, 40, 230, 66, ["VOTE PONDÉRÉ (VP)", "notes 1 à 5 × coefficients donnés", "(×5, ×4, ×3, ×2)", "= PRÉ-CLASSEMENT rapide"], "#fff", fs=9.8, rx=4)
    b += _ar("M247,40 L275,40", "puis", 261, 34)
    b += _rx(390, 40, 230, 66, ["MATRICE MULTICRITÈRE (MMC)", "notes 1 à 10 × poids en %", "(tirés du texte, total 100 %)", "= DÉCISION finale"], "#000", "#fff", fs=9.8, rx=4)
    return _svg(520, 80, b)


def _rbs():
    b = _rx(260, 16, 150, 22, ["RBS · les risques"], "#000", "#fff", fs=10, rx=3)
    fam = [["TECHNIQUES", "bug, panne,", "piratage"], ["ORGANISATION", "budget, délai,", "coordination"], ["HUMAINS", "absence, pas formé,", "erreur"],
           ["ENVIRONNEMENT", "électricité,", "fournisseur en panne"]]
    b += _ar("M260,27 L260,40") + '<line x1="66" y1="40" x2="454" y2="40" stroke="#000" stroke-width="1.3"/>'
    for i, f in enumerate(fam):
        cx = 66 + i * 129
        b += _ar(f"M{cx},40 L{cx},52")
        b += _rx(cx, 76, 120, 48, f, "#e6e6e6" if i % 2 else "#fff", fs=9.8, rx=3)
    return _svg(520, 104, b)


SVG_CHAIN = _chain()
SVG_CRIT = _crit()
SVG_VPMMC = _vp_mmc()
SVG_RBS = _rbs()


def BLANK(names, cols, w=None):
    """Grille vide « à compléter » comme sur la copie : cols = [(en-tête, case vide)]."""
    return T(["Solution"] + [h for h, _ in cols], [[n] + [c for _, c in cols] for n in names], w, cls="t vt")


def REFS(*pairs):
    """Ligne de renvois : REFS(("X1", "corrigé"), ("E3", "méthode"))."""
    return '<p class="sm" style="margin:.4mm 0 1.4mm">' + " ".join(REF(c, l) for c, l in pairs) + "</p>"


SOLS_FT = ["1. Verrouillage optimiste", "2. Dernier écrit gagne", "3. Verrouillage pessimiste", "4. Journalisation", "5. Désactiver bouton",
           "6. Notification email", "7. Merge auto", "8. File d'attente", "9. Rafraîchissement auto", "10. Horodatage"]


def Q(n, title, pts=""):
    p = f'<span class="pts">{pts}</span>' if pts else ""
    return f'<div class="q">{n}. {title}{p}</div>'


def A(html):
    return f'<div class="ans">{html}</div>'


def RA(answer, points=(), extra=""):
    """Corrigé uniforme : la réponse en gras sur une ligne, puis le « pourquoi » en puces courtes."""
    return A(f'<p class="ra"><b class="k">RÉPONSE</b><b>{answer}</b></p>' + extra + (UL(points) if points else ""))


# =================================================================== A stratégie du prof
add("A0", "A · Stratégie du prof", "Résumé A · l'examen du prof en une page", f"""
{H("Le schéma de l'examen (2 h, documents NON autorisés)")}
{FLOW([("Partie I", "10 questions de cours + 1 bonus · ≈ 35 min"), ("Étape 1", "trier 10 solutions en 3 catégories · 10 min"),
       ("Étape 2", "vote pondéré : notes 1-5 × coefficients · 20 min"), ("Étape 3", "MMC : 4 critères + poids % + notes /10 · 30 min"),
       ("Étape 4", "logigramme de la solution choisie · 15 min")], dark=(3,))}
{RESUME([
 "Une question de cours = <b>un outil du cours</b> (SWOT, QQOQCP, WBS, risques, VP / MMC, logigramme…). Réponds en 4-6 lignes : définition → utilité → exemple → limite.",
 "L'exercice suit toujours la <b>chaîne de décision</b> : cause → solutions → tri → VP → MMC → conception.",
 "Le <b>guide de comparaison</b> du sujet donne les notes : traduis chaque phrase en chiffre, n'invente pas.",
 "Le <b>paragraphe du contexte</b> donne les critères et l'ordre des poids de la MMC (total = 100 %).",
 "<b>VP ≠ MMC</b> : le VP pré-classe (coefficients donnés), la MMC décide (poids tirés du contexte).",
 "Le prof note la <b>cohérence</b> et la <b>justification</b>, pas seulement le résultat final.",
 "Dernière étape = <b>conception</b> (logigramme, WBS, RBS ou plan d'action) avec deux chemins : succès et échec."])}
{PIEGES(["Oublier de multiplier par le coefficient avant d'additionner.", "Donner 5 en « Simplicité » à une solution très complexe (5 = favorable = simple).",
 "Poids MMC dont le total n'est pas 100 %.", "Choisir une solution qui traite le symptôme et pas la cause racine."])}
{REFS(("A1", "détail du moule"), ("A2", "règles du prof"), ("XS1", "sujet réel"), ("CA1", "calculs"))}
{KEY("Méthode de travail : fais d'abord le sujet (pages xS) seul, au brouillon, en 2 h. Ensuite seulement, lis le corrigé.")}
""")

add("A1", "A · Stratégie du prof", "Comment le Pr Mbida construit son examen", f"""
{T(["Partie", "Contenu de l'examen S1 2026-27", "Ce qu'il teste"], [
 ["<b>I. Questions de compréhension</b>", "10 questions courtes + 1 <b>bonus</b> (soft skills : analyse transactionnelle)", "Chaque question = <b>un outil du cours</b> : SWOT, QQOQCP, facilitateur, WBS, risques, VP/MMC, logigramme, structure organisationnelle, gravité, capitalisation"],
 ["<b>II. Exercice applicatif</b>", "Cas « FlowTask » (race condition) en <b>4 étapes</b> : tri de 10 solutions → vote pondéré → matrice multicritère → logigramme", "La <b>chaîne de décision</b> de son cours 4 : cause → solutions → VP → MMC → conception"]], [22, 42, 36])}
{H("Son moule : l'atelier « Rendez-vous médicaux » recopié")}
{T(["Atelier du cours 4 (C1-C3)", "Examen 2026-27 (X)"], [
 ["Problème : créneaux affichés déjà réservés (cache 5 min)", "Problème : modifications écrasées (update sans vérifier l'état précédent)"],
 ["Étape 1 : 5 Pourquoi → cause racine", "<b>Supprimée</b> : la cause est donnée dans l'énoncé (→ probable au prochain examen)"],
 ["Étape 3 : 10 solutions pré-définies à évaluer", "Étape 1 : 10 solutions à <b>trier en 3 catégories</b>"],
 ["Étape 4 : VP F×5, UX×5, Cpx×3, Coût×2, Délai×4 (notes 1-5)", "Étape 2 : VP Résolution×5, UX×4, Simplicité×3, Performance×2 (notes 1-5)"],
 ["Étape 5 : MMC, poids % selon le contexte hôpital (notes 1-10)", "Étape 3 : MMC, <b>4 critères à extraire d'un paragraphe</b> + poids % (notes 1-10)"],
 ["Atelier complémentaire : WBS de la solution retenue", "Étape 4 : <b>logigramme</b> de la solution retenue (verrouillage optimiste)"]], [50, 50])}
{H("Barème probable et gestion du temps (2 h)")}
{T(["Bloc", "Poids estimé", "Temps conseillé"], [
 ["Q1-Q10 (≈ 0,75-1 pt chacune) + bonus", "≈ 8-10 pts", "35 min (3 min / question, 4-6 lignes)"],
 ["Étape 1 tri", "≈ 2 pts", "10 min"], ["Étape 2 vote pondéré (10 lignes de calcul)", "≈ 3 pts", "20 min"],
 ["Étape 3 MMC (critères + poids + 10 lignes)", "≈ 4 pts", "30 min"], ["Étape 4 logigramme", "≈ 3 pts", "15 min · relecture 10 min"]], [46, 22, 32])}
{KEY("Le barème n'est pas imprimé : la répartition ci-dessus est une estimation. Ce qui est sûr : il note la COHÉRENCE (notes ↔ guide de comparaison, poids ↔ priorités du paragraphe) et la JUSTIFICATION.")}
""")

add("A2", "A · Stratégie du prof", "Ses règles fixes · comment répondre · ce qui peut changer", f"""
{H("7 règles qu'il applique à chaque fois")}
{OL(["<b>Le guide donne les notes</b> : chaque phrase du « guide de comparaison » se traduit en note (« très mauvaise UX » = 1, « excellente » = 5). Ne pas inventer.",
 "<b>Le paragraphe donne les critères</b> : « priorité absolue » = poids le plus fort ; « budget restreint, 2 semaines, un seul développeur » = simplicité / maintenabilité.",
 "<b>Poids approximatifs mais ordonnés</b> (NB de l'énoncé) : l'ordre des priorités compte plus que les chiffres ; total = 100 %.",
 "<b>VP ≠ MMC</b> : VP = pré-classement (1-5 × coefficients donnés) ; MMC = décision (1-10 × % issus du contexte).",
 "<b>Une solution « simple » qui ne résout rien</b> peut bien sortir au VP : il attend que tu le remarques et que la MMC corrige.",
 "<b>Cause racine, pas symptôme</b> (5 Pourquoi, Toyota) : traiter la cause (vérifier la version) et pas le symptôme (bouton, email, rafraîchissement).",
 "<b>Toujours finir par la conception</b> : WBS, plan d'action ou logigramme de la solution retenue, avec les deux chemins (succès / échec)."])}
{H("Gabarit de réponse aux questions de cours (4-6 lignes)")}
{T(["Ligne", "Contenu"], [["1", "<b>Définition</b> avec ses mots du cours (ex. « Gravité = Ic + Id + Iq »)"], ["2-3", "<b>Utilité</b> en gestion de projet IT (décider, prioriser, communiquer, anticiper)"],
 ["4", "<b>Exemple</b> tiré d'un projet IT (FlowTask, RDV médicaux, e-commerce)"], ["5", "<b>Limite</b> ou lien avec un autre outil (VP → MMC, RBS → criticité)"]], [10, 90])}
{H("Ce qui peut changer au prochain examen")}
{T(["Élément", "Variantes probables"], [
 ["Problème du cas", "Double paiement (idempotence) · surbooking · lenteur API (paniers abandonnés) · plantages récurrents · panne réseau / Wi-Fi · VPN saturé"],
 ["Étape supprimée cette année", "<b>5 Pourquoi</b> (cause racine à trouver) : très probable"],
 ["Dernière étape", "WBS de la solution · <b>RBS</b> des risques de la solution · plan d'action (délai, ressources, risques, mesures de succès) · logigramme"],
 ["Questions de cours", "Projet (temporaire, unique) · 3 piliers · structures (facilitateur vs coordonnateur) · brainstorming · SWOT interne/externe et limites · criticité chiffrée · PMBOK · 5 Pourquoi"],
 ["Bonus", "Analyse transactionnelle (états du moi P-A-E, Karpman) · gestion des conflits · conduite de réunion"]], [24, 76])}
""")

# =================================================================== E comprendre pas à pas (débutant)
E = "E · Comprendre pas à pas"


def CLAIR(t):
    """Encadré « En clair » : l'idée en une phrase simple."""
    return BOX("En clair", t, "k")


add("E0", E, "Résumé E · tout le cours en un schéma", f"""
{SVG_CHAIN}
{RESUME([
 "<b>Projet</b> = travail unique et temporaire. Réussi si <b>délai + coût + qualité</b> sont tenus (E1).",
 "<b>Structure</b> = qui commande qui. Pouvoir du chef de projet : aucun (facilitateur) → fort (par projets) (E2).",
 "<b>Vote pondéré</b> = notes 1-5 × coefficients, on additionne : premier classement rapide (E3).",
 "<b>Matrice multicritère</b> = notes 1-10 × poids %, total 100 % : décision finale (E4).",
 "<b>5 Pourquoi</b> = trouver la cause racine ; puis trier les solutions en 3 catégories (E5).",
 "<b>WBS</b> = arbre du travail sans dates ; <b>plan d'action</b> = qui, quand, avec quoi (E6).",
 "<b>Risque</b> : Gravité = Ic + Id + Iq ; Criticité = Gravité × Probabilité (E7).",
 "<b>SWOT</b> (interne / externe), <b>QQOQCP</b> (7 questions), <b>logigramme</b> (ovale, rectangle, losange) (E8)."])}
{PIEGES(["Confondre symptôme (ce qu'on voit) et cause racine (ce qui le provoque).", "Mettre des dates dans une WBS.", "Losange de décision sans les deux sorties OUI / NON."])}
{REFS(("E3", "VP"), ("E4", "MMC"), ("E7", "risques"), ("CA1", "calculs VP / MMC"), ("CA2", "calculs risques"))}
{KEY("Lis les pages E dans l'ordre : chaque page = une idée + un exemple. Ensuite fais les calculs CA1-CA2 à la main.")}
""")

add("E1", E, "Les mots de base expliqués simplement", f"""
{CLAIR("Un <b>projet</b>, c'est un travail <b>qu'on fait une seule fois</b>, avec un début, une fin, un budget et un objectif précis. Le <b>gérer</b>, c'est organiser ce travail pour livrer <b>à temps</b>, <b>sans dépasser le budget</b> et <b>avec la qualité</b> demandée.")}
{T(["Mot", "Explication simple", "Exemple concret (application de tâches)"], [
 ["<b>Projet</b> vs <b>opération</b>", "Projet = unique, temporaire. Opération = répétitive, permanente.", "Créer l'appli = projet · la maintenir chaque jour = opération"],
 ["<b>Objectif</b>", "Ce qu'on veut obtenir, mesurable.", "« Zéro modification perdue d'ici 2 semaines »"],
 ["<b>Livrable</b>", "Ce qu'on remet concrètement.", "Le code corrigé, la doc, le rapport de tests"],
 ["<b>Phase</b> / <b>cycle de vie</b>", "Les grandes étapes successives du projet.", "Analyse → conception → réalisation → tests → livraison"],
 ["<b>Jalon</b>", "Une date-clé où l'on vérifie qu'une étape est finie.", "« Fin des tests : vendredi semaine 2 »"],
 ["<b>Tâche</b>", "Petite action qu'une personne peut faire.", "« Ajouter le champ version dans la table »"],
 ["<b>Parties prenantes</b>", "Toutes les personnes concernées par le projet.", "Utilisateurs, développeur, client, sponsor"],
 ["<b>Sponsor</b>", "Celui qui paie / donne les moyens.", "La direction qui finance les 2 semaines"],
 ["<b>Ressources</b>", "Ce qu'on utilise : personnes, temps, argent, outils.", "1 développeur, 10 jours, un serveur de test"],
 ["<b>Contraintes</b>", "Les limites à respecter.", "Budget restreint, 2 semaines, 1 seul développeur"],
 ["<b>Risque</b>", "Un problème qui <b>pourrait</b> arriver.", "« Le développeur tombe malade »"],
 ["<b>Problème</b>", "Un souci <b>déjà présent</b>.", "« Les modifications sont écrasées »"]], [20, 38, 42])}
{H("Les 3 critères de réussite (le « triangle »)")}
<div class="flow"><div class="st"><b>Délai</b>livré à la date prévue</div><div class="ar">+</div><div class="st"><b>Coût</b>dans le budget</div><div class="ar">+</div><div class="st"><b>Qualité / performance</b>fait ce qui est attendu</div></div>
<p class="sm">Si on change l'un, les autres bougent : vouloir livrer plus vite coûte plus cher ou baisse la qualité. Le chef de projet cherche l'<b>équilibre</b>.</p>
{KEY("Efficace = on atteint l'objectif. Efficient = on l'atteint sans gaspiller. Le prof veut les deux.")}
""")

add("E2", E, "Qui décide ? Structures et rôles expliqués", f"""
{CLAIR("La <b>structure organisationnelle</b>, c'est « qui commande qui » dans l'entreprise. Elle dit si le chef de projet a du <b>pouvoir</b> pour obtenir des personnes et des moyens, ou s'il doit <b>convaincre</b>.")}
{T(["Structure", "Image simple", "Pouvoir du chef de projet", "Conséquence pour toi"], [
 ["<b>Fonctionnelle</b>", "Chaque service travaille dans son coin (info, compta, RH)", "Presque aucun", "Le projet avance lentement d'un service à l'autre"],
 ["<b>Facilitateur</b>", "Un animateur qui fait circuler l'info", "Aucun : il <b>motive</b> et fait <b>communiquer</b>", "Il faut convaincre, pas ordonner"],
 ["<b>Coordonnateur</b>", "Un délégué de la direction", "Moyen : peut <b>négocier</b> avec les chefs de service", "On obtient des ressources en négociant"],
 ["<b>Matricielle</b>", "Chaque personne a 2 chefs : son service + le projet", "Partagé", "Conflits de priorités à gérer"],
 ["<b>Par projets</b>", "Une équipe entière dédiée au projet", "<b>Fort</b>", "Décisions rapides, équipe à soi"]], [17, 30, 25, 28])}
{H("Les rôles autour d'un projet")}
{T(["Rôle", "Ce qu'il fait, en une phrase"], [["<b>Chef de projet</b>", "Organise, planifie, suit, communique, décide au quotidien."], ["<b>Client</b>", "Utilisera le résultat ; exprime le besoin."],
 ["<b>Sponsor</b>", "Finance et soutient le projet au niveau de la direction."], ["<b>Organisme en charge</b>", "L'entreprise dont les équipes réalisent le projet."],
 ["<b>Facilitateur</b> (en atelier)", "Anime la réunion : donne la parole, note les idées, garde le temps, reste neutre."], ["<b>Équipe projet</b>", "Réalise les tâches (développeurs, testeurs, ops)."]], [26, 74])}
{H("Les 3 piliers d'un projet, avec un exemple")}
{T(["Pilier", "Question", "Exemple FlowTask"], [["<b>Technique</b>", "Est-ce que ça marche bien ?", "Verrouillage optimiste, tests, qualité du code"], ["<b>Fonctionnel</b>", "Est-ce bien organisé et géré ?", "Planning de 2 semaines, réunions, suivi"], ["<b>Financier</b>", "Qui paie et combien ?", "Budget restreint alloué par la direction"]], [18, 36, 46])}
{KEY("Question d'examen « pourquoi connaître la structure ? » → pour savoir QUI valide, COMMENT obtenir des ressources et QUELS conflits anticiper.")}
""")

add("E3", E, "Le vote pondéré expliqué pas à pas", f"""
{CLAIR("Le <b>vote pondéré</b>, c'est donner des <b>notes</b> aux solutions sur plusieurs critères, mais certains critères <b>comptent plus</b> que d'autres (on les multiplie). On additionne : la plus grosse somme gagne. Il sert à <b>faire un premier classement rapide</b>.")}
{H("Comment faire (5 étapes)")}
{OL(["<b>Lister</b> les solutions (souvent issues du brainstorming).", "<b>Lire les coefficients</b> donnés (ex. Résolution ×5, UX ×4, Simplicité ×3, Performance ×2).",
 "<b>Noter</b> chaque solution sur chaque critère de <b>1 (très mauvais) à 5 (excellent)</b> en traduisant le guide du prof.", "<b>Multiplier</b> chaque note par son coefficient, puis <b>additionner</b>.", "<b>Classer</b> et commenter (une solution simple qui ne résout rien peut être bien classée !)."])}
{H("Traduire les phrases du guide en notes")}
{T(["Phrase du prof", "Note"], [["« excellent », « parfaitement », « résout le conflit de manière élégante »", "<b>5</b>"], ["« bonne », « correcte », « acceptable »", "<b>4</b> (ou 3)"],
 ["« moyenne », « modérée », « intermédiaire »", "<b>3</b>"], ["« lourde », « médiocre », « complexe »", "<b>2</b>"], ["« très mauvaise », « ne résout pas », « aucun », « extrêmement complexe »", "<b>1</b>"]], [80, 20])}
<p class="sm">⚠ Pour <b>Simplicité</b> ou <b>Coût</b> : <b>5 = favorable</b> (très simple, pas cher). « Aucun développement » = Simplicité 5.</p>
{H("Mini-exemple : choisir un outil de messagerie d'équipe")}
{T(["Solution", "Utilité ×3", "Facilité ×2", "Coût ×1", "Calcul", "Total"], [["Slack", "5", "4", "2", "5×3 + 4×2 + 2×1", "<b>25</b>"], ["E-mail", "2", "5", "5", "2×3 + 5×2 + 5×1", "21"], ["Teams", "4", "3", "4", "4×3 + 3×2 + 4×1", "22"]], [16, 12, 12, 10, 36, 14], cls="t vt")}
<p class="sm">Slack gagne (25). Score maximum possible = 5 × (3 + 2 + 1) = 30.</p>
{KEY("Erreur n°1 : additionner les notes sans multiplier. Toujours écrire UNE ligne de calcul complète dans la copie pour montrer la méthode.")}
""")

add("E4", E, "La matrice multicritère expliquée pas à pas", f"""
{CLAIR("La <b>matrice multicritère</b> sert à <b>prendre la décision finale</b>. Les critères et leurs poids (%) viennent de la <b>situation de l'entreprise</b> (budget, délai, priorités). On note de 1 à 10, on multiplie par le %, on additionne : on obtient une note sur 10.")}
{H("Étape A — trouver les critères dans le paragraphe")}
{T(["Si le texte dit…", "… le critère est", "… et il pèse"], [["« priorité absolue », « avant tout », « critique »", "ce sujet (ex. intégrité des données)", "<b>le plus fort</b> (35-45 %)"],
 ["« budget restreint », « délai court », « un seul développeur », « petite équipe »", "simplicité / maintenabilité / coût / délai", "fort (20-30 %)"],
 ["« simple d'utilisation », « réactive », « fluide »", "expérience utilisateur / performance", "moyen (10-20 %)"], ["« peu important », « secondaire », « à long terme »", "ce critère", "faible (5-10 %)"]], [40, 34, 26])}
{H("Étape B — fixer les poids (méthode simple)")}
{OL(["<b>Classer</b> les 4 critères du plus important au moins important.", "Donner des % <b>décroissants</b> (ex. 40 / 30 / 20 / 10).", "Vérifier : <b>total = 100 %</b>.", "Écrire <b>une phrase de justification</b> par poids (citer le mot du texte)."])}
{H("Étape C — noter et calculer")}
<div class="calc">Score = (note C1 × % C1) + (note C2 × % C2) + (note C3 × % C3) + (note C4 × % C4)<br>Ex. : 10 × 0,40 + 7 × 0,30 + 7 × 0,20 + 9 × 0,10 = 4 + 2,1 + 1,4 + 0,9 = 8,4 / 10</div>
{T(["Note /10", "Signification"], [["9-10", "excellent, parfait sur ce critère"], ["7-8", "bon"], ["5-6", "moyen, acceptable"], ["3-4", "faible"], ["1-2", "très mauvais / ne répond pas au critère"]], [20, 80])}
{H("Vote pondéré ou matrice ? La différence")}
{T(["", "Vote pondéré", "Matrice multicritère"], [["À quoi ça sert", "Trier vite, pré-classer", "Décider objectivement"], ["Critères et poids", "Donnés, généraux (×5, ×4…)", "Tirés du contexte (%)"], ["Notes", "1 à 5", "1 à 10"], ["Quand", "Juste après le brainstorming", "Après le vote, avant de réaliser"]], [24, 38, 38])}
{KEY("NB du prof : les poids exacts comptent peu, l'ORDRE des priorités compte. Total = 100 % obligatoirement.")}
""")

add("E5", E, "Trouver la cause (5 Pourquoi) et trier les solutions", f"""
{CLAIR("Au lieu de « réparer vite » (redémarrer, ajouter de la mémoire…), on se demande <b>« pourquoi ? » plusieurs fois de suite</b> jusqu'à la <b>vraie cause</b>. Si on supprime la vraie cause, le problème ne revient plus.")}
{H("Comment faire")}
{OL(["Écrire le problème de façon <b>précise et mesurable</b> (qui, quoi, quand, combien : QQOQCP).", "Demander « Pourquoi ? » et répondre avec un <b>fait</b>, pas une supposition.", "Recommencer sur la réponse (environ 5 fois).",
 "Tester la dernière réponse : « si on la corrige, le problème disparaît-il ? » → oui = <b>cause racine</b>.", "Ne jamais chercher un <b>coupable</b> : on cherche une cause dans le processus."])}
<div class="calc">Problème : « Mon téléphone est déchargé à midi. »<br>Pourquoi ? → la batterie se vide vite · Pourquoi ? → une appli tourne en permanence<br>Pourquoi ? → le GPS reste activé · Pourquoi ? → l'appli de sport n'a jamais été fermée<br>Cause racine : l'appli garde le GPS actif → réglage « GPS seulement pendant l'utilisation »<br>Mauvaise solution (symptôme) : acheter une batterie externe</div>
{H("Trier des solutions : les 3 questions à se poser")}
{T(["Question", "Si OUI", "Si NON"], [["1. Traite-t-elle la <b>cause racine</b> ?", "candidate « règle réellement »", "palliatif / temporaire"], ["2. Crée-t-elle un <b>nouveau problème</b> (blocage, lenteur, perte, complexité) ?", "« introduit de nouveaux problèmes »", "bonne candidate"], ["3. Est-elle <b>réaliste</b> dans le contexte (budget, délai, équipe) ?", "on la garde", "on l'écarte ou on la repousse"]], [50, 26, 24])}
{T(["Catégorie", "Signe qui ne trompe pas", "Exemples FlowTask"], [["<b>Règle réellement</b>", "empêche ou détecte l'écrasement, sans effet secondaire majeur", "verrouillage optimiste"],
 ["<b>Temporaire / palliatif</b>", "informe, prévient, réduit… mais l'écrasement reste possible", "horodatage, email, bouton désactivé"], ["<b>Nouveaux problèmes</b>", "règle peut-être, mais bloque, ralentit, complique ou fait perdre des données", "verrou pessimiste, file d'attente, merge auto, rafraîchissement"]], [24, 44, 32])}
{KEY("Symptôme = ce qu'on voit. Cause racine = ce qui le provoque. Le prof sanctionne les solutions qui ne traitent que le symptôme.")}
""")

add("E6", E, "Découper le travail : WBS et plan d'action pas à pas", f"""
{CLAIR("La <b>WBS</b>, c'est la <b>liste de tout le travail</b> rangée en arbre : le projet en haut, puis les grands blocs, puis les petites tâches. Elle dit <b>QUOI</b> faire, pas QUAND. Le <b>plan d'action</b> ajoute <b>qui, quand, avec quoi</b> et comment on saura que c'est réussi.")}
{H("Faire une WBS en 4 étapes")}
{OL(["Mettre le <b>projet</b> en haut (niveau 0).", "Le découper en <b>grands blocs</b> (phases ou livrables) : 1.0, 2.0, 3.0…", "Découper chaque bloc en <b>tâches</b> (1.1, 1.2…) commençant par un <b>verbe</b> (concevoir, coder, tester).",
 "S'arrêter quand chaque tâche a un <b>résultat mesurable</b> et <b>un responsable</b>. Vérifier qu'<b>aucun travail n'est oublié</b> (gestion de projet, tests, doc, formation)."])}
<div class="calc">0  Corriger les écrasements de FlowTask<br>├─ 1.0 Gestion : 1.1 planifier · 1.2 suivre l'avancement · 1.3 suivre les risques<br>├─ 2.0 Conception : 2.1 ajouter le champ version au modèle · 2.2 définir le message de conflit<br>├─ 3.0 Développement : 3.1 lire la version au chargement · 3.2 contrôler la version à l'enregistrement · 3.3 écran de conflit<br>├─ 4.0 Tests : 4.1 tests unitaires · 4.2 test de 2 éditions simultanées · 4.3 recette utilisateur<br>└─ 5.0 Livraison : 5.1 mise en production · 5.2 documentation · 5.3 bilan (leçons apprises)</div>
{H("Transformer la WBS en plan d'action")}
{T(["Tâche (WBS)", "Responsable", "Quand", "Ressources", "Réussi si…"], [["3.2 Contrôle de version", "Développeur", "Jours 4-6", "1 dev, base de test", "2e enregistrement concurrent refusé"],
 ["4.2 Test simultané", "Développeur + 1 utilisateur", "Jour 8", "2 navigateurs", "0 modification perdue"], ["5.1 Mise en production", "Développeur", "Jour 10", "serveur", "aucune erreur en 48 h"]], [26, 20, 12, 18, 24])}
{T(["", "WBS", "Plan d'action"], [["Contient", "toutes les tâches, en arbre", "les actions dans l'ordre"], ["Temps", "<b>non</b> (statique)", "<b>oui</b> (dates, durées)"], ["Répond à", "QUOI faire ?", "QUI, QUAND, AVEC QUOI, COMMENT vérifier ?"]], [20, 40, 40])}
{KEY("WBS = arbre de tâches sans dates. Plan d'action = dates + responsables + ressources + indicateurs de succès.")}
""")

add("E7", E, "Les risques expliqués : identifier, calculer, traiter", f"""
{CLAIR("Un <b>risque</b>, c'est un problème <b>qui pourrait arriver</b>. On les <b>liste</b> (RBS), on les <b>mesure</b> (gravité, criticité) et on décide quoi faire : <b>empêcher</b>, <b>diminuer</b>, <b>transférer</b> ou <b>accepter</b>.")}
{H("1. Identifier et ranger (RBS = arbre des risques)")}
<p class="sm">On fait un brainstorming + on relit la check-list des projets passés, puis on range chaque risque dans <b>4 familles</b> :</p>
{T(["Famille", "Exemples"], [["<b>Techniques</b>", "bug, panne, piratage"], ["<b>Organisationnels</b>", "budget, délai, coordination"], ["<b>Humains</b>", "absence, manque de formation, erreur"], ["<b>Environnementaux</b>", "coupure électrique, fournisseur en panne"]], [30, 70])}
{H("2. Calculer (formules du prof)")}
<div class="calc">Gravité = Impact coût + Impact délai + Impact qualité   (chaque impact de 1 à 5)<br>Criticité = Gravité × Probabilité                      (probabilité de 1 à 5)</div>
{T(["Risque (FlowTask)", "Coût", "Délai", "Qualité", "Gravité", "Proba.", "Criticité", "Lecture"], [["Le seul développeur est absent", "3", "5", "2", "10", "2", "<b>20</b>", "à surveiller"],
 ["La correction introduit un bug", "2", "3", "4", "9", "3", "<b>27</b>", "à réduire (tests)"], ["Données perdues pendant la migration", "3", "3", "5", "11", "2", "<b>22</b>", "sauvegarde avant"]], [32, 8, 8, 9, 9, 8, 10, 16], cls="t vt")}
<p class="sm">Plus la criticité est grande, plus le risque passe en haut de la liste. Matrice du prof : <b>N1</b> acceptable · <b>N2</b> risque projet · <b>N3</b> risque entreprise · <b>N4</b> inacceptable.</p>
{H("3. Traiter : l'ordre du cours")}
{T(["Question", "Action", "Exemple"], [["Peut-on <b>supprimer</b> le risque ?", "Éliminer (provisions pour aléas)", "Ne pas migrer les données : ajouter juste une colonne"],
 ["Sinon, le rendre <b>moins probable</b> ?", "Action <b>préventive</b>", "Tests automatiques avant livraison"], ["Sinon, le rendre <b>moins grave</b> ?", "Action <b>curative</b>", "Plan de retour arrière prêt"],
 ["Sinon ?", "<b>Transférer</b> (assurance, client, prestataire) ou <b>accepter</b> (risque résiduel)", "Support externe en astreinte"]], [30, 34, 36])}
{H("4. Piloter et capitaliser")}
<p class="sm">Suivre chaque risque : état (latent / actif), traitement (non traité / en réduction / maîtrisé), tendance. À la fin, <b>capitaliser</b> : noter ce qui s'est passé et ce qui a marché pour que le <b>prochain projet</b> connaisse déjà ces risques.</p>
""")

add("E8", E, "SWOT, QQOQCP et logigramme pas à pas", f"""
{CLAIR("<b>SWOT</b> = regarder ses <b>points forts et faibles</b> (dedans) et les <b>chances et dangers</b> (dehors) avant de décider. <b>QQOQCP</b> = 7 questions pour bien décrire un problème. <b>Logigramme</b> = dessin du chemin d'un processus avec ses décisions.")}
{H("SWOT en 4 étapes")}
{OL(["Choisir le sujet (l'entreprise, ou une solution précise).", "<b>Interne</b> (ce qu'on contrôle) : Forces / Faiblesses.", "<b>Externe</b> (ce qu'on ne contrôle pas) : Opportunités / Menaces.", "Conclure : utiliser les forces pour saisir les opportunités, corriger les faiblesses, se protéger des menaces."])}
{T(["Exemple : solution « verrouillage optimiste »", "Positif", "Négatif"], [["<b>Interne</b>", "<b>Forces</b> : aucune perte de données, simple, rapide", "<b>Faiblesses</b> : l'utilisateur doit parfois ressaisir"],
 ["<b>Externe</b>", "<b>Opportunités</b> : technique standard, documentée par tous les frameworks", "<b>Menaces</b> : conflits fréquents si l'équipe utilisatrice grandit beaucoup"]], [30, 35, 35])}
{H("QQOQCP : remplir les 7 cases")}
{T(["Qui ?", "Quoi ?", "Où ?", "Quand ?", "Comment ?", "Combien ?", "Pourquoi ?"], [["2 utilisateurs", "modifs écrasées", "écran d'édition", "éditions en même temps", "UPDATE sans contrôle", "x pertes / semaine", "intégrité, confiance"]], cls="t vt")}
{H("Logigramme en 5 règles")}
{OL(["Commencer et finir par un <b>ovale</b> (DÉBUT / FIN).", "Chaque <b>action</b> dans un <b>rectangle</b>, avec un verbe (« Charger la tâche »).", "Chaque <b>question</b> dans un <b>losange</b>, avec deux sorties étiquetées <b>OUI</b> et <b>NON</b>.",
 "Relier par des <b>flèches</b> dans l'ordre ; prévoir les <b>retours en arrière</b> (reprendre l'édition).", "Montrer les <b>deux chemins</b> : le cas normal (succès) et le cas d'erreur (conflit). Exemple complet : X7."])}
{KEY("SWOT : interne = S, W ; externe = O, T. Logigramme : ovale, rectangle, losange OUI / NON, deux chemins.")}
""")

add("E9", E, "Le cas FlowTask expliqué à quelqu'un qui ne code pas", f"""
{CLAIR("Deux personnes ouvrent <b>la même fiche</b> en même temps. Chacune la modifie puis enregistre. La <b>deuxième</b> efface sans le savoir le travail de la <b>première</b> : c'est le « <b>conflit d'écriture</b> » (race condition).")}
<div class="calc">10 h 00  Ali ouvre la tâche (titre « Rapport »)        Sara ouvre la même tâche<br>10 h 02  Ali change le titre en « Rapport final », enregistre ✔<br>10 h 03  Sara change la description, enregistre ✔ … mais avec l'ANCIEN titre<br>Résultat : le titre d'Ali est perdu, personne n'est prévenu</div>
{H("La solution choisie : le verrouillage optimiste, expliqué")}
{OL(["Chaque fiche porte un <b>numéro de version</b> (comme « v5 »). Quand on ouvre la fiche, on note ce numéro.",
 "À l'enregistrement, le serveur vérifie : « la fiche est-elle toujours en v5 ? »",
 "<b>Oui</b> → on enregistre et elle passe en v6. <b>Non</b> (quelqu'un l'a modifiée entre-temps) → on <b>refuse</b>, on montre la nouvelle version et on propose de recommencer.",
 "<b>Personne ne perd son travail sans être prévenu.</b>"])}
{T(["Les 10 solutions en une phrase", "Verdict simple"], [
 ["1 Verrou optimiste : vérifier le n° de version avant d'enregistrer", "✔ la bonne"], ["2 Dernier écrit gagne : ne rien changer", "✘ le problème continue"],
 ["3 Verrou pessimiste : bloquer la fiche pour les autres pendant qu'on l'édite", "~ marche, mais bloque tout le monde"], ["4 Journalisation : tout garder et fusionner à la main", "~ fiable, mais très lourd"],
 ["5 Bouton désactivé : empêcher le double-clic", "✘ ne concerne qu'une personne"], ["6 Email : prévenir les autres", "✘ arrive trop tard"],
 ["7 Fusion automatique : mélanger les deux versions", "~ risqué, très complexe"], ["8 File d'attente : traiter les enregistrements un par un", "~ lent, lourd"],
 ["9 Recharger la page toutes les 10 s", "✘ fait perdre ce qu'on tape"], ["10 Afficher la date de dernière modif", "✘ informe seulement"]], [74, 26])}
{H("Pourquoi c'est la meilleure pour FlowTask ?")}
{UL(["Besoin : avant tout <b>ne perdre aucune donnée</b>, avec <b>un seul développeur</b>, <b>2 semaines</b>, un <b>budget serré</b>, une application <b>simple et réactive</b>.",
 "Le verrouillage optimiste coche tout : fiable, rapide à coder, ne bloque personne.", "Confirmé par le vote pondéré (60/70) et la matrice (8,4/10)."])}
""")


add("CA1", E, "Méthode de calcul : vote pondéré et matrice MMC", f"""
{SVG_VPMMC}
{CALC([("Formule", "TOTAL = (Résolution × 5) + (UX × 4) + (Simplicité × 3) + (Performance × 2)"),
       ("Maximum possible", "5 × (5 + 4 + 3 + 2) = 5 × 14 = 70"),
       ("Lire les notes", "guide de la Sol. 1 → Résolution 5 · UX 4 · Simplicité 3 · Performance 5"),
       ("Remplacer", "(5 × 5) + (4 × 4) + (3 × 3) + (5 × 2)"),
       ("Calculer", "25 + 16 + 9 + 10 = 60"),
       ("Conclure", "60 / 70 → on compare avec les 9 autres lignes et on classe (X5)")], "Vote pondéré pas à pas — FlowTask, solution 1")}
{CALC([("Formule", "SCORE = (C1 × P1) + (C2 × P2) + (C3 × P3) + (C4 × P4)"),
       ("Vérifier les poids", "40 % + 30 % + 20 % + 10 % = 100 % ✔ → en décimal : 0,40 · 0,30 · 0,20 · 0,10"),
       ("Lire les notes /10", "Sol. 1 → C1 = 10 · C2 = 7 · C3 = 7 · C4 = 9"),
       ("Remplacer", "10 × 0,40 + 7 × 0,30 + 7 × 0,20 + 9 × 0,10"),
       ("Calculer", "4 + 2,1 + 1,4 + 0,9 = 8,40"),
       ("Conclure", "8,40 / 10 → le plus grand score = la décision (X6)")], "Matrice multicritère pas à pas — FlowTask, solution 1")}
{T(["Autre ligne complète (atelier C2)", "Calcul écrit en entier", "Résultat"], [
 ["VP Sol. 10 (F×5, UX×5, Cpx×3, Coût×2, Délai×4)", "5×5 + 5×5 + 2×3 + 2×2 + 2×4 = 25 + 25 + 6 + 4 + 8", "<b>68</b> / 95"],
 ["MMC Sol. 1 (35 / 25 / 20 / 10 / 10 %)", "10×0,35 + 8×0,25 + 5×0,20 + 6×0,10 + 4×0,10 = 3,5 + 2 + 1 + 0,6 + 0,4", "<b>7,5</b> / 10"]], [34, 50, 16])}
{PIEGES(["× 0,40 = × 4 puis ÷ 10 (7 × 0,4 = 2,8). × 0,25 = ÷ 4.", "Un score MMC est toujours entre 1 et 10 ; un total VP ne dépasse jamais le maximum.",
 "Écris toujours UNE ligne de calcul complète dans la copie : le prof note la méthode."], "Astuces de calcul")}
""")

add("CA2", E, "Méthode de calcul : gravité, criticité, matrice N1-N4", f"""
{CALC([("Formule 1", "Gravité G = Impact coût (Ic) + Impact délai (Id) + Impact qualité (Iq) · chaque impact de 1 à 5"),
       ("Formule 2", "Criticité C = Gravité × Probabilité (P de 1 à 5)"),
       ("Lire les données", "« Perte de données (race condition) » : Ic = 2 · Id = 2 · Iq = 5 · P = 4"),
       ("Gravité", "G = 2 + 2 + 5 = 9"),
       ("Criticité", "C = 9 × 4 = 36"),
       ("Conclure", "36 > 22 > 21 : c'est le risque le plus critique du tableau B6 → on le traite en premier")], "Risque pas à pas — tableau B6")}
{CALC([("Données", "« La correction introduit un bug » : Ic = 2 · Id = 3 · Iq = 4 · P = 3"),
       ("Gravité", "2 + 3 + 4 = 9"), ("Criticité", "9 × 3 = 27"),
       ("Conclure", "27 > 22 > 20 → 1er du tableau E7 → action préventive (tests avant livraison)")], "Deuxième exemple — tableau E7")}
{SVG_CRIT}
{T(["Après le calcul : que faire ? (ordre du cours)", "Type d'action"], [["1. Peut-on <b>supprimer</b> le risque ?", "éliminer (provisions pour aléas)"],
 ["2. Sinon, baisser la <b>probabilité</b>", "action préventive"], ["3. Sinon, baisser l'<b>impact</b>", "action curative"],
 ["4. Sinon", "transférer (assurance, client…) ou accepter le risque résiduel"]], [56, 44])}
{KEY("G = Ic + Id + Iq (on ADDITIONNE). C = G × P (on MULTIPLIE). Plus C est grand, plus le risque est prioritaire.")}
""")


# =================================================================== X examen corrigé
X = "X · Examen S1 2026-27 corrigé"
HX = "<div>Examen 1er semestre 2026-2027 · Gestion de Projet IT · 2h00 · SDDI 5 · Mbida Mohamed · <b>Documents NON autorisés</b></div>"

add("CA3", E, "Exemple réel A→Z (1/3) : le vote pondéré du cours", f"""
{CLAIR("Exemple <b>du cours 4 du Pr Mbida</b> (site e-commerce). On suit <b>chaque chiffre</b> : d'où il vient, qui le décide, comment on le calcule. C'est exactement la même chaîne qu'à l'examen (Étapes 2 et 3).")}
{FLOW([("Problème", "40 % des clients abandonnent le panier au paiement"), ("5 Pourquoi", "cause : API des frais de port, 5 fournisseurs l'un après l'autre (8 s)"),
       ("Brainstorming", "5 solutions proposées par l'équipe"), ("Vote pondéré", "garder les 2 meilleures"), ("MMC", "choisir la solution")], dark=(3,))}
{H("1. D'où viennent les chiffres du vote ?")}
{T(["Élément", "Qui le donne ?", "Dans cet exemple"], [
 ["Les <b>solutions</b>", "le brainstorming (à l'examen : la liste du sujet)", "Cache 10 min · Appels parallèles · Pré-calcul · Fournisseur unique · Frais fixes"],
 ["Les <b>critères</b>", "l'équipe (à l'examen : <b>le sujet</b>)", "Impact · Rapidité de mise en place · Coût"],
 ["Les <b>coefficients</b>", "l'équipe (à l'examen : <b>le sujet</b>, ex. ×5 ×4 ×3 ×2)", "aucun : tous ×1 → on additionne"],
 ["Les <b>notes 1-5</b>", "l'avis de l'équipe (à l'examen : <b>le guide de comparaison</b>)", "voir le tableau ci-dessous · <b>5 = favorable</b> (Coût 5 = pas cher)"]], [17, 38, 45])}
{H("2. Le tableau du cours, ligne par ligne")}
{T(["Solution", "Impact", "Rapidité", "Coût", "Calcul", "Score"], [
 ["Cache 10 min", "4", "5", "4", "4 + 5 + 4", "<b>13</b>"], ["Frais fixes estimés", "2", "5", "5", "2 + 5 + 5", "12"],
 ["Appels parallèles", "5", "3", "3", "5 + 3 + 3", "11"], ["Pré-calcul au panier", "4", "2", "4", "4 + 2 + 4", "10"], ["Fournisseur unique", "3", "4", "2", "3 + 4 + 2", "9"]], [30, 12, 13, 10, 22, 13], cls="t vt")}
{T(["Note", "Pourquoi ce chiffre ? (le cours donne la note ; ceci est notre lecture du cas)"], [
 ["Cache : Impact 4", "réduit fortement l'attente, mais la 1<sup>re</sup> requête reste lente"],
 ["Appels parallèles : Impact 5", "attaque directement la cause (8 s séquentielles → ≈ le temps du fournisseur le plus lent)"],
 ["Appels parallèles : Rapidité 3 · Coût 3", "il faut <b>refactoriser</b> l'API : plusieurs jours de développement"],
 ["Frais fixes : Impact 2", "rapide et gratuit, mais le prix affiché est <b>faux</b> : ne règle pas vraiment le problème"]], [30, 70])}
{KEY("Piège du cours : « Frais fixes » est 2<sup>e</sup> (12) mais le prof garde le TOP 2 = Cache + Appels parallèles. Pourquoi ? Impact 2 = ne traite pas la cause. Le vote PRÉ-CLASSE, il ne décide pas : tu dois commenter ce genre de cas.")}
{REFS(("CA4", "suite : la MMC"), ("E3", "méthode VP"), ("B3", "fiche cours"))}
""")

add("CA4", E, "Exemple réel A→Z (2/3) : la matrice MMC du cours", f"""
{H("3. D'où viennent les critères et les poids ?")}
{T(["Critère", "Poids", "Pourquoi ce poids (le contexte)"], [
 ["Performance", "<b>30 %</b>", "le problème EST la lenteur (8 s) → critère le plus fort"],
 ["Maintenabilité", "25 %", "l'équipe devra faire vivre la solution (2 devs)"],
 ["Scalabilité", "25 %", "le trafic du site va grandir"],
 ["Coût", "20 %", "important, mais moins que régler le problème"],
 ["<b>Total</b>", "<b>100 %</b>", "30 + 25 + 25 + 20 = 100 ✔ → en décimal 0,30 · 0,25 · 0,25 · 0,20"]], [22, 14, 64])}
<p class="sm">Ici c'est l'équipe qui choisit. <b>À l'examen, c'est toi</b> : tu tires les critères et leur ordre du paragraphe du sujet (E4, XS5).</p>
{H("4. Les notes /10 (9-10 excellent · 7-8 bon · 5-6 moyen · 3-4 faible)")}
{T(["Solution", "Perf. 30 %", "Maint. 25 %", "Coût 20 %", "Scal. 25 %"], [
 ["Cache 10 min", "8 · rapide, sauf 1<sup>re</sup> requête", "7 · gérer l'expiration du cache", "9 · presque gratuit", "6 · données vieilles de 10 min"],
 ["Appels parallèles", "9 · traite la cause", "6 · code concurrent plus délicat", "7 · jours de refactorisation", "8 · tient la montée en charge"]], [20, 20, 20, 20, 20], cls="t vt")}
{CALC([("Cache 10 min", "8 × 0,30 + 7 × 0,25 + 9 × 0,20 + 6 × 0,25"), ("→ résultat", "= 2,40 + 1,75 + 1,80 + 1,50 = <b>7,45</b> / 10"),
       ("Appels parallèles", "9 × 0,30 + 6 × 0,25 + 7 × 0,20 + 8 × 0,25"), ("→ résultat", "= 2,70 + 1,50 + 1,40 + 2,00 = <b>7,60</b> / 10"),
       ("Classement", "Appels parallèles (7,60) &gt; Cache (7,45)")], "5. Le calcul, chiffre par chiffre")}
<p class="sm">⚠ Le support du cours affiche <b>7,65</b> pour les appels parallèles ; l'addition exacte donne <b>7,60</b>. Le classement ne change pas. Leçon : refais toujours ton addition.</p>
{H("6. La décision du cours (et comment la justifier)")}
{BOX("Décision", "« Commencer par le <b>cache</b> (solution rapide) puis planifier la <b>refactorisation</b> (appels parallèles). » → La MMC dit que la meilleure solution durable est <b>appels parallèles</b>. Le VP dit que le <b>cache</b> est le plus rapide à faire. Le chef de projet combine les deux : un gain rapide maintenant + la vraie solution ensuite.", "k")}
{KEY("Une bonne conclusion cite les DEUX outils : « Le VP classe X premier (rapide), la MMC classe Y premier (meilleur sur Performance 30 %) ; je retiens Y, avec X en solution d'attente. »")}
{REFS(("CA5", "et à l'examen ?"), ("E4", "méthode MMC"), ("CA1", "calcul FlowTask"))}
""")

add("CA5", E, "Exemple réel A→Z (3/3) : les chiffres à l'examen", f"""
{H("Est-ce à l'examen ? OUI : Étape 2 = vote pondéré, Étape 3 = MMC")}
{T(["Chiffre", "Donné par le sujet ?", "Comment tu l'obtiens", "Exemple FlowTask (XS3-XS6)"], [
 ["Solutions", "<b>OUI</b>", "tu les recopies", "les 10 solutions de l'Étape 1"],
 ["Critères + coefficients du VP", "<b>OUI</b>", "tu les recopies", "Résolution ×5 · UX ×4 · Simplicité ×3 · Performance ×2"],
 ["Notes VP 1-5", "<b>à traduire</b>", "une phrase du guide → un chiffre (table E3)", "« résout le conflit de manière élégante » → Résolution <b>5</b>"],
 ["Critères MMC", "<b>NON, à toi</b>", "mots du paragraphe → 4 familles", "« intégrité des données » → C1 Intégrité"],
 ["Poids MMC %", "<b>NON, à toi</b>", "l'expression la plus forte = le plus gros %", "« priorité absolue » → C1 = 40 %"],
 ["Notes MMC 1-10", "<b>à traduire</b>", "une phrase de l'analyse comparative → un chiffre (échelle E4)", "« résout parfaitement » → <b>10</b> · « correcte » → 7"]], [18, 15, 31, 36])}
{H("Traduire une phrase en note : 3 exemples réels du sujet")}
{T(["Phrase du sujet (Sol. 1)", "Axe", "Note"], [
 ["« expérience utilisateur acceptable (peut devoir re-saisir) »", "UX (VP)", "<b>4</b> /5 · acceptable = bon, avec un petit défaut"],
 ["« complexité de développement moyenne »", "Simplicité (VP)", "<b>3</b> /5 · moyen = 3"],
 ["« Performance excellente, pas de verrouillage côté base »", "Performance (MMC)", "<b>9</b> /10 · excellent = 9-10"]], [52, 18, 30])}
{H("Comment utiliser l'outil le jour J (6 gestes)")}
{FLOW([("1. Recopier", "solutions + coefficients donnés"), ("2. Souligner", "les mots du guide : résout, expérience, complexe…"), ("3. Traduire", "mot → note (E3 /5, E4 /10)"),
       ("4. Calculer", "note × coef. (ou × %) puis Σ, une ligne écrite en entier"), ("5. Classer", "du plus grand au plus petit"), ("6. Conclure", "VP pré-classe, MMC décide + 2 raisons du texte")], dark=(3,), per_row=3)}
{PIEGES(["Inventer une note qui ne vient d'aucune phrase : le prof vérifie la cohérence note ↔ guide.", "Simplicité / Coût : 5 (ou 10) = favorable (très simple, pas cher).",
 "Poids MMC dont la somme ≠ 100 % ; oublier de citer le mot du texte qui justifie le poids.", "Prendre le 1<sup>er</sup> du VP sans regarder s'il résout la cause (Frais fixes, Sol. 2 « Dernier écrit gagne »)."])}
{KEY("Les poids exacts comptent peu (NB du prof) : ce qui est noté, c'est l'ORDRE des priorités, la cohérence des notes avec le texte et la justification.")}
{REFS(("XS3", "sujet VP"), ("XS5", "sujet MMC"), ("X5", "corrigé VP"), ("X6", "corrigé MMC"))}
""")

add("X0", X, "Résumé X · l'examen 2026-27 et comment l'attaquer", f"""
{H("Ordre de travail")}
{FLOW([("Sujet XS", "fais-le seul au brouillon ; cache le corrigé avec une feuille"), ("Corrige-toi", "le corrigé X suit : compare ligne par ligne"),
       ("Note tes erreurs", "calcul ? catégorie ? justification ?"), ("Refais", "le lendemain, sans regarder")], dark=(0,), per_row=4)}
{H("Ce que demande chaque partie du sujet")}
{T(["Partie", "Ce qu'on te demande", "Outil / page méthode", "Sujet", "Corrigé"], [
 ["Q1-Q11", "11 questions de cours (dont 1 bonus)", "définition → utilité → exemple (A2)", "XS1", "X1-X3"],
 ["Étape 1", "classer 10 solutions en 3 catégories", "3 questions du tri (E5)", "XS2", "X4"],
 ["Étape 2", "vote pondéré : 10 lignes de calcul", "CA1 (formule, max 70)", "XS3-XS4", "X5"],
 ["Étape 3", "4 critères + poids, puis notes /10", "E4 + CA1", "XS5-XS6", "X6"],
 ["Étape 4", "logigramme du flux décrit", "E8 (formes standard)", "XS7", "X7"]], [13, 33, 30, 12, 12])}
{RESUME([
 "La <b>cause racine est donnée</b> dans le cadre du projet : relis-la avant de trier.",
 "Une « vraie » solution doit <b>empêcher ou détecter</b> l'écriture concurrente, sans créer un nouveau problème.",
 "Notes du VP (1-5) et de la MMC (1-10) : <b>traduis le guide du sujet</b>, phrase par phrase.",
 "Critères MMC : cherche les mots « priorité absolue », « budget », « délai », « un seul développeur », « réactive », « simple ».",
 "Commente toujours l'écart entre le classement du VP et celui de la MMC.",
 "Logigramme : ovale début / fin, rectangle action, losange question OUI / NON, chemin succès + chemin conflit."])}
{PIEGES(["Recopier le guide sans donner de note chiffrée.", "Poids MMC sans justification (une phrase par poids).", "Logigramme sans la boucle « reprendre l'édition »."])}
""")

add("XS1", X, "Sujet 2026-27 · Partie I : questions de cours", f"""
{SUJET(HX, '''<p><b>Questions de compréhension :</b></p><ol style="margin:0;padding-left:4.5mm">
<li>Citez deux contextes généraux en GDP IT dans lesquels l'analyse SWOT peut être utilisée.</li>
<li>À partir de votre expérience dans l'utilisation de la méthode QQOQCP lors de vos mini-projets, expliquez son utilité dans la gestion de projet IT.</li>
<li>Quel est le rôle d'un facilitateur dans le cadre de la gestion de projet IT ?</li>
<li>Quelle est la différence entre un plan d'action et une décomposition du projet selon la méthode WBS ?</li>
<li>Quelle méthode permet d'évaluer les risques d'un projet ? Précisez la formule de calcul associée.</li>
<li>Est-il possible d'utiliser, dans une matrice MMC, des critères et des pondérations différents de ceux utilisés dans la grille VP ? Justifiez votre réponse.</li>
<li>Quels sont les deux scénarios dans lesquels on utilise la conception logigramme en GDP IT ?</li>
<li>En quoi la connaissance de la structure organisationnelle de l'entreprise d'accueil peut-elle être utile dans le cadre d'un projet IT ?</li>
<li>Comment mesure-t-on la gravité d'un risque ? Quel est l'intérêt de cette mesure dans la gestion de projet IT ?</li>
<li>Quel est l'apport de la capitalisation des données dans la phase de maîtrise des risques d'un projet IT ?</li>
<li><b>Question bonus :</b> dans le cadre de l'analyse transactionnelle, comment peut-on éviter ou sortir du triangle de Karpman lors des réunions d'un projet IT ?</li></ol>''')}
{METHODE([
 "Q1 : pense aux <b>moments où l'on doit décider</b> (lancer le projet ? choisir une option ?). Fiches B4, E8.",
 "Q2 : récite les 7 questions, puis dis <b>à quoi sert</b> la grille ; donne un exemple sur un cas réel. B5.",
 "Q3 : le mot a <b>deux sens</b> dans le cours : une structure (autorité ?) et un animateur d'atelier. B2, B3.",
 "Q4 : compare sur 3 axes : forme (arbre / liste) · temps (oui / non) · question (quoi / qui-quand). E6.",
 "Q5 et Q9 : nomme la méthode, écris les <b>deux formules</b>, ajoute un exemple chiffré. CA2.",
 "Q6 : réponds oui / non, puis compare le <b>rôle</b> des deux outils et cite l'atelier du prof. E4, C2.",
 "Q7 : pense à <b>avant</b> (le processus actuel) et <b>après</b> (la solution choisie). E8.",
 "Q8 : qui décide ? qui donne les ressources ? quels conflits ? E2, B2.",
 "Q10 : regarde où revient la flèche dans le schéma de la maîtrise des risques. B6.",
 "Bonus : nomme les 3 rôles du triangle, puis l'état du moi qui permet d'en sortir. L2."])}
{REFS(("X1", "corrigé Q1-Q2"), ("X1B", "Q3-Q4"), ("X2", "Q5-Q6"), ("X2B", "Q7-Q8"), ("X3", "Q9-Q10"), ("X3B", "bonus"))}
""")

add("XS2", X, "Sujet 2026-27 · Exercice : cadre et Étape 1 (tri)", f"""
{SUJET("Exercice applicatif : Analyse et Choix d'Architecture — Projet « FlowTask »", '''
<p><b>Cadre du projet :</b> vous êtes le développeur principal de FlowTask, une application web simple de gestion de tâches. L'application a un problème : quand deux utilisateurs modifient la même tâche en même temps, les modifications de l'un écrasent celles de l'autre sans avertissement. La cause technique est connue : l'application effectue une simple opération de mise à jour dans la base de données sans vérifier l'état précédent de la donnée.</p>
<p><b>Votre mission globale :</b> évaluer différentes solutions techniques pour résoudre ce conflit d'écriture (« race condition »).</p>
<p><b>ÉTAPE 1 : SOLUTIONS PRÉ-DÉFINIES POUR ÉVALUATION</b><br><b>Mission 1 :</b> voici dix solutions proposées. Certaines règlent vraiment le problème, d'autres ne le résolvent que temporairement, et d'autres encore créent de nouveaux problèmes. <b>Structurez-les en trois catégories : les solutions qui règlent réellement le problème, celles qui ne le résolvent que temporairement (si ça existe dans la liste), et celles qui introduisent de nouveaux problèmes.</b></p>
<ol style="margin:0;padding-left:4.5mm">
<li>Verrouillage optimiste : ajouter un champ version à la tâche. La mise à jour n'est permise que si la version reçue correspond à celle en base de données.</li>
<li>Dernier écrit gagne : conserver la logique actuelle et accepter que la dernière soumission écrase la précédente.</li>
<li>Verrouillage pessimiste : verrouiller l'enregistrement de la tâche en base dès qu'un utilisateur commence à l'éditer.</li>
<li>Journalisation des changements : enregistrer toutes les modifications dans un historique et laisser les utilisateurs fusionner les conflits manuellement.</li>
<li>Désactiver le bouton après clic : empêcher l'utilisateur de soumettre le formulaire deux fois.</li>
<li>Notifier les utilisateurs : envoyer un email aux autres éditeurs potentiels pour les prévenir qu'une tâche est en cours d'édition.</li>
<li>Merge automatique : tenter de fusionner automatiquement les changements de différents champs (ex. titre modifié par A, description par B).</li>
<li>Système de file d'attente : placer chaque demande de modification dans une file pour les traiter une par une.</li>
<li>Rafraîchissement automatique : recharger la page toutes les 10 secondes pour voir les changements des autres.</li>
<li>Horodatage de dernière modification : afficher la date / heure de la dernière modification pour informer l'utilisateur qu'un changement a peut-être eu lieu.</li></ol>''')}
{METHODE([
 "Relis la <b>cause technique</b> : une bonne solution doit agir sur CETTE cause (l'écriture sans vérification).",
 "Pour chaque solution, pose les 3 questions de E5 : traite la cause ? crée un nouveau problème (blocage, lenteur, perte, complexité) ? réaliste ?",
 "Une solution qui <b>informe</b> ou <b>prévient</b> sans empêcher l'écrasement ne règle pas réellement le problème.",
 "Écris pour chaque numéro : <b>catégorie + 1 ligne de justification</b>. Présente le résultat en 3 blocs.",
 "Pèse bien la parenthèse « (si ça existe dans la liste) » avant de remplir la 2e catégorie."])}
{REFS(("X4", "corrigé Étape 1"), ("E5", "méthode du tri"))}
""")

add("XS3", X, "Sujet 2026-27 · Étape 2 : vote pondéré", f"""
{SUJET("ÉTAPE 2 : VOTE PONDÉRÉ", '''
<p><b>Mission 2 :</b> évaluez les 10 solutions avec un vote pondéré. En vous basant sur l'appréciation générale ci-dessous, notez chaque solution de 1 à 5 (1 = très mauvais, 5 = excellent) sur chaque axe de comparaison.</p>
<p><b>Guide de comparaison subjectif (pour vous aider à noter) :</b></p>
<ul style="margin:0;padding-left:4.5mm">
<li>Sol. 1 (Verrouillage optimiste) : résout le conflit de manière élégante, expérience utilisateur acceptable (peut devoir re-saisir), complexité de développement moyenne.</li>
<li>Sol. 2 (Dernier écrit gagne) : aucun développement, très mauvaise expérience (perte de données), ne résout pas le problème.</li>
<li>Sol. 3 (Verrouillage pessimiste) : évite tout conflit, mais expérience utilisateur très mauvaise (blocages), ne scale pas.</li>
<li>Sol. 4 (Journalisation) : très fiable et offre un historique, très complexe à développer et lourd pour l'utilisateur final.</li>
<li>Sol. 5 (Désactiver bouton) : simple, mais ne résout absolument pas le conflit entre <i>différents</i> utilisateurs.</li>
<li>Sol. 6 (Notification email) : n'empêche pas la perte de données, n'est pas une solution technique au conflit.</li>
<li>Sol. 7 (Merge auto) : expérience utilisateur potentiellement bonne si ça marche, extrêmement complexe et risqué à développer.</li>
<li>Sol. 8 (File d'attente) : résout le conflit, mais expérience utilisateur très mauvaise (latence), architecture lourde.</li>
<li>Sol. 9 (Rafraîchissement auto) : expérience intrusive (perte de saisie), ne résout pas le conflit d'écriture.</li>
<li>Sol. 10 (Horodatage) : améliore l'information, mais n'empêche en rien l'écrasement des données.</li></ul>
<p class='sm'>(La grille à compléter suit : XS4.)</p>''')}
{METHODE([
 "Souligne dans chaque phrase du guide les mots qui parlent d'un axe : « résout » → Résolution, « expérience » → UX, « complexe » → Simplicité.",
 "Traduis avec la table de E3 (« excellent » = 5 … « très mauvaise » = 1). Simplicité : <b>5 = très simple</b>. Si l'axe n'est pas cité, déduis-le prudemment.",
 "Écris tes 40 notes au brouillon avant de remplir la grille XS4."])}
{REFS(("XS4", "grille à remplir"), ("E3", "traduire le guide"), ("X5", "corrigé"))}
""")

add("XS4", X, "Sujet 2026-27 · Étape 2 : grille de vote à compléter", f"""
{SUJET("ÉTAPE 2 : VOTE PONDÉRÉ — tableau de vote à compléter", BLANK(SOLS_FT, [("Résolution (×5)", "[ ]/5"), ("Exp. utilisateur (×4)", "[ ]/5"), ("Simplicité dev (×3)", "[ ]/5"), ("Performance (×2)", "[ ]/5"), ("TOTAL", "")], [30, 15, 15, 15, 15, 10])
 + '<p><b>Méthode de calcul :</b> TOTAL = (Résolution ×5) + (Exp. utilisateur ×4) + (Simplicité dev ×3) + (Performance ×2)</p>')}
{METHODE([
 "Remplis d'abord <b>toutes les notes</b> (colonne par colonne), puis seulement les totaux.",
 "Calcule chaque ligne en entier comme dans CA1 : note × coefficient pour chaque axe, puis addition. Chaque total doit être ≤ 70.",
 "Classe les 10 totaux du plus grand au plus petit.",
 "Écris 2 lignes de commentaire : une solution qui ne résout rien est-elle bien classée ? Pourquoi ? Que faut-il faire ensuite ?"])}
{REFS(("X5", "corrigé Étape 2"), ("CA1", "calcul pas à pas"), ("E3", "traduire le guide"))}
""")

add("XS5", X, "Sujet 2026-27 · Étape 3 A : critères et poids MMC", f"""
{SUJET("ÉTAPE 3 : MATRICE MULTI-CRITÈRES — A. Orientation stratégique et choix des critères", '''
<p>FlowTask constitue une application légère employée par une équipe de petite taille. Son objectif principal est d'offrir un outil fiable et simple d'utilisation. Le budget alloué au développement est restreint et le délai imparti pour cette correction est fixé à deux semaines. La priorité absolue consiste à garantir l'intégrité des données en évitant toute perte de modifications, tout en maintenant une interface réactive et simple. La solution technique retenue devra impérativement pouvoir être maintenue par un unique développeur.</p>
<p><b>Mission 3 :</b> sur la base de ce paragraphe, <b>extrayez 4 critères</b> d'évaluation pertinents et <b>attribuez-leur une pondération</b> (total = 100 %) qui reflète ces priorités.</p>'''
 + T(["Critère (Cx)", "Pondération (Px) justifiée"], [["C1.", "P1. ……… %"], ["C2.", "P2. ……… %"], ["C3.", "P3. ……… %"], ["C4.", "P4. ……… %"], ["<b>Total</b>", "<b>100 %</b>"]], [50, 50])
 + "<p class='sm'><b>NB :</b> c'est à vous d'attribuer ces pondérations. Elles sont volontairement approximatives, car l'important n'est pas le chiffre exact, mais l'ordre de priorité que vous déterminez en fonction des orientations de l'entreprise.</p>")}
{METHODE([
 "Surligne dans le paragraphe chaque mot qui exprime un <b>besoin</b> ou une <b>contrainte</b> (fiable, simple, budget, délai, intégrité, réactive, un développeur).",
 "Regroupe les mots qui parlent de la même chose : tu dois obtenir <b>4 familles</b> = 4 critères.",
 "Cherche l'expression la plus forte (« priorité absolue », « impérativement ») : elle donne le <b>poids le plus élevé</b>.",
 "Donne des % décroissants, vérifie que le total fait 100 %, et écris <b>une phrase de justification</b> par poids (cite le mot du texte). Table d'aide : E4, étape A."])}
{REFS(("X6", "corrigé Mission 3"), ("E4", "méthode MMC"))}
""")

add("XS6", X, "Sujet 2026-27 · Étape 3 B : notes de la MMC", f"""
{SUJET("ÉTAPE 3 — B. Analyse comparative pour la notation", '''
<p><b>Mission 4 :</b> pour noter chaque solution de <b>1 à 10</b> sur les critères que vous avez choisis, servez-vous de cette analyse comparative.</p>
<ul style="margin:0;padding-left:4.5mm">
<li>Sol. 1 (Verrouillage optimiste) : résout parfaitement le conflit de données. L'expérience utilisateur est correcte (message d'erreur clair en cas de conflit). Complexité de mise en œuvre modérée, bien comprise et documentée. Performance excellente, pas de verrouillage côté base.</li>
<li>Sol. 2 (Dernier écrit gagne) : ne résout aucun problème, c'est le statu quo. Expérience utilisateur désastreuse (perte de travail silencieuse). Simplicité et performance maximales, mais au prix de la fiabilité.</li>
<li>Sol. 3 (Verrouillage pessimiste) : résout le conflit en l'empêchant. Expérience utilisateur très mauvaise (interface bloquée, timeout). Complexe à gérer (déverrouillage, gestion des erreurs). Performance médiocre (verrous maintenus en base).</li>
<li>Sol. 4 (Journalisation) : résout le conflit et offre un historique. Expérience utilisateur lourde (merge manuel). Extrêmement complexe à développer et maintenir. Performance variable.</li>
<li>Sol. 5 (Désactiver bouton) : ne résout pas le conflit entre utilisateurs. Expérience correcte pour un seul utilisateur. Très simple à développer. Performance neutre.</li>
<li>Sol. 6 (Notification email) : ne résout pas le conflit (la notification arrive après l'écrasement). Expérience non pertinente pour un problème de synchronisation en temps réel. Complexité inutile. Performance faible.</li>
<li>Sol. 7 (Merge auto) : tente de résoudre le conflit de manière complexe. Expérience utilisateur potentiellement bonne si réussi. Complexité de développement maximale et très risquée. Performance correcte.</li>
<li>Sol. 8 (File d'attente) : résout le conflit techniquement. Expérience utilisateur inacceptable (modification différée de plusieurs secondes). Architecture lourde et complexe. Performance faible (latence).</li>
<li>Sol. 9 (Rafraîchissement auto) : ne résout pas le conflit et peut l'aggraver (perte de saisie). Expérience intrusive et mauvaise. Simple à développer. Performance impactée.</li>
<li>Sol. 10 (Horodatage) : ne résout pas le conflit, ne fait qu'informer. Expérience améliorée (plus d'info) mais insuffisante. Simple à développer. Performance neutre.</li></ul>
<p><b>Tableau de la matrice multi-critères à compléter :</b> colonnes Note C1 /10 · Note C2 /10 · Note C3 /10 · Note C4 /10 · SCORE FINAL (une ligne par solution, 1 à 10).<br>
<b>Calcul :</b> SCORE FINAL = (Note C1 × P1) + (Note C2 × P2) + (Note C3 × P3) + (Note C4 × P4)</p>''')}
{METHODE([
 "Chaque paragraphe suit le même ordre : résolution → expérience → complexité → performance. Relie chaque phrase à <b>tes</b> critères C1-C4.",
 "Échelle /10 : 9-10 excellent · 7-8 bon · 5-6 moyen · 3-4 faible · 1-2 très mauvais (E4). « Maximale » = 10, « désastreuse » = 1.",
 "Calcule une ligne complète comme dans CA1, puis compare avec le classement du VP : la MMC confirme-t-elle ou corrige-t-elle le VP ?",
 "Termine par une <b>décision écrite</b> : la solution retenue + 2 raisons tirées du paragraphe."])}
{REFS(("X6", "corrigé Mission 4"), ("CA1", "calcul MMC"))}
""")

add("XS7", X, "Sujet 2026-27 · Étape 4 : logigramme", f"""
{SUJET("ÉTAPE 4 : CONCEPTION — LOGIGRAMME DE SYNCHRONISATION", '''
<p><b>Cadre projet pour la conception du logigramme :</b> puisque vous avez choisi de mettre en place la solution du <b>verrouillage optimiste</b>, il vous est désormais demandé de modéliser le nouveau flux de synchronisation pour l'équipe.</p>
<p><b><u>Fonctionnement du flux de synchronisation optimiste :</u></b></p>
<ol style="margin:0;padding-left:4.5mm">
<li><b>Chargement :</b> quand un utilisateur ouvre une tâche pour l'éditer, l'application récupère son contenu <b>et son numéro de version actuel</b> depuis la base de données.</li>
<li><b>Édition :</b> l'utilisateur modifie les champs (titre, description) localement dans son navigateur.</li>
<li><b>Soumission :</b> à l'enregistrement, l'application envoie les nouvelles données <b>avec le numéro de version qu'elle avait récupéré</b>.</li>
<li><b>Vérification de la version :</b> le serveur compare la version reçue avec la version actuelle de la tâche en base de données.
<ul style="margin:0;padding-left:4mm"><li><b>Si les versions correspondent :</b> aucune autre modification n'a eu lieu. La mise à jour est appliquée, la version est incrémentée (ex. de v5 à v6), et une confirmation est envoyée.</li>
<li><b>Si les versions diffèrent :</b> une autre modification est intervenue entre-temps. La mise à jour est <b>rejetée</b>. L'utilisateur reçoit un message d'erreur clair lui montrant les nouvelles données de la tâche (post-modification) et lui proposant de reprendre son édition.</li></ul></li></ol>
<p><b>Mission 5 :</b> en vous appuyant sur la description précédente, concevez un logigramme qui représente fidèlement ce flux. Pour cela, employez les formes standard : un ovale pour le début et la fin, un rectangle pour les processus et les actions, et un losange pour les décisions. Assurez-vous de bien modéliser les deux chemins principaux, à savoir le succès et le conflit.</p>''')}
{METHODE([
 "Fais d'abord la <b>liste des actions</b> du texte (1 verbe = 1 rectangle), dans l'ordre 1 → 4.",
 "Cherche la <b>seule question</b> du flux (mot « compare ») : c'est le losange, avec deux sorties OUI et NON.",
 "Dessine le chemin OUI jusqu'à FIN, puis le chemin NON : que reçoit l'utilisateur ? où revient-il s'il reprend ?",
 "Vérifie : 1 ovale DÉBUT, 1 ovale FIN, flèches partout, OUI / NON écrits, les 4 étapes du texte présentes. Règles : E8."])}
{REFS(("X7", "corrigé Étape 4"), ("E8", "règles du logigramme"))}
<div style="border:1pt dashed #000;height:44mm;padding:1mm 1.5mm;font-size:7.4pt;font-style:italic">Zone brouillon : dessine ton logigramme ici (DÉBUT → … → FIN).</div>
""")

add("X1", X, "Questions de compréhension Q1 · Q2 (SWOT, QQOQCP)", f"""
<p class="sm muted">Corrigé rédigé à partir des supports du prof (pas un corrigé officiel). Réponses calibrées pour 4-6 lignes.</p>
{Q(1, "Deux contextes en GDP IT où l'analyse SWOT peut être utilisée")}
{RA("(1) L'avant-projet / diagnostic stratégique · (2) le choix d'une solution ou d'une technologie.", [
 "<b>SWOT</b> = Forces / Faiblesses (diagnostic <b>interne</b>) × Opportunités / Menaces (diagnostic <b>externe</b>).",
 "<b>Avant-projet</b> : décider si l'entreprise lance le projet (ses compétences, son budget face au marché et à la concurrence).",
 "<b>Choix d'une solution</b> : un SWOT par option candidate, avant la matrice multicritère (MMC).",
 "Exemples du cours : IA, API Open Data, Cloud, IoT dans le projet écoresponsable ; kiosques vs alertes géolocalisées.",
 "Autres réponses acceptables : préparer l'analyse des risques (menaces → RBS, l'arbre des risques), bilan / retour d'expérience."])}
{Q(2, "Utilité de la méthode QQOQCP (expérience des mini-projets)")}
{RA("QQOQCP = 7 questions pour cadrer un problème ou un besoin de façon complète et factuelle.", [
 "Les 7 questions : <b>Qui ? Quoi ? Où ? Quand ? Comment ? Combien ? Pourquoi ?</b>",
 "Utilité : définir le <b>problème précis et mesurable</b> avant d'analyser (1re étape du 5 Pourquoi).",
 "Aussi : rédiger le cahier des charges, répartir les responsabilités, ne rien oublier."])}
{T(["Question", "Exemple FlowTask", "Question", "Exemple FlowTask"], [
 ["<b>Quoi ?</b>", "modifications écrasées", "<b>Comment ?</b>", "update sans vérifier l'état précédent"],
 ["<b>Qui ?</b>", "2 utilisateurs sur la même tâche", "<b>Combien ?</b>", "nombre de pertes, budget 2 semaines"],
 ["<b>Où ?</b>", "écran d'édition / base", "<b>Pourquoi ?</b>", "intégrité et confiance"],
 ["<b>Quand ?</b>", "éditions simultanées", "", ""]], [14, 36, 14, 36])}
""")

add("X1B", X, "Questions Q3 · Q4 : facilitateur, WBS vs plan (suite)", f"""
{Q(3, "Rôle d'un facilitateur dans la gestion de projet IT")}
{RA("Il fait circuler l'information et anime le groupe, sans autorité sur les personnes.", [
 "<b>Cours (structures)</b> : dans la structure « facilitateur », le gestionnaire <b>n'a pas d'autorité</b> sur les intervenants.",
 "Il <b>s'assure que la communication et la motivation sont maintenues</b>.",
 "<b>En atelier</b> (brainstorming, VP) : il anime, rappelle l'objectif et les règles (pas de jugement, quantité &gt; qualité).",
 "Il <b>note toutes les idées</b>, gère le temps et la parole, regroupe les idées.",
 "Il reste <b>neutre</b>, désamorce les conflits et conduit le groupe au consensus."])}
{Q(4, "Différence entre un plan d'action et une décomposition WBS")}
{RA("WBS = QUOI faire (arbre, sans le temps) · plan d'action = QUI, QUAND, AVEC QUOI et COMMENT vérifier.")}
{T(["", "WBS", "Plan d'action"], [
 ["Nature", "décomposition <b>arborescente et statique</b> de tout le travail (projet → lots → tâches)", "<b>dynamique</b> : ordonne les actions <b>dans le temps</b>"],
 ["Temps", "<b>sans le temps</b> ni l'ordonnancement (cours)", "échéances, avec responsables, ressources, risques"],
 ["Qualités", "complète, non ambiguë, tâches mesurables", "<b>mesures de succès</b> chiffrées"],
 ["Sert à", "PERT, budget, choix faire / sous-traiter", "piloter la réalisation"],
 ["Exemple", "1.0 Gestion · 2.0 Conception · 3.0 Dév. … (E6)", "atelier : 6-8 semaines, 2 devs seniors + architecte, temps de réponse &lt; 200 ms"]], [16, 42, 42])}
{KEY("La WBS dit QUOI faire ; le plan d'action dit QUI, QUAND, AVEC QUOI et COMMENT vérifier.")}
""")

add("X2", X, "Questions de compréhension Q5 · Q6 (risques, VP / MMC)", f"""
{Q(5, "Méthode d'évaluation des risques et formule associée")}
{RA("La matrice de criticité : Criticité = Gravité × Probabilité, avec Gravité = Ic + Id + Iq.", [
 "Matrice probabilité × impact, échelle 1 à 5 : <b>Gravité = Impact Coût + Impact Délai + Impact Qualité</b>.",
 "<b>Criticité = Gravité (Ic + Id + Iq) × Probabilité</b>.",
 "La criticité classe le risque en 4 zones : <b>N1</b> acceptables · <b>N2</b> risques projet · <b>N3</b> risques entreprise · <b>N4</b> inacceptables.",
 "Exemple : Ic 3 + Id 4 + Iq 2 = gravité 9 ; probabilité 3 → criticité <b>27</b>."])}
{Q(6, "Peut-on utiliser dans une MMC des critères et pondérations différents de ceux de la grille VP ?")}
{RA("Oui : les deux outils n'ont pas le même rôle.", [
 "Le <b>VP</b> = <b>pré-classement rapide</b> : appréciation générale du groupe, coefficients fixés, notes 1-5.",
 "La <b>MMC</b> = <b>décision finale objective</b> : critères et poids (%) tirés de l'<b>orientation stratégique</b> de l'entreprise (budget, délai, compétences).",
 "Preuve dans le cours (atelier RDV médicaux) : VP = Fiabilité, UX, Complexité, Coût, Délai.",
 "… et MMC = Précision 35 %, Performance 25 %, Maintenabilité 20 %, Coût 10 %, Délai 10 %.",
 "Avec des critères identiques, la MMC ne ferait que recopier le VP.",
 "Seule condition : rester <b>cohérent avec les objectifs</b> et justifier chaque poids."])}
{KEY("VP = pré-classer (coefficients donnés, 1-5). MMC = décider (% tirés du contexte, 1-10). Critères différents = normal.")}
""")

add("X2B", X, "Questions Q7 · Q8 : logigramme, structure (suite)", f"""
{Q(7, "Deux scénarios où l'on utilise la conception logigramme en GDP IT")}
{RA("(1) Analyser l'existant · (2) concevoir et communiquer la solution retenue.", [
 "<b>Analyser l'existant</b> : représenter le processus actuel pour repérer où il casse.",
 "Ex. : flux d'enregistrement de FlowTask sans contrôle → la cause de l'écrasement apparaît.",
 "<b>Concevoir la solution</b> : modéliser le nouveau flux pour l'équipe avant de coder (ex. flux du verrouillage optimiste, Étape 4).",
 "Le cours modélise aussi la gestion des risques en logigramme.",
 "Dans les deux cas : le <b>scénario nominal (succès)</b> et le <b>scénario alternatif (échec / conflit)</b>.",
 "Formes standard : ovale début / fin, rectangle action, losange décision."])}
{Q(8, "En quoi connaître la structure organisationnelle de l'entreprise d'accueil est-il utile ?")}
{RA("Elle dit qui décide, comment obtenir les ressources et quels conflits anticiper.", [
 "Le cours distingue 5 structures : <b>fonctionnelle, par projets, facilitateur, coordonnateur, matricielle</b>.",
 "L'<b>autorité du chef de projet</b> varie de nulle (facilitateur) à forte (par projets).",
 "Savoir <b>qui décide et valide</b>, à qui rendre compte ; identifier le <b>sponsor</b> (celui qui finance) et les parties prenantes.",
 "Savoir comment <b>obtenir les ressources</b> (négocier avec les chefs de service en coordonnateur / matricielle).",
 "Adapter la communication et <b>anticiper les conflits de priorités</b> (double hiérarchie en matricielle), donc des risques organisationnels."])}
""")

add("X3", X, "Questions Q9 · Q10 : gravité, capitalisation", f"""
{Q(9, "Comment mesure-t-on la gravité d'un risque ? Intérêt de cette mesure")}
{RA("Gravité = Impact Coût + Impact Délai + Impact Qualité ; elle sert à hiérarchiser les risques et choisir la réponse.", [
 "Chaque impact est noté, par ex. de 1 à 5. Combinée à la probabilité : <b>Criticité = Gravité × Probabilité</b>.",
 "Intérêt 1 : <b>hiérarchiser</b> les risques et concentrer le temps et le budget sur les plus graves.",
 "Intérêt 2 : choisir la réponse : <b>éliminer</b> (provisions pour aléas) ou <b>réduire la probabilité</b> (actions préventives)…",
 "… ou <b>réduire l'impact</b> coût / délai / performance (actions curatives), transférer (assurance, client, interne), accepter le risque résiduel.",
 "Intérêt 3 : préparer un <b>plan de secours</b> pour les plus graves."])}
{Q(10, "Apport de la capitalisation des données dans la phase de maîtrise des risques")}
{RA("Elle renvoie l'expérience vers le référentiel : les risques deviennent « connus » dès le projet suivant.", [
 "Dans le schéma du cours, la <b>capitalisation</b> clôt la maîtrise (pilotage, transfert, plans de secours et de prévention).",
 "Elle <b>revient alimenter le référentiel / la check-list</b> de l'identification.",
 "Apports : meilleures estimations des probabilités et impacts ; <b>parades efficaces réutilisées</b>.",
 "Mémoire de l'organisation (moins de dépendance aux personnes) ; <b>amélioration continue</b> (leçons apprises)."])}
{SVG_MAITRISE}
""")

add("X3B", X, "Bonus Q11 : sortir du triangle de Karpman (suite)", f"""
{Q(11, "Bonus : éviter ou sortir du triangle de Karpman en réunion de projet IT")}
{RA("Sortir en parlant depuis l'état Adulte ; prévenir par des règles de réunion et des décisions objectives.", [
 "<b>Analyse transactionnelle</b> (E. Berne) : états du moi <b>Parent / Adulte / Enfant</b>.",
 "<b>Triangle dramatique</b> (S. Karpman) : <b>Persécuteur</b> (« c'est la faute du dev »), <b>Sauveur</b> (fait le travail des autres), <b>Victime</b> (« on ne peut rien faire »).",
 "Les rôles tournent et bloquent la réunion."])}
{SVG_KARPMAN}
{H("Sortir : chaque rôle devient une posture Adulte")}
{T(["Rôle dramatique", "Posture Adulte", "Concrètement"], [
 ["<b>Persécuteur</b>", "<b>assertif</b>", "faits + besoin, sans attaque"],
 ["<b>Sauveur</b>", "<b>soutien</b>", "aide seulement si demandée, fait grandir"],
 ["<b>Victime</b>", "<b>responsable</b>", "demande, propose une solution"]], [26, 22, 52])}
{H("Prévenir")}
{UL(["Ordre du jour et règles de réunion ; <b>facilitateur neutre</b>.", "Parler de <b>problèmes et pas de personnes</b> (5 Pourquoi : « exclure la recherche de coupables »).",
 "Décisions objectives (VP / MMC) ; actions avec <b>responsable et échéance</b>."])}
{KEY("Karpman : Persécuteur → assertif · Sauveur → soutien · Victime → responsable, toujours depuis l'état Adulte.")}
""")

TRI = [
 ("1. Verrouillage optimiste", "<b>Règle réellement</b>", "Champ version : l'update n'est accepté que si la version n'a pas changé. Aucune perte, pas de verrou en base, complexité modérée."),
 ("2. Dernier écrit gagne", "Ne règle pas (statu quo)", "Rien ne change : la perte silencieuse continue."),
 ("3. Verrouillage pessimiste", "Règle mais <b>nouveaux problèmes</b>", "Plus de conflit, mais interface bloquée, verrous orphelins / timeouts, ne monte pas en charge."),
 ("4. Journalisation + fusion manuelle", "Règle mais <b>nouveaux problèmes</b>", "Fiable et historisé, mais très complexe à développer et fusion manuelle lourde pour l'utilisateur."),
 ("5. Désactiver le bouton", "Ne règle pas (palliatif)", "Empêche le double envoi d'<b>un</b> utilisateur, pas le conflit entre <b>deux</b> utilisateurs."),
 ("6. Notification email", "Ne règle pas (palliatif)", "Prévient trop tard (après l'écrasement) ; complexité inutile, spam."),
 ("7. Merge automatique", "<b>Nouveaux problèmes</b>", "Marche seulement si les champs diffèrent ; même champ → conflit ; fusions incohérentes, très risqué."),
 ("8. File d'attente", "Règle mais <b>nouveaux problèmes</b>", "Sérialise les écritures, mais latence de plusieurs secondes et architecture lourde."),
 ("9. Rafraîchissement auto 10 s", "<b>Nouveaux problèmes</b>", "Réduit la fenêtre sans la fermer et <b>fait perdre la saisie en cours</b>."),
 ("10. Horodatage", "Ne règle pas (temporaire)", "Informe qu'un changement a « peut-être » eu lieu, n'empêche pas l'écrasement."),
]
add("X4", X, "Exercice — Étape 1 : trier les 10 solutions (race condition)", f"""
<p class="sm"><b>Cause racine donnée</b> : l'application fait un <b>simple UPDATE</b> sans vérifier l'état précédent de la donnée → « lost update » (race condition). Une vraie solution doit <b>détecter ou empêcher</b> l'écriture concurrente, sans dégrader le reste.</p>
{T(["Solution", "Catégorie", "Justification (1 ligne)"], [list(r) for r in TRI], [24, 22, 54])}
{H("Réponse structurée attendue")}
<div class="mq">
<div class="m"><b class="l">A. Règlent réellement</b><b>1 Verrouillage optimiste</b> (seule solution propre). Acceptés si justifiés : 3, 4, 8, qui règlent mais avec un coût (voir C).</div>
<div class="s"><b class="l">B. Temporaire / palliatif</b>5 bouton · 6 email · 10 horodatage (signalent ou réduisent, l'écrasement reste possible) · 2 = aucune résolution (statu quo).</div>
<div class="w" style="grid-column:1 / span 2"><b class="l">C. Introduisent de nouveaux problèmes</b>3 blocages / timeouts · 4 complexité, fusion manuelle · 7 fusions incohérentes, risque élevé · 8 latence, architecture lourde · 9 perte de saisie, expérience intrusive.</div>
</div>
{KEY("« (si ça existe dans la liste) » est un indice : aucune solution ne règle le problème « temporairement » au sens strict. Les palliatifs (5, 6, 10, 2) ne traitent pas la cause racine.")}
""")

VP = [  # nom, R×5, UX×4, S×3, P×2, justification
 ("1. Verrouillage optimiste", 5, 4, 3, 5, "résout élégamment ; UX acceptable (re-saisie) ; complexité moyenne"),
 ("2. Dernier écrit gagne", 1, 1, 5, 5, "aucun dev, mais perte de données"),
 ("3. Verrouillage pessimiste", 5, 1, 2, 2, "évite tout conflit ; blocages ; ne scale pas"),
 ("4. Journalisation", 5, 2, 1, 3, "très fiable, très complexe, lourd"),
 ("5. Désactiver bouton", 1, 3, 5, 5, "simple, ne résout pas le conflit multi-utilisateur"),
 ("6. Notification email", 1, 1, 2, 2, "n'empêche pas la perte ; pas une solution technique"),
 ("7. Merge auto", 3, 4, 1, 4, "bonne UX si ça marche ; extrêmement complexe et risqué"),
 ("8. File d'attente", 4, 1, 1, 1, "résout ; latence ; architecture lourde"),
 ("9. Rafraîchissement auto", 1, 1, 4, 2, "intrusif (perte de saisie) ; ne résout pas"),
 ("10. Horodatage", 2, 3, 5, 5, "améliore l'information ; n'empêche pas l'écrasement"),
]


def _vp_rows():
    rows = []
    for n, r, u, s, p, j in VP:
        tot = 5 * r + 4 * u + 3 * s + 2 * p
        rows.append([f"{n}<div class='sm muted'>{j}</div>", str(r), str(u), str(s), str(p), f"<b>{tot}</b>"])
    return rows


add("X5", X, "Exercice — Étape 2 : vote pondéré (notes 1-5 × coefficients)", f"""
<div class="calc">TOTAL = (Résolution × 5) + (Expérience utilisateur × 4) + (Simplicité dev × 3) + (Performance × 2) · maximum = 5 × 14 = 70</div>
{T(["Solution (note tirée du guide)", "Résol. ×5", "UX ×4", "Simpl. ×3", "Perf. ×2", "TOTAL /70"], _vp_rows(), [50, 10, 10, 10, 10, 10], cls="t vt")}
<div class="calc">Exemple Sol. 1 : (5×5) + (4×4) + (3×3) + (5×2) = 25 + 16 + 9 + 10 = 60<br>Exemple Sol. 10 : (2×5) + (3×4) + (5×3) + (5×2) = 10 + 12 + 15 + 10 = 47</div>
{T(["Rang", "Solution", "Score"], [["1", "<b>Verrouillage optimiste</b>", "<b>60</b>"], ["2", "Horodatage", "47"], ["3 (ex æquo)", "Journalisation · Désactiver bouton · Merge auto", "42"],
 ["…", "Pessimiste 39 · Dernier écrit 34 · File d'attente 29 · Rafraîchissement 25 · Email 19", ""]], [16, 70, 14])}
{BOX("Commentaire attendu (fait la différence)", "Le vote pondéré place l'<b>horodatage 2e</b> et le <b>bouton</b> 3e alors qu'ils ne résolvent pas le problème : la <b>simplicité ×3</b> et la <b>performance ×2</b> récompensent les solutions qui ne font rien. C'est la <b>limite du VP</b> (appréciation générale, coefficients non liés au contexte) : on affine donc avec la <b>matrice multicritère</b> (Étape 3).", "g")}
""")

MMC = [  # nom, C1 intégrité, C2 simplicité/maint., C3 UX, C4 perf
 ("1. Verrouillage optimiste", 10, 7, 7, 9), ("2. Dernier écrit gagne", 1, 10, 1, 10), ("3. Verrouillage pessimiste", 9, 4, 2, 3),
 ("4. Journalisation", 9, 2, 4, 5), ("5. Désactiver bouton", 1, 10, 6, 6), ("6. Notification email", 1, 3, 2, 3),
 ("7. Merge auto", 6, 1, 7, 7), ("8. File d'attente", 8, 3, 1, 2), ("9. Rafraîchissement auto", 1, 8, 2, 4), ("10. Horodatage", 2, 9, 5, 6),
]
W = (0.40, 0.30, 0.20, 0.10)


def _mmc_rows():
    rows = []
    for n, *v in MMC:
        tot = sum(a * b for a, b in zip(v, W))
        rows.append([n] + [str(x) for x in v] + [f"<b>{tot:.2f}</b>".replace(".", ",")])
    return rows


add("X6", X, "Exercice — Étape 3 : matrice multicritère", f"""
{H("Mission 3 — 4 critères extraits du paragraphe + pondérations")}
{T(["Critère", "Mot-clé du paragraphe", "Poids"], [
 ["<b>C1 Intégrité des données</b> (fiabilité, aucune perte)", "« priorité absolue : garantir l'intégrité des données en évitant toute perte » · « outil fiable »", "<b>40 %</b>"],
 ["<b>C2 Simplicité de mise en œuvre et maintenabilité</b>", "« budget restreint » · « délai de 2 semaines » · « maintenue par un unique développeur » · « équipe de petite taille »", "<b>30 %</b>"],
 ["<b>C3 Expérience utilisateur</b>", "« simple d'utilisation » · « interface … simple »", "<b>20 %</b>"],
 ["<b>C4 Performance / réactivité</b>", "« interface réactive » · « application légère »", "<b>10 %</b>"]], [34, 54, 12])}
{UL(["<b>Ordre justifié</b> : l'intégrité est « absolue » → 1er ; les 3 contraintes (budget, 2 semaines, 1 développeur) pèsent ensemble → 2e.",
 "L'UX simple → 3e ; la réactivité, déjà bonne pour une application légère → 4e.",
 "D'autres chiffres sont acceptés si cet <b>ordre</b> est respecté (NB de l'énoncé)."])}
{H("Mission 4 — notes /10 (analyse comparative) et score")}
{T(["Solution", "C1 40 %", "C2 30 %", "C3 20 %", "C4 10 %", "SCORE /10"], _mmc_rows(), [36, 12, 12, 12, 12, 16], cls="t vt")}
<div class="calc">SCORE = (C1 × 0,40) + (C2 × 0,30) + (C3 × 0,20) + (C4 × 0,10)<br>Sol. 1 : 10×0,4 + 7×0,3 + 7×0,2 + 9×0,1 = 4 + 2,1 + 1,4 + 0,9 = <b>8,40</b><br>Sol. 3 : 9×0,4 + 4×0,3 + 2×0,2 + 3×0,1 = 3,6 + 1,2 + 0,4 + 0,3 = 5,50</div>
{RA("Décision : verrouillage optimiste (8,40).", ["1er au VP <b>et</b> à la MMC, avec un écart net (+2,9 sur les suivants, pessimiste et journalisation 5,50).",
 "Il garantit l'intégrité, tient en 2 semaines pour un seul développeur et ne bloque pas l'interface."])}
""")

add("X7", X, "Exercice — Étape 4 : logigramme du verrouillage optimiste", f"""
{SVG_LOGI}
{T(["Point noté", "Ce qu'il faut montrer"], [
 ["Formes standard", "<b>Ovale</b> début / fin · <b>rectangle</b> action · <b>losange</b> décision (une seule question OUI / NON)"],
 ["Fidélité au texte", "Les 4 étapes de l'énoncé dans l'ordre : chargement + version, édition locale, soumission + version, vérification"],
 ["Chemin succès", "Versions égales → mise à jour appliquée, <b>version incrémentée</b> (v5 → v6), confirmation"],
 ["Chemin conflit", "Versions différentes → <b>rejet</b>, message clair + nouvelles données, proposition de <b>reprendre l'édition</b> (boucle)"]], [26, 74])}
<p class="sm"><b>Plus technique (bonus)</b> : la vérification et l'écriture doivent être <b>atomiques</b> : <code>UPDATE tache SET …, version = version + 1 WHERE id = ? AND version = ?</code> ; 0 ligne modifiée = conflit (HTTP 409).</p>
""")

# =================================================================== Y examen 2025-26 corrigé
Y = "Y · Examen 2025-26 corrigé (TeamTrack)"
HY = "<div>Examen surveillé semestre 2025-2026 · Gestion de Projet IT · 2h00 · SDDI 5 · Mbida Mohamed · <b>Documents autorisés</b></div>"

add("Y0", Y, "Résumé Y · l'examen 2025-26 comparé à 2026-27", f"""
{FLOW([("10 questions", "mêmes notions qu'en 2026-27, autres formulations"), ("Exercice", "TeamTrack = même cas que FlowTask"),
       ("Étapes 1-4", "tri → VP → MMC → logigramme"), ("Conclusion", "le prof réutilise son sujet d'une année à l'autre")], dark=(3,), per_row=4)}
{T(["", "2025-26 (TeamTrack)", "2026-27 (FlowTask)"], [
 ["Documents", "<b>autorisés</b>", "<b>NON autorisés</b> → il faut tout savoir par cœur"],
 ["Partie I", "10 questions (séquence des outils, 5 Pourquoi, structure, WBS, SWOT, quick-fix, VP / MMC, logigramme, criticité + RBS, capitalisation)", "10 questions + 1 bonus (Karpman)"],
 ["Exercice", "mêmes 10 solutions · VP ×5 ×4 ×3 ×2 · paragraphe « TaskSync »", "idem · paragraphe « FlowTask »"],
 ["Dernière étape", "logigramme du verrouillage optimiste", "idem"]], [16, 46, 38])}
{RESUME([
 "Les notions reviennent chaque année : <b>outils</b>, <b>structures</b>, <b>WBS</b>, <b>SWOT</b>, <b>VP / MMC</b>, <b>logigramme</b>, <b>risques</b>, <b>capitalisation</b>.",
 "Nouveau en 2025-26 : <b>dessiner la séquence des outils</b> (Q1) et le <b>quick-fix</b> (Q6) : sache-les.",
 "L'exercice est <b>identique</b> : si tu sais faire XS2-XS7, tu sais faire YS2.",
 "Paragraphes « TaskSync » et « FlowTask » : mêmes priorités → même logique de critères et de poids."])}
{REFS(("YS1", "sujet Q1-Q10"), ("YS2", "sujet exercice"), ("Y1", "corrigé"))}
{KEY("Entraîne-toi sur YS1 comme sur un vrai examen : 3 min par question, 4-6 lignes, sans regarder le corrigé.")}
""")

add("YS1", Y, "Sujet 2025-26 · Partie I : questions de cours", f"""
{SUJET(HY, '''<p><b>Questions de compréhension :</b></p><ol style="margin:0;padding-left:4.5mm">
<li>Représentez, à l'aide d'un schéma ou d'une figure, la séquence logique d'utilisation des principaux outils de Gestion de Projet (GDP) informatique.</li>
<li>À quel besoin répond principalement l'outil des 5 Pourquoi (5PQ) dans le cadre d'une analyse de problème ?</li>
<li>Dans quel type de structure organisationnelle le chef de projet bénéficie-t-il de l'autorité hiérarchique et décisionnelle la plus forte ? Auprès de quelles catégories de personnel peut-il principalement exercer cette autorité ?</li>
<li>Quels sont les principaux objectifs ou avantages qui justifient la création et l'utilisation d'une WBS (Work Breakdown Structure) dans le management d'un projet ?</li>
<li>Proposez une définition personnelle et concise de l'outil d'analyse SWOT. Précisez ensuite à quelle(s) étape(s) ou dans quel(s) processus de la Gestion de Projet IT cet outil peut être appliqué de manière pertinente, en justifiant brièvement son utilité dans ce contexte.</li>
<li>Quelle est la conséquence typique de l'application d'une solution de « Quick-Fix » à un problème initial, sans en traiter la cause profonde ? Parmi les outils de gestion de projet IT, quel est le moyen adapté pour corriger cette situation ?</li>
<li>En quoi l'utilisation des critères et de leur pondération diffère-t-elle fondamentalement entre une méthode de Vote Pondéré (VP) et une analyse par Matrice Multi-Critères (MMC) ?</li>
<li>Citez et décrivez brièvement deux situations ou besoins typiques dans la gestion de projet IT où la conception d'un logigramme (organigramme des processus) s'avère utile.</li>
<li>Comment calcule-t-on ou évalue-t-on le niveau de criticité d'un risque identifié ? Quel est l'apport spécifique d'un RBS (Risk Breakdown Structure) dans cette démarche de management des risques ?</li>
<li>En quoi la capitalisation des données et des retours d'expérience contribue-t-elle à l'efficacité de la phase de maîtrise des risques au sein d'un projet ?</li></ol>''')}
{METHODE([
 "Q1 : dessine des boîtes reliées par des flèches : comprendre → chercher → choisir → réaliser → apprendre. Place chaque outil dans la bonne boîte (schéma E0).",
 "Q2 et Q6 : deux mots-clés à opposer : <b>symptôme</b> et <b>cause</b>. E5, B4.",
 "Q3 : compare le pouvoir du chef de projet dans les 5 structures, puis dis <b>sur qui</b> il l'exerce. E2.",
 "Q4 : liste ce que la WBS permet de faire (oublis, coûts, planning, responsables…) + une limite. E6, B5.",
 "Q5 : définition avec tes mots (interne / externe), puis 2-3 moments du projet. E8, B4.",
 "Q7 : compare critères, pondération, notes et rôle dans un tableau. E4.",
 "Q8 : pense à « analyser l'existant » et « concevoir le nouveau flux ». E8.",
 "Q9 : deux formules (CA2) + ce que l'arbre RBS apporte à l'identification. B6.",
 "Q10 : suis la flèche de retour du schéma de la maîtrise des risques. B6."])}
{REFS(("Y1", "corrigé Q1-Q2"), ("Y2", "Q3-Q4"), ("Y2B", "Q5-Q6"), ("Y3", "Q7-Q10"))}
""")

add("YS2", Y, "Sujet 2025-26 · Exercice TeamTrack (race condition)", f"""
{SUJET("Exercice applicatif : Analyse et Choix d'Architecture — Projet « TeamTrack »", '''
<p><b>Cadre du projet :</b> vous êtes le développeur principal de « TeamTrack », une application web de gestion de tâches d'équipe. Un bug critique a été identifié : lorsque deux membres modifient simultanément la même tâche, les changements du second écrasent systématiquement et silencieusement ceux du premier. La cause technique est confirmée : l'application repose sur une opération UPDATE basique en base de données qui ne vérifie pas l'état préalable des données avant l'écriture.</p>
<p><b>Mission globale :</b> évaluer différentes solutions techniques pour résoudre ce conflit d'écriture (« race condition »).</p>
<p><b>ÉTAPE 1 — Mission 1 :</b> parmi les dix approches techniques listées, toutes ne se valent pas. Distinguez les solutions robustes de celles qui sont inefficaces, incomplètes ou qui créeraient de nouveaux dysfonctionnements. <i>(Les 10 solutions sont les mêmes qu'en 2026-27 : voir la liste de XS2.)</i></p>
<p><b>ÉTAPE 2 :</b> vote pondéré, notes 1 à 5. TOTAL = (Résolution ×5) + (Exp. utilisateur ×4) + (Simplicité dev ×3) + (Performance ×2).</p>
<p><b>ÉTAPE 3 — A. Orientation stratégique :</b> TaskSync est une application légère utilisée par une petite équipe. L'objectif est de fournir un outil fiable et simple. Le budget développement est serré et le temps imparti pour cette correction est de deux semaines. La priorité est de garantir l'intégrité des données (ne plus perdre de modifications) tout en conservant une interface réactive et simple. La solution doit être maintenable par un seul développeur.<br>
<b>Mission 3 :</b> sur la base de ce paragraphe, extrayez 4 critères d'évaluation pertinents et attribuez-leur une pondération (total = 100 %) qui reflète ces priorités. <b>B.</b> Analyse comparative pour la notation (1 à 10).</p>
<p><b>ÉTAPE 4 :</b> logigramme du flux de synchronisation optimiste (succès / conflit).</p>''')}
{METHODE([
 "Étape 1 : attention, la consigne change de mots : « robustes » / « inefficaces ou incomplètes » / « nouveaux dysfonctionnements ». Les 3 catégories restent les mêmes idées (E5).",
 "Étapes 2 et 3 : même méthode que XS3 à XS6 ; souligne dans le paragraphe TaskSync les mots « priorité », « serré », « deux semaines », « un seul développeur ».",
 "Compare les deux paragraphes (TaskSync / FlowTask) : si les priorités sont les mêmes, l'ordre de tes poids doit être le même.",
 "Étape 4 : mêmes règles qu'en XS7 (E8)."])}
{REFS(("X4", "corrigé tri"), ("X5", "VP"), ("X6", "MMC"), ("X7", "logigramme"))}
""")

add("Y1", Y, "Le sujet 2025-26 · Q1 séquence des outils · Q2 5 Pourquoi", f"""
<p class="sm muted">Examen surveillé, semestre 2025-2026 · Gestion de Projet IT · 2 h · SDDI 5 · Mbida Mohamed · <b>documents autorisés</b> · 7 pages (photos : <i>GestionProjetIT/Examens/</i>). Corrigé rédigé à partir des supports du prof (pas un corrigé officiel).</p>
{T(["Partie", "Contenu", "Où est le corrigé"], [
 ["10 questions de compréhension", "Différentes de 2026-27, mais mêmes notions (outils, structures, WBS, SWOT, quick-fix, VP / MMC, logigramme, risques, capitalisation)", "<b>Y1-Y3</b> (ici)"],
 ["Exercice « TeamTrack » (race condition)", "<b>Identique</b> à FlowTask 2026-27 : mêmes 10 solutions, VP ×5 ×4 ×3 ×2, paragraphe « TaskSync » (2 semaines, 1 développeur), logigramme du verrouillage optimiste", "<b>X4-X7</b> : remplacer FlowTask par TeamTrack"]], [26, 50, 24])}
{Q(1, "Schéma de la séquence logique des principaux outils de GDP informatique")}
<div class="flow"><div class="st"><b>QQOQCP</b>cadrer le problème</div><div class="ar">→</div><div class="st"><b>5 Pourquoi</b>cause racine</div><div class="ar">→</div><div class="st"><b>Brainstorming</b>générer des solutions</div><div class="ar">→</div><div class="st"><b>Vote pondéré</b>pré-classer</div><div class="ar">→</div><div class="st"><b>MMC</b>décider</div></div>
<div class="flow"><div class="st"><b>SWOT</b>valider la solution / le contexte</div><div class="ar">→</div><div class="st"><b>WBS + plan d'action</b>découper, planifier</div><div class="ar">→</div><div class="st"><b>Risques</b>RBS, criticité</div><div class="ar">→</div><div class="st"><b>Logigramme</b>modéliser le flux</div><div class="ar">→</div><div class="st"><b>Capitalisation</b>retour d'expérience</div></div>
{RA("Comprendre → chercher → choisir → réaliser en maîtrisant les risques → capitaliser.", [
 "<b>Comprendre</b> le problème : QQOQCP, 5 Pourquoi. <b>Chercher</b> des solutions : brainstorming.",
 "<b>Choisir</b> : VP pour filtrer vite, MMC pour décider objectivement, SWOT pour vérifier forces / risques de la solution.",
 "<b>Réaliser</b> : WBS, plan d'action, logigramme, en <b>maîtrisant les risques</b> ; puis <b>capitaliser</b>.",
 "C'est la chaîne de décision du cours 4 (B4), complétée par les outils de cadrage et de risques."])}
{Q(2, "À quel besoin répond l'outil des 5 Pourquoi (5PQ) dans une analyse de problème ?")}
{RA("Trouver la cause racine d'un problème au lieu de traiter son symptôme.", [
 "Méthode Toyota : partir d'un problème <b>précis et mesurable</b>, poser « Pourquoi ? » de façon <b>factuelle</b> (≈ 5 fois) jusqu'à la cause profonde.",
 "<b>Valider</b> : « si on la supprime, le problème disparaît-il ? »",
 "Exemple TeamTrack : écrasement des données ← deux UPDATE simultanés ← l'UPDATE ne vérifie pas l'état préalable ← aucune gestion de la concurrence prévue.",
 "→ cause racine : <b>pas de contrôle de version</b>. Sans ça, on choisit un quick-fix (correctif rapide, Q6)."])}
""")

add("Y2", Y, "Q3 structure · Q4 WBS", f"""
{Q(3, "Structure où le chef de projet a l'autorité la plus forte ; sur qui ?")}
{RA("La structure par projets ; il commande l'équipe projet dédiée et les ressources du projet.", [
 "Structure <b>par projets</b> (organisation « projet pur ») : une équipe est <b>dédiée</b> au projet, avec ses propres ressources.",
 "Le chef de projet y a l'autorité <b>hiérarchique et décisionnelle</b> la plus forte (contre : facilitateur = aucune, coordonnateur = négocier, matricielle = partagée).",
 "<b>Sur qui</b> : les <b>membres de l'équipe projet affectés à plein temps</b> (développeurs, testeurs, analystes).",
 "Et sur les <b>ressources du projet</b> (budget, planning, sous-traitants du projet), pas sur les services permanents de l'entreprise."])}
{Q(4, "Objectifs / avantages d'une WBS")}
{RA("La WBS découpe tout le travail en arbre (projet → lots → tâches mesurables) : ne rien oublier, estimer, planifier, affecter, suivre.")}
{OL(["<b>Ne rien oublier</b> (périmètre complet).", "Base pour <b>estimer</b> durées et <b>budget</b>, contrôler les coûts.", "Base du <b>planning</b> (PERT, Gantt).",
 "<b>Affecter un responsable</b> à chaque tâche.", "Repérer les activités <b>critiques</b> et décider <b>faire ou sous-traiter</b>.", "<b>Suivre</b> l'avancement et communiquer."])}
<p class="sm"><b>Limite</b> : décomposition <b>statique</b>, sans le temps.</p>
""")

add("Y2B", Y, "Q5 SWOT · Q6 quick-fix (suite)", f"""
{Q(5, "Définition personnelle du SWOT · étape(s) de la GDP IT où l'appliquer")}
{RA("Le SWOT croise forces / faiblesses internes et opportunités / menaces externes pour décider en connaissance de cause.", [
 "<b>Définition</b> : grille de <b>diagnostic stratégique</b> qui croise les <b>forces</b> et <b>faiblesses</b> internes d'un projet ou d'une solution avec les <b>opportunités</b> et <b>menaces</b> de son environnement.",
 "<b>Où (1)</b> : <b>avant-projet / étude d'opportunité</b> : faut-il lancer le projet ?",
 "<b>Où (2)</b> : <b>choix de la solution</b>, après la MMC : vérifier que la solution retenue (ex. verrouillage optimiste) n'a pas de faiblesse ou de menace bloquante.",
 "<b>Où (3)</b> : <b>identification des risques</b> : les faiblesses et menaces deviennent des risques à mettre dans la RBS (arbre des risques)."])}
{Q(6, "Conséquence d'un « quick-fix » · outil adapté pour corriger")}
{RA("Le problème revient ; l'outil adapté est le 5 Pourquoi (cause racine), puis brainstorming → VP → MMC.", [
 "Le quick-fix (correctif rapide) traite le <b>symptôme</b>, pas la cause : le problème <b>revient</b>, souvent sous une autre forme.",
 "On accumule des correctifs, de la dette technique et des coûts.",
 "Parfois il <b>masque</b> le problème (ex. désactiver le bouton : le double clic disparaît mais l'écrasement entre deux utilisateurs continue).",
 "<b>Moyen adapté</b> : l'analyse des <b>5 Pourquoi</b> pour remonter à la <b>cause racine</b>, puis brainstorming → VP → MMC pour choisir une solution qui supprime cette cause."])}
{KEY("Quick-fix = symptôme traité, problème qui revient. Remède : 5 Pourquoi → cause racine → VP → MMC.")}
""")

add("Y3", Y, "Q7 VP / MMC · Q8 logigramme · Q9 RBS · Q10 capitalisation", f"""
{Q(7, "Critères et pondération : vote pondéré vs matrice multicritère")}
{RA("VP : coefficients (×5, ×4…) sur des axes généraux, pour pré-sélectionner · MMC : % (total 100 %) tirés du contexte, pour décider.")}
{T(["", "Vote pondéré (VP)", "Matrice multicritère (MMC)"], [
 ["Critères", "Axes généraux de comparaison, souvent <b>fixés à l'avance</b> (résolution, UX, simplicité, performance)", "<b>Extraits du contexte</b> du projet (budget, délai, priorité) et justifiés"],
 ["Pondération", "<b>Coefficients multiplicateurs</b> (×5, ×4…)", "<b>Pourcentages</b> dont la somme = <b>100 %</b>"],
 ["Notes", "Appréciation globale du groupe, 1 à 5", "Analyse détaillée par critère, 1 à 10"],
 ["Rôle", "<b>Pré-sélection</b> rapide et participative", "<b>Décision finale</b> objective et traçable"]], [16, 42, 42])}
{Q(8, "Deux situations où un logigramme est utile")}
{RA("(1) Analyser un processus existant · (2) concevoir et communiquer le nouveau flux.", [
 "<b>Analyser</b> pour trouver où le processus casse (ex. flux d'enregistrement de TeamTrack sans contrôle de version).",
 "<b>Concevoir et communiquer</b> le nouveau flux à l'équipe avant de coder (ex. flux du verrouillage optimiste, chemins succès / conflit, X7).",
 "Aussi : documenter une procédure (gestion des incidents, validation des livrables) ou le processus de gestion des risques."])}
{Q(9, "Calcul de la criticité d'un risque · apport de la RBS")}
{RA("Criticité = (Ic + Id + Iq) × Probabilité ; la RBS rend l'identification des risques exhaustive.", [
 "<b>Gravité = Ic + Id + Iq</b> (impacts coût, délai, qualité, notés 1 à 5) ; <b>Criticité = Gravité × Probabilité</b>, placée dans la matrice N1 (acceptable) à N4 (inacceptable).",
 "Ex. perte de données : (2 + 2 + 5) × 4 = <b>36</b>.",
 "<b>RBS</b> (Risk Breakdown Structure) : arborescence des risques par <b>catégories</b> (techniques, organisationnels, humains, environnementaux).",
 "Elle rend l'identification <b>exhaustive</b> (on parcourt chaque branche), <b>structure</b> l'évaluation et l'attribution des responsables, et sert de <b>check-list</b> réutilisable."])}
{Q(10, "Capitalisation et efficacité de la maîtrise des risques")}
{RA("Les retours d'expérience alimentent le référentiel : les risques deviennent connus dès le projet suivant.", [
 "On capitalise : risques survenus, actions efficaces ou non, coûts réels → <b>référentiel / check-list</b>.",
 "Les probabilités et impacts sont <b>mieux estimés</b> ; les <b>parades et plans de secours</b> déjà testés sont réutilisés.",
 "Résultat : moins de surprises, réaction plus rapide, coûts réduits (schéma de la maîtrise, X3)."])}
""")

# =================================================================== L lexique — définitions clés (A → Z)
L = "L · Lexique — définitions clés"
add("L1", L, "Projet · organisation · décision (3 piliers → Matrice)", GLOSS([
 ("3 piliers", "<b>Technique</b> (exigences, qualité) · <b>fonctionnel</b> (gestion, administration) · <b>financier</b> (fonds alloués et gérés)."),
 ("Benchmarking", "Comparaison structurée d'options ou de concurrents ; la MMC est appelée « grille de benchmarking »."),
 ("Brainstorming", "Génération d'idées en groupe <b>sans jugement immédiat</b> ; quantité &gt; qualité ; le facilitateur note tout."),
 ("Chef de projet", "Responsable de la gestion du projet : diriger, communiquer, négocier, résoudre des problèmes."),
 ("Critère / pondération", "<b>Critère</b> = axe de comparaison (coût, fiabilité…) · <b>pondération</b> = importance relative (coefficient ou %)."),
 ("Cycle de vie", "Ensemble des <b>phases</b> du projet, chacune close par des <b>livrables</b> approuvés avant la suivante."),
 ("Efficacité / efficience", "<b>Efficacité</b> = atteindre l'objectif · <b>efficience</b> = l'atteindre avec le minimum de ressources."),
 ("Facilitateur", "Anime sans autorité : maintient communication et motivation, fait respecter les règles, reste neutre."),
 ("Gestion de projet", "Application de connaissances, outils et techniques aux activités du projet pour <b>rencontrer ou dépasser les attentes</b> des parties prenantes."),
 ("Jalon", "Point de contrôle daté marquant la fin d'une phase ou la remise d'un livrable."),
 ("Livrable", "Résultat tangible et vérifiable produit par une phase ou une tâche."),
 ("Logigramme", "Schéma d'un flux : <b>ovale</b> début / fin, <b>rectangle</b> action, <b>losange</b> décision ; chemins succès / échec."),
 ("Matrice multicritère", "Outil de <b>décision</b> : options notées par critère, <b>Σ note × poids (%)</b> → meilleure option."),
]))

add("L1B", L, "Projet · organisation · décision (Parties → WBS) (suite)", GLOSS([
 ("Parties prenantes", "Personnes ou organisations concernées : chef de projet, client, organisme en charge, sponsor, fournisseurs, usagers…"),
 ("Plan d'action", "Actions <b>ordonnées dans le temps</b> avec responsables, ressources, risques et mesures de succès."),
 ("PMBOK", "Référentiel du PMI : 9 domaines (intégration, contenu, délais, coûts, qualité, RH, communication, risques, approvisionnements)."),
 ("Projet", "Effort <b>temporaire</b> pour un résultat <b>unique</b>, objectif spécifique, échéancier et budget ; réussi si délai, coût et performance sont tenus."),
 ("QQOQCP", "Qui, Quoi, Où, Quand, Comment, Combien, Pourquoi : cadrer un problème de façon complète."),
 ("Sponsor", "Personne ou cellule qui assure les <b>ressources financières</b> du projet."),
 ("Structure coordonnateur", "Chef de projet rattaché à la direction générale : <b>autorité pour négocier</b> avec les services."),
 ("Structure facilitateur", "Chef de projet <b>sans autorité</b> ; maintient communication et motivation."),
 ("Structure matricielle", "Double rattachement (métier + projet) ; autorité partagée, conflits de priorités possibles."),
 ("Structure par projets", "Équipe dédiée sous l'<b>autorité forte</b> du chef de projet."),
 ("SWOT", "Forces / Faiblesses (<b>interne</b>) × Opportunités / Menaces (<b>externe</b>) : diagnostic stratégique."),
 ("Vote pondéré", "Priorisation : points ou notes × coefficients attribués aux options, totalisés pour classer."),
 ("WBS", "Décomposition <b>arborescente et statique</b> de tout le travail en lots et tâches mesurables ; sans le temps."),
]))

add("L2", L, "Analyse de problème · risques (5 Pourquoi → Karpman)", GLOSS([
 ("5 Pourquoi", "Analyse causale itérative (Toyota) : enchaîner les « Pourquoi ? » factuels jusqu'à la <b>cause racine</b>."),
 ("5 forces de Porter", "Analyse externe : concurrents, nouveaux entrants, substituts, pouvoir des clients, pouvoir des fournisseurs."),
 ("Action curative", "Réduit l'<b>impact</b> (coût, délai, performance) si le risque survient."),
 ("Action préventive", "Réduit la <b>probabilité</b> d'occurrence du risque."),
 ("Analyse transactionnelle", "Théorie d'E. Berne : états du moi <b>Parent, Adulte, Enfant</b> et transactions entre personnes."),
 ("Capitalisation", "Enregistrer leçons, risques réels et parades pour <b>alimenter le référentiel</b> des projets suivants."),
 ("Cause racine", "Cause qui, une fois supprimée, <b>fait disparaître le problème</b> ; ≠ symptôme."),
 ("Chaîne de valeur", "Activités qui ajoutent de la valeur à chaque étape (M. Porter) ; outil de diagnostic interne."),
 ("Criticité", "<b>Gravité × Probabilité</b> ; classe le risque N1 acceptable → N4 inacceptable."),
 ("Gravité", "<b>Impact coût + Impact délai + Impact qualité</b> (Ic + Id + Iq)."),
 ("Idempotence", "Rejouer la même requête produit le <b>même résultat</b> (pas de double paiement)."),
 ("Impact / probabilité", "<b>Impact</b> = conséquences si le risque survient · <b>probabilité</b> = chance qu'il survienne."),
 ("Karpman (triangle)", "Rôles dramatiques <b>Persécuteur, Sauveur, Victime</b> ; on en sort par l'état Adulte (assertif, soutien, responsable)."),
]))

add("L2B", L, "Analyse de problème · risques (Matrice → Verrou) (suite)", GLOSS([
 ("Matrice de criticité", "Grille probabilité × impact en 4 zones : risques acceptables, projet, entreprise, inacceptables."),
 ("MVP", "Minimum Viable Product : première version minimale ; ses choix techniques doivent être <b>revus</b> avec la croissance."),
 ("PESTEL", "Facteurs externes : Politique, Économique, Social, Technologique, Environnemental, Légal."),
 ("Plan de secours", "Mesures prêtes à appliquer si un risque grave se réalise."),
 ("Quick-fix", "Solution rapide qui traite le <b>symptôme</b> ; le problème revient."),
 ("Race condition", "Deux écritures concurrentes sur la même donnée : la dernière <b>écrase</b> l'autre (lost update)."),
 ("RBS", "Risk Breakdown Structure : arborescence des risques par catégories (techniques, organisationnels, humains, environnementaux)."),
 ("Risque", "Événement incertain qui, s'il survient, affecte coût, délai ou qualité du projet."),
 ("Risque résiduel", "Risque qui subsiste après les actions d'élimination et de réduction ; accepté ou transféré."),
 ("Transfert", "Confier le risque à un tiers : assurance, client, interne, SJ/SF."),
 ("Verrouillage optimiste", "Champ <b>version</b> : la mise à jour n'est acceptée que si la version n'a pas changé ; sinon conflit signalé."),
 ("Verrouillage pessimiste", "La donnée est <b>verrouillée</b> dès qu'un utilisateur l'édite ; empêche le conflit mais bloque les autres."),
]))

add("L3", L, "Mots techniques des exercices (API → Latence)", GLOSS([
 ("API", "« Porte d'entrée » d'un logiciel qu'un autre programme appelle pour demander ou envoyer des données."),
 ("Architecture", "Organisation générale des composants d'une application (serveur, base, cache, interface) et de leurs échanges."),
 ("Base de données (BDD)", "Endroit où l'application range ses informations de façon durable (tables, lignes)."),
 ("Cache", "Copie rapide de données souvent lues, pour répondre plus vite ; risque : la copie peut être <b>périmée</b>."),
 ("Cache distribué", "Cache partagé entre plusieurs serveurs et synchronisé (ex. Redis Cluster)."),
 ("Canary (déploiement)", "Mettre la nouvelle version d'abord pour une petite partie des utilisateurs, puis pour tous si tout va bien."),
 ("Concurrence (accès)", "Plusieurs utilisateurs ou programmes agissent <b>en même temps</b> sur la même donnée."),
 ("File d'attente", "Les demandes sont rangées et traitées <b>une par une</b>, dans l'ordre d'arrivée."),
 ("Horodatage", "Enregistrer la date et l'heure d'une action (ex. « modifié le 05/12 à 10 h 03 »)."),
 ("Intégrité des données", "Les données restent <b>justes, complètes et cohérentes</b> : rien n'est perdu ni écrasé par erreur."),
 ("Journalisation (log)", "Garder l'<b>historique</b> de toutes les modifications (qui, quoi, quand)."),
 ("Latence", "Temps d'attente entre une action et la réponse du système."),
]))

add("L3B", L, "Mots techniques des exercices (Maintenabilité → W) (suite)", GLOSS([
 ("Maintenabilité", "Facilité à corriger et faire évoluer le logiciel plus tard (ici par un seul développeur)."),
 ("Merge (fusion)", "Combiner deux versions modifiées d'une même donnée en une seule."),
 ("Monitoring", "Surveillance en continu du système (erreurs, temps de réponse, disponibilité)."),
 ("Performance", "Rapidité et efficacité du système (temps de réponse, charge supportée)."),
 ("Recette", "Vérification finale par les utilisateurs que le logiciel fait bien ce qui est demandé."),
 ("Retry (nouvel essai)", "Renvoyer automatiquement une requête qui n'a pas reçu de réponse à temps."),
 ("Scalabilité", "Capacité à supporter <b>plus d'utilisateurs</b> sans devenir lent ni bloquer."),
 ("Timeout", "Délai au-delà duquel on abandonne l'attente d'une réponse (ou on libère un verrou)."),
 ("TTL", "Time To Live : durée pendant laquelle une donnée en cache est considérée valable (ex. 5 min)."),
 ("UPDATE", "Commande qui modifie une ligne en base ; « simple UPDATE » = sans vérifier si quelqu'un l'a changée avant."),
 ("UX (expérience utilisateur)", "Ressenti de l'utilisateur : simple, rapide, clair, sans perte ni blocage."),
 ("Verrou (lock)", "Marque qui réserve une donnée à un utilisateur pour empêcher les autres de la modifier en même temps."),
 ("Version (n° de)", "Compteur augmenté à chaque modification (v5 → v6) ; permet de savoir si la donnée a changé."),
 ("WebSocket", "Connexion ouverte en permanence qui permet au serveur d'envoyer des mises à jour en temps réel."),
]))


# =================================================================== B cours condensé
add("B0", "B · Cours condensé", "Résumé B · les 6 fiches du cours en une page", f"""
{FLOW([("B1 Projet", "définition, 3 piliers, parties prenantes"), ("B2 Organisation", "5 structures, PMBOK, compétences"),
       ("B3 Outils", "brainstorming, VP, MMC"), ("B4 Analyse", "SWOT, 5 Pourquoi, chaîne de décision"),
       ("B5 Conception", "WBS, plan d'action, QQOQCP, logigramme"), ("B6 Risques", "RBS, gravité, criticité, maîtrise")], dark=(5,), per_row=3)}
{SVG_RBS}
{RESUME([
 "<b>Projet</b> = temporaire + unique + objectif + délai + budget ; succès = délai + coût + performance.",
 "<b>3 piliers</b> : technique · fonctionnel · financier. <b>Sponsor</b> = celui qui finance.",
 "<b>Structures</b> : fonctionnelle · facilitateur (aucune autorité) · coordonnateur (négocie) · matricielle (partagée) · par projets (forte).",
 "<b>Brainstorming</b> (pas de jugement, quantité &gt; qualité) → <b>VP</b> (prioriser) → <b>MMC</b> (décider).",
 "<b>SWOT</b> : S / W = interne, O / T = externe. <b>5 Pourquoi</b> : problème mesurable, faits, pas de coupable, valider la cause.",
 "<b>WBS</b> = arbre statique (sans temps) ; <b>plan d'action</b> = délai, ressources, risques, mesures de succès.",
 "<b>Risques</b> : identifier (RBS) → évaluer (G, C) → gérer → piloter → capitaliser."])}
{PIEGES(["Facilitateur ≠ coordonnateur : le facilitateur n'a AUCUNE autorité.", "La RBS a 4 familles : techniques, organisationnels, humains, environnementaux.", "Quick-fix = symptôme traité, problème qui revient."])}
{REFS(("B6", "risques"), ("CA2", "calcul criticité"), ("M1", "mémo"))}
""")

add("B1", "B · Cours condensé", "Projet · gestion de projet · 3 piliers · parties prenantes", f"""
{H("Définitions du cours")}
{UL(["<b>Projet</b> : effort complexe pour atteindre un <b>objectif spécifique</b>, avec un <b>échéancier</b> et un <b>budget</b>, qui franchit des frontières organisationnelles, <b>unique</b> et en général non répétitif.",
 "Entreprise <b>temporaire</b> (date de début et de fin) décidée pour produire un résultat <b>unique</b> (produit ou service distinctif).",
 "Fin du projet : objectifs atteints <b>dans les délais</b>, <b>aux coûts annoncés</b>, <b>au niveau de performance attendu</b>, en utilisant les ressources de façon <b>efficace et efficiente</b>.",
 "<b>Gestion de projet</b> : application des connaissances, expertises, outils et techniques aux activités du projet pour <b>rencontrer ou dépasser les attentes des parties prenantes</b>, en particulier du client."])}
{T(["3 piliers d'un projet", "Couvre"], [["<b>Technique</b>", "Exigences techniques et de qualité"], ["<b>Fonctionnel</b>", "Gestion et administration générale du projet"], ["<b>Financier</b>", "Attribution des fonds par la direction et gestion des fonds par le responsable"]], [24, 76])}
{T(["Partie prenante", "Rôle"], [["<b>Chef de projet</b>", "Responsable de la gestion du projet"], ["<b>Client(s)</b>", "Utilisera le résultat du projet"], ["<b>Organisme en charge</b>", "Entreprise dont le personnel exécute le projet"],
 ["<b>Sponsor (garant)</b>", "Assure les ressources financières (argent ou appui)"], ["Internes / externes", "Bureau de projet, usagers · partenaires, fournisseurs, sous-traitants, gouvernement, groupes de pression"]], [24, 76])}
{H("Cycle de vie")}
{UL(["Le projet est <b>décomposé en phases</b> ; l'ensemble des phases = <b>cycle de vie</b>.", "Chaque phase se termine par un ou plusieurs <b>livrables</b>, généralement <b>approuvés avant</b> la phase suivante.",
 "Ex. WBS du cours : Analyse → Conception → Réalisation → Livraison → Maintenance."])}
{KEY("Projet = temporaire + unique + objectif + délai + budget. Succès = délai + coût + performance.")}
""")

add("B2", "B · Cours condensé", "Structures organisationnelles · compétences · PMBOK", f"""
{T(["Structure", "Autorité du chef de projet", "Caractéristique"], [
 ["<b>Fonctionnelle</b>", "Très faible", "Organisation par métiers / services ; le projet passe d'un service à l'autre"],
 ["<b>Facilitateur</b>", "<b>Aucune</b> sur les intervenants", "S'assure que la <b>communication et la motivation</b> sont maintenues"],
 ["<b>Coordonnateur</b>", "Moyenne", "Relève de la <b>direction générale</b> → autorité pour <b>négocier</b> avec les responsables de service"],
 ["<b>Matricielle</b>", "Partagée", "Double rattachement : chef de service (métier) + chef de projet (projet) → conflits de priorités possibles"],
 ["<b>Par projets</b>", "<b>Forte</b>", "Équipe dédiée, ressources propres sous l'autorité du chef de projet"]], [20, 24, 56])}
{H("PMBOK (PMI) : 9 domaines de connaissances")}
{T(["Domaine", "Objectif"], [["Intégration", "Coordonner planification, exécution et contrôle du changement ; équilibre durée / coût / qualité"],
 ["Contenu", "Produire ce qu'il faut et contrôler les changements de portée"], ["Délais", "Respecter l'échéancier"], ["Coûts", "Respecter le budget"], ["Qualité", "Répondre aux besoins"],
 ["Ressources humaines", "Leadership, travail d'équipe"], ["Communication", "Diffuser une information pertinente"], ["Risques", "Prévoir, déceler, contrôler"], ["Approvisionnements", "Obtenir produits / services au meilleur prix et délai"]], [24, 76])}
{H("Compétences clés du chef de projet (cours)")}
{T(["Compétence", "Contenu"], [["<b>Diriger</b>", "orientations, fédérer, motiver"], ["<b>Communiquer</b>", "écrit / oral, interne / externe, formel / informel, vertical / horizontal, conduite de réunion"],
 ["<b>Négocier</b>", "contenu, coûts, délais, contrats, personnel, ressources"], ["<b>Résoudre des problèmes</b>", "causes, symptômes, effets"]], [26, 74])}
<p class="sm">« La bonne solution peut ne pas être la bonne si elle est prise trop tôt ou trop tard. »</p>
""")

add("B3", "B · Cours condensé", "Outils initiaux : brainstorming · VP · MMC", f"""
{PR("BRAINSTORMING — générer des idées en groupe", [("Définition", "Génération d'idées en groupe, <b>sans jugement immédiat</b>"), ("Quand", "Phases initiales : idée, conception, résolution de problème bloquant"),
 ("Étapes", "(1) définir le problème · (2) fixer les règles : liberté, pas de jugement, <b>quantité &gt; qualité</b> · (3) idéation : le <b>facilitateur note tout</b> · (4) regrouper, évaluer, affiner"), ("Avantages", "Créativité collective, beaucoup d'idées vite, innovation")])}
{PR("VOTE PONDÉRÉ (VP) — prioriser", [("Définition", "Chaque participant attribue des <b>points / poids</b> aux options selon leur importance"), ("Quand", "<b>Après le brainstorming</b> : prioriser fonctionnalités, technologies, solutions"),
 ("Étapes", "(1) lister les options · (2) distribuer les points (ex. 5, 10 ou 20 points par personne) · (3) totaliser · (4) discuter des mieux classées"), ("Variante examen", "Notes 1-5 par critère × coefficient (ex. ×5, ×4, ×3, ×2), puis somme"), ("Avantages", "Rapide, implique toute l'équipe, consensus, gère les conflits")])}
{PR("MATRICE MULTICRITÈRE (MMC, grille de benchmarking) — décider", [("Définition", "Comparer des options selon <b>plusieurs critères pondérés</b> ; score total pondéré"),
 ("Étapes", "(1) options · (2) critères (coût, performance, maintenance, support…) · (3) <b>poids</b> (ex. 40/30/20/10 %) · (4) noter chaque option (1-5 ou 1-10) · (5) <b>Σ note × poids</b>"),
 ("Exemple cours", "E-commerce (paniers abandonnés), poids Perf. 30 · Maint. 25 · Coût 20 · Scal. 25 %"),
 ("Calcul", "Cache 10 min : 8×0,30 + 7×0,25 + 9×0,20 + 6×0,25 = <b>7,45</b><br>Appels parallèles : 9×0,30 + 6×0,25 + 7×0,20 + 8×0,25 = <b>7,60</b> (support : 7,65) → détail en <b>CA3-CA5</b>"), ("Avantages", "Structurée, multi-dimensionnelle, décision objective et justifiable")])}
{T(["", "Vote pondéré", "Matrice multicritère"], [["Rôle", "Prioriser, pré-sélectionner", "Choisir objectivement"], ["Critères / poids", "Simples, donnés", "Issus de la stratégie, en %"], ["Notes", "1-5 (ou points)", "1-10 (ou 1-5)"], ["Place", "Après brainstorming", "Après le VP, avant la conception"]], [20, 40, 40])}
""")

add("B4", "B · Cours condensé", "Analyse SWOT · 5 Pourquoi · chaîne de décision", f"""
<div class="mq"><div class="m"><b class="l">S — Forces (interne)</b>Que faites-vous mieux ? Avantage concurrentiel, réputation, brevet, expérience</div><div class="s"><b class="l">W — Faiblesses (interne)</b>Manque de ressources, moyens financiers / humains, fidélité clients, communication</div>
<div><b class="l">O — Opportunités (externe)</b>Marché en progrès, besoins non satisfaits, partenariats, tendances, technologie</div><div class="w"><b class="l">T — Menaces (externe)</b>Concurrence, nouveaux entrants, juridique, technologie qui freine</div></div>
{UL(["Outil de <b>diagnostic stratégique</b> (interne : chaîne de valeur, benchmarking, culture ; externe : <b>PESTEL</b>, <b>5 forces de Porter</b>). Utilité : croiser interne et externe pour décider.",
 "<b>Limites</b> : termes flous, à ne pas utiliser seul, investissement élevé, frontière interne / externe pas toujours évidente, concurrents sous-estimés.",
 "<b>Conseils</b> : être réaliste, point de vue des clients et parties prenantes, refaire régulièrement, synthétiser."])}
{H("5 Pourquoi (Toyota, années 70) — trouver la cause racine")}
{OL(["<b>Problème précis et mesurable</b> (pas « l'appli est lente » mais « l'API /users dépasse 2 s entre 14 h et 16 h »).", "Constituer l'équipe (devs, ops, utilisateurs) ; <b>exclure la recherche de coupables</b>.",
 "Enchaîner les « Pourquoi ? » en restant <b>factuel</b>.", "<b>Valider</b> : « si on résout cette cause, le problème disparaît-il ? »", "<b>Documenter</b>."])}
<div class="calc">Ex. cours : 40 % d'abandon au paiement ← page lente ← API frais de port 8 s ← 5 fournisseurs interrogés séquentiellement ← architecture sans appels parallèles ← dev sous pression sans revue → CAUSE RACINE : pas de revue d'architecture pour les features critiques</div>
{H("La chaîne de décision du cours 4")}
<div class="flow"><div class="st"><b>5 Pourquoi</b>trouver la cause racine · 30-45 min</div><div class="ar">→</div><div class="st"><b>Brainstorming</b>générer des options · 20-30 min</div><div class="ar">→</div><div class="st"><b>Vote pondéré</b>prioriser · 15-20 min</div><div class="ar">→</div><div class="st"><b>MMC</b>choisir objectivement · 30-45 min</div><div class="ar">→</div><div class="st"><b>WBS / plan</b>réaliser</div></div>
{KEY("Quick-fix = traiter le symptôme (redémarrer, ajouter de la RAM) → le problème revient. Toujours traiter la cause racine.")}
""")

add("B5", "B · Cours condensé", "WBS · plan d'action · QQOQCP · logigramme", f"""
{H("WBS — Work Breakdown Structure (décomposition structurée des activités)")}
{UL(["Recense <b>toutes</b> les activités et les décompose en <b>arborescence</b> ; réalisée par le chef de projet.", "Permet d'identifier les activités critiques, d'élaborer le <b>budget</b> et contrôler les coûts, de choisir <b>faire ou sous-traiter</b>.",
 "Décomposition <b>statique</b> : ne tient pas compte du temps ni de l'ordonnancement.", "Décomposer jusqu'à des activités bien définies, entrées / résultats identifiés, <b>responsable précis</b> ; complète (elle conditionne le PERT et le budget), non ambiguë, résultat <b>mesurable</b>.",
 "Activités présentes dans tout projet : documents du cycle de vie, revues et inspections, construction d'outils, apprentissage."])}
<div class="calc">1.0 Gestion de projet (planification, coordination, suivi des risques)<br>2.0 Conception (analyse, impact, spécifications, validation, documentation)<br>3.0 Développement (environnement, implémentation, tests unitaires, revue de code)<br>4.0 Tests et qualité (intégration, charge, sécurité, recette) · 5.0 Déploiement (pré-prod, prod, monitoring) · 6.0 Formation et support</div>
{H("Plan d'action (format de l'atelier)")}
<p class="sm">Solution choisie → <b>délai estimé</b> (par semaines) · <b>ressources</b> (profils, % de temps) · <b>risques principaux + mitigation</b> · <b>mesures de succès</b> chiffrées (0 % d'erreur, &lt; 200 ms, disponibilité &gt; 99,9 %, satisfaction &gt; 4,5/5) · solution de transition.</p>
{H("QQOQCP — cadrer un problème")}
{T(["Question", "On cherche", "Question", "On cherche"], [["<b>Qui ?</b>", "acteurs, responsables, victimes", "<b>Quand ?</b>", "moment, fréquence, durée"], ["<b>Quoi ?</b>", "le problème, l'objet", "<b>Comment ?</b>", "mode opératoire, causes"],
 ["<b>Où ?</b>", "lieu, module, service", "<b>Combien ?</b>", "coûts, volumes, quantités"], ["<b>Pourquoi ?</b>", "enjeux, finalité", "", ""]], [14, 36, 14, 36])}
{H("Logigramme — formes standard")}
<p class="sm"><b>Ovale</b> = début / fin · <b>rectangle</b> = action / processus · <b>losange</b> = décision (OUI / NON) · flèches = enchaînement. Toujours montrer les <b>deux chemins</b> (succès / échec) et les boucles de reprise. Exemple corrigé : X7.</p>
""")

add("B6", "B · Cours condensé", "Gestion des risques : RBS · gravité · criticité · maîtrise", f"""
<p class="sm"><b>But</b> : maîtriser les principaux risques <b>depuis l'avant-projet jusqu'à la mise en production</b>. Enjeux : réputation, pénalités, pertes, échec — « les gérer plutôt que les subir ».</p>
{T(["Étape", "Contenu (cours)"], [
 ["<b>Identification</b>", "Brainstorming (risques nouveaux) + <b>référentiel / check-list</b> (risques connus) ; classement en <b>RBS</b>"],
 ["<b>Évaluation</b>", "<b>Gravité = Ic + Id + Iq</b> (impacts coût, délai, qualité) · <b>Criticité = Gravité × Probabilité</b> · matrice N1 acceptables, N2 projet, N3 entreprise, N4 inacceptables"],
 ["<b>Gestion</b>", "Acceptable ? sinon <b>éliminer</b> (provisions pour aléas) → sinon <b>réduire la probabilité</b> (actions préventives) → sinon <b>réduire l'impact</b> coûts / délais / performance (actions curatives) → risques résiduels"],
 ["<b>Pilotage / maîtrise</b>", "<b>Transfert</b> : assurance, SJ/SF, interne, client · <b>parade</b> · plan de <b>secours</b> + plan d'action de <b>prévention</b> · suivi : état (latent, actif), traitement (non traité, en réduction, maîtrisé), tendance (amélioration, dégradation)"],
 ["<b>Capitalisation</b>", "Retour vers le référentiel : risques connus pour les projets suivants"]], [20, 80])}
{H("RBS (Risk Breakdown Structure) — corrigé TD2 type")}
<div class="calc">RBS ├─ Techniques : défaillance matérielle, bugs, cyberattaques, incompatibilités, corruption de données<br>    ├─ Organisationnels : dépassement budget, délais non tenus, mauvaise coordination, objectifs flous<br>    ├─ Humains : erreurs de configuration, manque de formation, départ d'un développeur clé, conflits<br>    └─ Environnementaux : coupures électriques, incendie / inondation, panne du fournisseur / prestataire</div>
{T(["Calcul type", "Ic", "Id", "Iq", "Gravité", "P", "Criticité"], [["Départ du seul développeur", "3", "5", "3", "11", "2", "<b>22</b>"], ["Perte de données (race condition)", "2", "2", "5", "9", "4", "<b>36</b>"], ["Coupure électrique", "2", "3", "2", "7", "3", "<b>21</b>"]], [40, 8, 8, 8, 12, 8, 16], cls="t vt")}
{KEY("Gravité = Ic + Id + Iq. Criticité = Gravité × Probabilité. Ordre : éliminer → prévenir (P) → corriger (impact) → transférer / accepter → capitaliser.")}
""")

# =================================================================== C atelier corrigé du prof
C = "C · Atelier corrigé du prof"
add("C0", C, "Résumé C · l'atelier qui sert de modèle à l'examen", f"""
{FLOW([("5 Pourquoi", "de l'erreur visible à la cause racine"), ("Tri", "adéquates · acceptables · inadéquates"), ("Vote pondéré", "5 critères, notes 1-5"),
       ("MMC", "poids % tirés du contexte hôpital"), ("Décision", "+ plan d'action + WBS")], dark=(3,))}
{RESUME([
 "C'est l'atelier du cours 4 que le prof <b>recopie</b> pour son examen (comparaison en A1).",
 "Ici l'étape <b>5 Pourquoi</b> existe : elle peut revenir à l'examen. Entraîne-toi à écrire les 5 niveaux.",
 "Le tri se fait en 3 catégories, <b>avec un mot de justification</b> par solution.",
 "Le VP a 5 critères (F, UX, Cpx, Coût, Délai) : maximum = 5 × 19 = 95.",
 "Les poids de la MMC viennent du <b>contexte</b> : lis-le avant de noter.",
 "La décision est solide quand la même solution est 1re au VP <b>et</b> à la MMC.",
 "On termine par un <b>plan d'action</b> (délai, ressources, risques, mesures de succès, transition) et une <b>WBS</b>."])}
{PIEGES(["Proposer une solution « simple » qui cache le problème sans traiter la cause.", "Oublier la solution de transition (correctif immédiat en attendant)."])}
{REFS(("CS1", "sujet"), ("C1", "corrigé"), ("CA1", "calculs"))}
""")

add("CS1", C, "Sujet atelier · Rendez-vous médicaux (6 étapes)", f"""
{SUJET("Atelier du cours 4 · Pr Mbida · énoncé reconstitué à partir du corrigé du prof", '''
<p><b>Problème :</b> sur la plateforme de prise de rendez-vous médicaux, les patients voient des créneaux affichés comme disponibles qui sont en réalité <b>déjà réservés</b>. Les disponibilités sont servies depuis un cache.</p>
<p><b>Contexte :</b> système critique pour la santé (un rendez-vous erroné peut avoir un impact sur la santé) · médecins et patients doivent réserver rapidement · équipe compétente mais limitée · la santé prime sur le budget.</p>
<p><b>Étape 1 :</b> appliquez les <b>5 Pourquoi</b> et donnez la cause racine.</p>
<p><b>Étape 2 :</b> classez les 10 solutions en 3 catégories (adéquates · acceptables · inadéquates) : 1 invalidation du cache en temps réel · 2 WebSocket · 3 verrou temporaire 5 min · 4 base sans cache · 5 cache à 30 s · 6 notifications · 7 file d'attente avec confirmation · 8 ne rien changer · 9 double vérification côté client · 10 cache distribué avec synchronisation.</p>
<p><b>Étape 3 :</b> vote pondéré, notes 1 à 5 (5 = favorable : simple, peu cher, rapide) : VP = (Fiabilité ×5) + (UX ×5) + (Complexité ×3) + (Coût ×2) + (Délai ×4).</p>
<p><b>Étape 4 :</b> matrice multicritère : critères Précision · Performance · Maintenabilité · Coût · Délai ; attribuez les poids (%) selon le contexte et justifiez ; notes /10.</p>
<p><b>Étape 5 :</b> décision finale + plan d'action (délai, ressources, risques et mitigation, mesures de succès, solution de transition).</p>
<p><b>Étape 6 :</b> WBS de la solution retenue (ID, tâche, responsable, durée, prérequis).</p>''')
 + BLANK(["1 Invalidation", "2 WebSocket", "3 Verrou", "4 Sans cache", "5 Cache 30 s", "6 Notifications", "7 File d'attente", "8 Rien", "9 Double vérif", "10 Cache distribué"],
         [("F ×5", ""), ("UX ×5", ""), ("Cpx ×3", ""), ("Coût ×2", ""), ("Délai ×4", ""), ("VP /95", ""), ("MMC /10", "")], [23, 11, 11, 11, 11, 11, 11, 11])}
{METHODE([
 "Étape 1 : chaque « Pourquoi ? » répond au précédent par un <b>fait</b> : d'où viennent les données ? pourquoi fausses ? quel choix technique ? pourquoi ce choix ?",
 "Étape 2 : pour chaque solution : traite-t-elle la cause ? cache-t-elle le problème ? est-elle acceptable pour un hôpital ?",
 "Étape 4 : classe les 5 critères selon le contexte (santé d'abord, rapidité, équipe limitée, budget secondaire), puis donne des % décroissants (total 100 %).",
 "Étape 5 : la solution 1re dans les deux méthodes est la plus solide. Ajoute une transition."])}
{REFS(("C1", "corrigé 1-2"), ("C2", "VP / MMC"), ("C3", "décision, WBS"))}
""")

add("C1", "C · Atelier corrigé du prof", "Rendez-vous médicaux — 5 Pourquoi et tri des solutions", f"""
<p class="sm"><b>Problème</b> : les patients voient des créneaux disponibles qui sont en réalité <b>déjà réservés</b>.</p>
{T(["Pourquoi ?", "Réponse (corrigé du prof)"], [["1", "Le cache des disponibilités n'est pas actualisé en temps réel"], ["2", "L'invalidation ne se fait que toutes les 5 minutes"], ["3", "L'architecture utilise un cache TTL simple"],
 ["4", "Choisi pour sa simplicité lors du MVP"], ["5", "Pas de remontée utilisateur + priorité aux nouvelles features"], ["<b>Cause racine</b>", "<b>Choix d'architecture MVP non révisé avec la croissance de l'application</b>"]], [16, 84])}
{T(["Catégorie (prof)", "Solutions"], [["<b>Adéquates</b>", "1 invalidation du cache en temps réel · 2 WebSocket · 10 cache distribué avec synchronisation"],
 ["<b>Acceptables (compromis)</b>", "3 verrou temporaire 5 min · 7 file d'attente avec confirmation · 9 double vérification côté client"],
 ["<b>Inadéquates</b>", "4 base sans cache (performance) · 5 cache à 30 s (ne résout pas la cause) · 6 notifications (masquent le problème) · 8 ne rien changer (inacceptable pour un hôpital)"]], [24, 76])}
{BOX("Leçon pour l'examen", "Le prof classe en 3 catégories <b>avec un mot de justification</b> par solution. Son vocabulaire : « ne résout pas le problème racine », « cache le problème », « solution pragmatique », « inacceptable dans le contexte ». Le <b>contexte</b> (hôpital ici, petite équipe et 2 semaines pour FlowTask) décide de ce qui est acceptable.", "g")}
""")

add("C2", "C · Atelier corrigé du prof", "Rendez-vous médicaux — vote pondéré et matrice multicritère", f"""
<div class="calc">VP : (F × 5) + (UX × 5) + (Cpx × 3) + (Coût × 2) + (Délai × 4) · notes 1-5 (5 = favorable : simple, peu cher, rapide)</div>
{T(["Solution", "F", "UX", "Cpx", "Coût", "D", "VP", "P 35 %", "Perf 25 %", "M 20 %", "Coût 10 %", "D 10 %", "MMC"], [
 ["1 Invalidation", "5", "4", "2", "3", "2", "65", "10", "8", "5", "6", "4", "7,5"], ["2 WebSocket", "4", "5", "1", "2", "1", "56", "9", "10", "3", "3", "2", "6,75"],
 ["3 Verrou", "3", "3", "3", "4", "4", "63", "7", "6", "7", "8", "8", "6,95"], ["4 Sans cache", "5", "1", "4", "1", "5", "64", "10", "2", "8", "2", "10", "6,8"],
 ["5 Cache 30 s", "2", "2", "4", "4", "5", "60", "4", "5", "9", "9", "10", "6,35"], ["6 Notifications", "1", "3", "3", "4", "4", "53", "3", "4", "6", "8", "7", "4,75"],
 ["7 File d'attente", "4", "2", "2", "2", "2", "48", "8", "3", "4", "5", "4", "5,25"], ["8 Rien", "1", "1", "5", "5", "5", "55", "1", "1", "10", "10", "10", "4,6"],
 ["9 Double vérif", "3", "3", "3", "3", "3", "57", "6", "6", "6", "6", "6", "6,0"], ["<b>10 Cache distribué</b>", "5", "5", "2", "2", "2", "<b>68</b>", "10", "9", "6", "4", "3", "<b>7,65</b>"]],
 [17, 5, 5, 5, 6, 5, 7, 8, 8, 8, 9, 8, 9], cls="t vt")}
<div class="calc">Sol. 1 VP : 5×5 + 4×5 + 2×3 + 3×2 + 2×4 = 25 + 20 + 6 + 6 + 8 = 65<br>Sol. 10 MMC : 10×0,35 + 9×0,25 + 6×0,20 + 4×0,10 + 3×0,10 = 3,5 + 2,25 + 1,2 + 0,4 + 0,3 = 7,65</div>
{T(["Poids MMC", "Justification du prof (contexte hôpital)"], [["Précision 35 %", "Critique absolue : un rendez-vous erroné peut impacter la santé"], ["Performance 25 %", "Médecins et patients doivent réserver rapidement"],
 ["Maintenabilité 20 %", "Équipe compétente mais limitée"], ["Coût 10 % · Délai 10 %", "La santé prime sur le budget ; mieux vaut une bonne solution qu'une solution rapide"]], [24, 76])}
<p class="sm"><b>Remarque</b> : au VP la solution « sans cache » est 3e (64) alors qu'elle a une UX catastrophique ; la MMC la fait reculer. <b>Même leçon qu'à l'examen</b> (X5).</p>
""")

add("C3", "C · Atelier corrigé du prof", "Décision finale · plan d'action · WBS de la solution", f"""
{H("Décision du prof : Solution 10, cache distribué avec synchronisation")}
{OL(["Précision maximale (10/10) : critique en contexte médical.", "Performance excellente (9/10) même avec beaucoup d'utilisateurs.", "Évolutivité prouvée.", "<b>1re dans les deux méthodes</b> (VP 68 et MMC 7,65) : robustesse du choix.", "Durabilité : résout définitivement, réduit la dette technique."])}
{T(["Plan d'action", "Contenu"], [["Délai", "6-8 semaines : S1-2 conception · S3-5 développement + tests unitaires · S6-7 intégration + recette · S8 déploiement progressif + monitoring"],
 ["Ressources", "2 développeurs back-end seniors · 1 architecte · 1 DevOps · chef de projet à 50 %"], ["Risques → mitigation", "Complexité → prototypage · charge → tests de charge · nouvelle technologie → documentation et formation"],
 ["Mesures de succès", "0 % de créneaux erronés · temps de réponse &lt; 200 ms · disponibilité &gt; 99,9 % · satisfaction &gt; 4,5/5"], ["Transition", "Solution 3 (verrou temporaire) en correctif immédiat"]], [22, 78])}
{H("WBS corrigé (extrait)")}
{T(["ID", "Tâche", "Responsable", "Durée", "Prérequis"], [["1.0", "Gestion de projet (planification 3 j, coordination 35 j, suivi des risques 2 j)", "Chef de projet", "40 j", "-"],
 ["2.0", "Conception : analyse Redis / Hazelcast, étude d'impact, spécifications, validation, documentation", "Architecte", "10 j", "1.1"],
 ["3.0", "Développement : environnement, cache distribué (senior), synchronisation, APIs, tests unitaires, revue", "Tech Lead", "15 j", "2.5"],
 ["4.0", "Tests et qualité : environnements, intégration, charge, sécurité, recette avec le personnel soignant, bugs", "QA Lead", "10 j", "3.6"],
 ["5.0", "Déploiement : plan progressif (canary), infra, pré-prod, prod, monitoring", "DevOps", "8 j", "4.6"],
 ["6.0", "Formation et support : documentation, formation, support, revue et leçons apprises", "Chef de projet", "5 j", "5.4"]], [7, 55, 16, 8, 14])}
<p class="sm">Le prof justifie chaque ligne par le contexte (« système critique pour la santé ») et clôt par une <b>revue de projet et leçons apprises</b> = capitalisation.</p>
""")

# =================================================================== V sujet probable v2
V = "V · Sujet probable v2 + corrigé"
add("V0", V, "Résumé V · le sujet probable PayLink", f"""
{FLOW([("V1", "le sujet en bref"), ("VS1", "partie I : 11 questions (sans réponse)"), ("VS2", "exercice PayLink (sans réponse)"),
       ("V2-V2B", "corrigé des questions"), ("V3-V4", "corrigé de l'exercice")], dark=(1, 2))}
{RESUME([
 "Même <b>moule</b> que l'examen : 10 questions + bonus, puis un cas pratique en étapes.",
 "Nouveau cas : <b>double paiement</b> (le serveur traite deux fois la même requête).",
 "Étape <b>5 Pourquoi</b> ajoutée (supprimée en 2026-27, donc probable).",
 "8 solutions à trier, puis VP (×5 ×4 ×3 ×2, max 70), puis MMC (4 critères tirés du contexte).",
 "Dernière étape : <b>WBS</b> de la solution + <b>RBS</b> de ses risques.",
 "Fais VS1 + VS2 en <b>2 h</b>, sans documents, puis corrige-toi avec V2-V4."])}
{PIEGES(["Choisir une solution qui agit sur l'utilisateur alors que le problème vient d'un renvoi automatique.", "Oublier la solution de transition."])}
{REFS(("VS1", "sujet I"), ("VS2", "sujet II"), ("V3", "corrigé"))}
""")

add("V1", V, "Sujet probable — même moule, nouveau cas", f"""
{H("I. Questions de compréhension (10 + bonus)")}
{OL(["Définissez un projet et citez ses trois critères de réussite.", "Citez les trois piliers d'un projet et donnez un exemple IT pour chacun.", "Quelle différence entre une structure « facilitateur » et une structure « coordonnateur » ?",
 "Quelles sont les règles d'une séance de brainstorming et le rôle de celui qui l'anime ?", "Expliquez le principe des 5 Pourquoi. Comment valide-t-on une cause racine ?",
 "Distinguez diagnostic interne et externe dans une analyse SWOT. Citez deux limites du SWOT.", "Construisez la RBS de 6 risques d'un projet web (4 catégories).",
 "Un risque a Ic = 2, Id = 4, Iq = 3 et une probabilité de 3. Calculez sa criticité et proposez une réponse.", "Quelles sont les quatre stratégies de traitement d'un risque (cours) ?",
 "Pourquoi le VP ne suffit-il pas pour choisir une solution technique ?", "<b>Bonus</b> : décrivez les trois états du moi en analyse transactionnelle et leur intérêt en réunion."])}
{H("II. Exercice applicatif — « PayLink » (paiement en ligne)")}
{UL(["<b>Problème</b> : 3 % des clients sont <b>débités deux fois</b> pour la même commande.", "Quand la banque répond lentement (&gt; 10 s), l'application mobile renvoie automatiquement la requête et le serveur la traite comme un nouveau paiement.",
 "<b>Contexte</b> : 2 développeurs, délai 3 semaines, la <b>confiance des clients</b> est la priorité absolue, coût d'infrastructure à maîtriser."])}
{T(["Étape", "Mission"], [["1", "<b>5 Pourquoi</b> : trouvez la cause racine"], ["2", "Classez les 8 solutions :<br>1 clé d'idempotence · 2 désactiver le bouton · 3 supprimer le retry automatique · 4 remboursement manuel<br>5 contrainte d'unicité en base · 6 timeout porté à 60 s · 7 file de messages « exactly-once » · 8 message « ne cliquez pas deux fois »"],
 ["3", "<b>Vote pondéré</b> : Fiabilité ×5, Expérience client ×4, Simplicité ×3, Coût ×2 (notes 1-5)"], ["4", "<b>MMC</b> : 4 critères tirés du contexte + poids (total 100 %), notes /10"],
 ["5", "<b>WBS</b> de la solution retenue + <b>RBS</b> de ses risques"]], [10, 90])}
<p class="sm">Corrigé : V2-V2B (questions), V3 (5 Pourquoi, tri, VP), V4 (MMC, WBS, RBS).</p>
""")

HV = "<div>Sujet d'entraînement · Gestion de Projet IT · 2h00 · SDDI 5 · <b>Documents NON autorisés</b></div>"
SOLS_PL = ["1 Clé d'idempotence", "2 Désactiver bouton", "3 Supprimer le retry", "4 Remboursement manuel", "5 Unicité en base", "6 Timeout 60 s",
           "7 File exactly-once", "8 Message d'avertissement"]

add("VS1", V, "Sujet probable · Partie I : questions de cours", f"""
{SUJET(HV, '''<p><b>I. Questions de compréhension (10 + bonus) :</b></p><ol style="margin:0;padding-left:4.5mm">
<li>Définissez un projet et citez ses trois critères de réussite.</li>
<li>Citez les trois piliers d'un projet et donnez un exemple IT pour chacun.</li>
<li>Quelle différence entre une structure « facilitateur » et une structure « coordonnateur » ?</li>
<li>Quelles sont les règles d'une séance de brainstorming et le rôle de celui qui l'anime ?</li>
<li>Expliquez le principe des 5 Pourquoi. Comment valide-t-on une cause racine ?</li>
<li>Distinguez diagnostic interne et externe dans une analyse SWOT. Citez deux limites du SWOT.</li>
<li>Construisez la RBS de 6 risques d'un projet web (4 catégories).</li>
<li>Un risque a Ic = 2, Id = 4, Iq = 3 et une probabilité de 3. Calculez sa criticité et proposez une réponse.</li>
<li>Quelles sont les quatre stratégies de traitement d'un risque (cours) ?</li>
<li>Pourquoi le VP ne suffit-il pas pour choisir une solution technique ?</li>
<li><b>Bonus :</b> décrivez les trois états du moi en analyse transactionnelle et leur intérêt en réunion.</li></ol>''')}
{METHODE([
 "Q1-Q2 : récite la définition du cours (temporaire, unique…) puis les 3 critères / 3 piliers. B1.",
 "Q3 : compare l'<b>autorité</b> du chef de projet dans les deux structures. B2.",
 "Q4 : 3-4 règles + 3-4 actions de l'animateur. B3.",
 "Q5 : décris la boucle « Pourquoi ? » puis la <b>question de validation</b>. B4, E5.",
 "Q6 : interne = ce qu'on contrôle, externe = ce qu'on ne contrôle pas ; limites dans B4.",
 "Q7 : dessine l'arbre RBS (4 branches) et mets 1 ou 2 risques par branche. B6.",
 "Q8 : applique les 2 formules de CA2 (addition, puis multiplication), puis choisis une action dans l'ordre du cours.",
 "Q9 : ordre du cours : supprimer → probabilité → impact → transférer. B6.",
 "Q10 : pense à la solution « simple qui ne résout rien » de X5. Bonus : Parent / Adulte / Enfant. L2."])}
{REFS(("V2", "corrigé Q1-Q6"), ("V2B", "Q7-bonus"), ("CA2", "calcul Q8"))}
""")

add("VS2", V, "Sujet probable · Exercice PayLink (double paiement)", f"""
{SUJET("II. Exercice applicatif — « PayLink » (paiement en ligne)", '''
<p><b>Problème :</b> 3 % des clients sont <b>débités deux fois</b> pour la même commande. Quand la banque répond lentement (&gt; 10 s), l'application mobile renvoie automatiquement la requête et le serveur la traite comme un nouveau paiement. <b>Contexte :</b> équipe de 2 développeurs, délai 3 semaines, la <b>confiance des clients</b> est la priorité absolue, coût d'infrastructure à maîtriser.</p>
<p><b>Étape 1 :</b> 5 Pourquoi : trouvez la cause racine.<br>
<b>Étape 2 :</b> classez les 8 solutions en 3 catégories : 1 clé d'idempotence · 2 désactiver le bouton · 3 supprimer le retry automatique · 4 remboursement manuel · 5 contrainte d'unicité en base · 6 timeout porté à 60 s · 7 file de messages « exactly-once » · 8 message « ne cliquez pas deux fois ».<br>
<b>Étape 3 :</b> vote pondéré : TOTAL = (Fiabilité ×5) + (Expérience client ×4) + (Simplicité ×3) + (Coût ×2), notes 1 à 5.<br>
<b>Étape 4 :</b> MMC : 4 critères tirés du contexte + poids (total 100 %), notes /10.<br>
<b>Étape 5 :</b> WBS de la solution retenue + RBS de ses risques.</p>'''
 + BLANK(SOLS_PL, [("F ×5", "[ ]/5"), ("UX ×4", "[ ]/5"), ("S ×3", "[ ]/5"), ("Coût ×2", "[ ]/5"), ("TOTAL /70", ""), ("MMC /10", "")], [28, 12, 12, 12, 12, 12, 12]))}
{METHODE([
 "Étape 1 : pars de « deux débits » et demande « pourquoi ? » : qui envoie la 2e requête ? pourquoi le serveur l'accepte-t-il ? Arrête-toi sur ce que le serveur <b>ne vérifie pas</b>.",
 "Étape 2 : une solution qui agit seulement sur l'utilisateur (bouton, message) peut-elle arrêter un renvoi <b>automatique</b> du réseau ?",
 "Étape 3 : pas de guide fourni : note toi-même et justifie chaque note en 3 mots. Max = 5 × 14 = 70 (CA1).",
 "Étape 4 : « priorité absolue » → poids le plus fort ; « 2 développeurs, 3 semaines » → simplicité / délai ; « coût à maîtriser » → coût.",
 "Étape 5 : WBS en 5-6 blocs (gestion, conception, dév., tests, déploiement, clôture) ; RBS en 4 familles (B6)."])}
{REFS(("V3", "corrigé 1-3"), ("V4", "corrigé 4-5"))}
""")

add("V2", V, "Corrigé — questions de compréhension Q1 à Q6", f"""
{Q(1, "Définissez un projet et citez ses trois critères de réussite")}
{RA("Entreprise temporaire pour un résultat unique ; réussite = délai, coût, performance.", [
 "<b>Temporaire</b> (début / fin), résultat <b>unique</b>, objectif spécifique, échéancier et budget.",
 "Ressources utilisées de façon <b>efficace et efficiente</b> (sans gaspiller)."])}
{Q(2, "Les trois piliers d'un projet, avec un exemple IT")}
{RA("Technique · fonctionnel · financier.", [
 "<b>Technique</b> (exigences, qualité) : tests, sécurité.", "<b>Fonctionnel</b> (gestion, administration) : planning, réunions.",
 "<b>Financier</b> (fonds alloués et gérés) : budget licences, serveurs."])}
{Q(3, "Facilitateur vs coordonnateur")}
{RA("Facilitateur : aucune autorité · coordonnateur : autorité pour négocier.", [
 "Facilitateur : maintient communication et motivation.", "Coordonnateur : rattaché à la <b>direction générale</b>, <b>négocie</b> avec les chefs de service."])}
{Q(4, "Règles du brainstorming et rôle de l'animateur")}
{RA("Pas de jugement, quantité &gt; qualité ; l'animateur (facilitateur) note tout et reste neutre.", [
 "Règles : problème défini, liberté, <b>pas de jugement</b>, <b>quantité &gt; qualité</b>, puis regroupement.",
 "Le facilitateur note toutes les idées, gère temps et parole, reste neutre."])}
{Q(5, "Principe des 5 Pourquoi · valider une cause racine")}
{RA("Remonter de cause en cause par des « Pourquoi ? » factuels ; valider : « si on la supprime, le problème disparaît-il ? »", [
 "On s'arrête à la <b>cause racine</b> ; on traite la cause, pas le symptôme."])}
{Q(6, "SWOT : interne vs externe · deux limites")}
{RA("Interne = forces / faiblesses · externe = opportunités / menaces.", [
 "Interne : ressources, compétences. Externe : marché, PESTEL, 5 forces de Porter.",
 "Limites : termes flous, pas seul, coûteux, frontière interne / externe floue, concurrents sous-estimés."])}
""")

add("V2B", V, "Corrigé — questions Q7 à Q10 + bonus (suite)", f"""
{Q(7, "RBS de 6 risques d'un projet web (4 catégories)")}
{RA("4 branches : techniques · organisationnels · humains · environnementaux.", [
 "<b>Techniques</b> : bugs, intégration API.", "<b>Organisationnels</b> : budget, délais.",
 "<b>Humains</b> : départ d'un dev, manque de formation.", "<b>Environnementaux</b> : panne serveur, fournisseur indisponible."])}
{Q(8, "Ic = 2, Id = 4, Iq = 3, probabilité 3 : criticité et réponse")}
{RA("Gravité = 2 + 4 + 3 = 9 ; criticité = 9 × 3 = 27.", [
 "→ risque projet / entreprise selon l'échelle.", "Réponse : réduire la probabilité (préventif) et préparer un plan de secours."])}
{Q(9, "Les quatre stratégies de traitement d'un risque")}
{RA("Éliminer · réduire la probabilité · réduire l'impact · transférer.", [
 "<b>Éliminer</b> (provisions pour aléas) · <b>réduire la probabilité</b> (préventif) · <b>réduire l'impact</b> (curatif).",
 "<b>Transférer</b> (assurance, client, interne) ; sinon accepter le risque résiduel."])}
{Q(10, "Pourquoi le VP ne suffit-il pas ?")}
{RA("Le VP est une appréciation générale avec des coefficients non liés au contexte.", [
 "Une solution simple qui ne résout rien peut bien sortir.", "La <b>MMC</b> tire critères et poids de la stratégie → décision objective."])}
{Q("Bonus", "Les trois états du moi et leur intérêt en réunion")}
{RA("Parent · Adulte · Enfant ; en réunion, viser Adulte ↔ Adulte.", [
 "<b>Parent</b> (normatif / nourricier : règles, jugement) · <b>Adulte</b> (faits, raisonnement) · <b>Enfant</b> (émotions, spontanéité).",
 "Viser des transactions Adulte ↔ Adulte, éviter le triangle de Karpman (X3B)."])}
""")

VP2 = [("1 Clé d'idempotence", 5, 5, 3, 4), ("2 Désactiver bouton", 2, 3, 5, 5), ("3 Supprimer le retry", 2, 2, 5, 5), ("4 Remboursement manuel", 2, 1, 4, 1),
       ("5 Unicité en base", 4, 4, 4, 5), ("6 Timeout 60 s", 1, 1, 5, 5), ("7 File exactly-once", 5, 4, 1, 1), ("8 Message d'avertissement", 1, 2, 5, 5)]
MMC2 = [("1 Clé d'idempotence", 10, 9, 7, 8), ("2 Désactiver bouton", 3, 6, 10, 10), ("3 Supprimer le retry", 3, 3, 9, 10), ("4 Remboursement manuel", 2, 2, 7, 2),
        ("5 Unicité en base", 8, 8, 8, 9), ("6 Timeout 60 s", 1, 2, 10, 10), ("7 File exactly-once", 10, 8, 2, 3), ("8 Message d'avertissement", 1, 3, 10, 10)]
W2 = (0.40, 0.25, 0.20, 0.15)

add("V3", V, "Corrigé exercice — 5 Pourquoi · tri · vote pondéré", f"""
{T(["Pourquoi ?", "Réponse"], [["1", "L'API de paiement reçoit <b>deux requêtes</b> pour la même commande"], ["2", "L'application renvoie la requête quand la réponse dépasse 10 s (retry automatique)"],
 ["3", "La banque répond lentement aux heures de pointe (cause externe, non maîtrisable)"], ["4", "Le serveur ne reconnaît pas que c'est <b>la même opération</b>"],
 ["5", "Le module paiement du MVP n'a pas prévu les scénarios d'erreur réseau"], ["<b>Cause racine</b>", "<b>Absence de contrôle d'idempotence</b> côté serveur (conception MVP non revue)"]], [16, 84])}
{T(["Catégorie", "Solutions et justification"], [["<b>Règlent réellement</b>", "1 clé d'idempotence (la 2e requête renvoie le résultat de la 1re) · 5 contrainte d'unicité (filet de sécurité en base) · 7 file exactly-once (fiable mais lourde)"],
 ["<b>Temporaire / palliatif</b>", "2 bouton (n'empêche pas le retry réseau) · 6 timeout 60 s (réduit la fréquence) · 8 message · 4 remboursement (curatif après coup)"],
 ["<b>Nouveaux problèmes</b>", "3 sans retry : paiements perdus si le réseau coupe · 7 complexité, coût · 4 charge du service client, image dégradée"]], [22, 78])}
{T(["Solution", "F ×5", "UX ×4", "S ×3", "Coût ×2", "TOTAL /70"], [[n, str(a), str(b), str(c), str(d), f"<b>{5 * a + 4 * b + 3 * c + 2 * d}</b>"] for n, a, b, c, d in VP2], [40, 12, 12, 12, 12, 12], cls="t vt")}
<div class="calc">Sol. 1 : 5×5 + 5×4 + 3×3 + 4×2 = 25 + 20 + 9 + 8 = 62 · Sol. 5 : 20 + 16 + 12 + 10 = 58 · Classement : 1 (62) · 5 (58) · 2 (47) · 7 (46)</div>
<p class="sm">Le bouton (2) est 3e alors qu'il ne règle pas le retry réseau : limite du VP → MMC.</p>
""")


def _mmc2_rows():
    out = []
    for n, *v in MMC2:
        out.append([n] + [str(x) for x in v] + [f"<b>{sum(a * b for a, b in zip(v, W2)):.2f}</b>".replace(".", ",")])
    return out


add("V4", V, "Corrigé exercice — MMC · décision · WBS · RBS", f"""
{T(["Critère tiré du contexte", "Poids"], [["C1 <b>Fiabilité financière</b> (aucun double débit) — « confiance priorité absolue »", "<b>40 %</b>"], ["C2 <b>Expérience client</b> (paiement fluide, pas de blocage)", "<b>25 %</b>"],
 ["C3 <b>Simplicité / délai</b> (2 développeurs, 3 semaines)", "<b>20 %</b>"], ["C4 <b>Coût</b> d'infrastructure", "<b>15 %</b>"]], [86, 14])}
{T(["Solution", "C1 40 %", "C2 25 %", "C3 20 %", "C4 15 %", "SCORE"], _mmc2_rows(), [36, 12, 12, 12, 12, 16], cls="t vt")}
<div class="calc">Sol. 1 : 10×0,40 + 9×0,25 + 7×0,20 + 8×0,15 = 4 + 2,25 + 1,4 + 1,2 = 8,85 · Sol. 5 : 3,2 + 2 + 1,6 + 1,35 = 8,15</div>
<p class="sm"><b>Décision</b> : <b>1 clé d'idempotence + 5 contrainte d'unicité</b> (défense en profondeur), 1re et 2e dans les deux méthodes ; <b>transition</b> immédiate : bouton désactivé (2).</p>
{T(["WBS", "Tâches"], [["1.0 Gestion", "planification · coordination · suivi des risques"], ["2.0 Conception", "format de la clé (ID commande + tentative) · stockage des réponses · contrainte d'unicité · spécifications"],
 ["3.0 Développement", "génération de la clé côté app · contrôle serveur · index unique en base · tests unitaires · revue"], ["4.0 Tests", "rejeu de requêtes, coupure réseau, charge · recette"],
 ["5.0 Déploiement", "pré-production · production progressive · monitoring des doublons"], ["6.0 Clôture", "documentation · leçons apprises (capitalisation)"]], [20, 80])}
<div class="calc">RBS ├─ Techniques : clé mal générée, stockage des réponses saturé, régression du paiement<br>    ├─ Organisationnels : 3 semaines trop courtes, validation tardive de la banque<br>    ├─ Humains : un seul expert paiement, manque de tests de rejeu<br>    └─ Externes : API bancaire indisponible, évolution réglementaire</div>
""")

# =================================================================== M mémo
add("M0", "M · Mémo par cœur", "Résumé M · le jour de l'examen (2 h)", f"""
{H("Plan des 2 heures (barème estimé en A1)")}
{FLOW([("0-35 min", "Q1-Q11 : 3 min par question, 4-6 lignes"), ("35-45", "Étape 1 : tri en 3 catégories"), ("45-65", "Étape 2 : VP, 10 lignes de calcul"),
       ("65-95", "Étape 3 : critères + poids + MMC"), ("95-110", "Étape 4 : logigramme"), ("110-120", "relecture : calculs, totaux, OUI / NON")], dark=(3,), per_row=3)}
{CALC([("Vote pondéré", "TOTAL = Σ (note 1-5 × coefficient) · max = 5 × Σ coefficients"), ("Matrice MMC", "SCORE = Σ (note 1-10 × poids) · Σ poids = 100 %"),
       ("Gravité", "G = Ic + Id + Iq"), ("Criticité", "C = G × P → zones N1 à N4")], "Les 4 formules à écrire en haut du brouillon")}
{RESUME([
 "Réponse de cours : <b>définition → utilité → exemple → limite</b>.",
 "Une ligne de calcul complète par tableau, écrite en entier.",
 "Chaque poids MMC justifié par un mot du paragraphe.",
 "Toujours commenter l'écart VP / MMC.",
 "Logigramme : 2 ovales, des rectangles, 1 losange OUI / NON, 2 chemins."], "Check-list avant de rendre la copie")}
{REFS(("M1", "mémo"), ("CA1", "calculs VP / MMC"), ("CA2", "calculs risques"))}
""")

add("M1", "M · Mémo par cœur", "Formules · listes · pièges", f"""
{T(["À savoir par cœur", "Contenu"], [
 ["Gravité / criticité", "<b>G = Ic + Id + Iq</b> · <b>C = G × P</b> · zones N1 acceptables → N4 inacceptables"],
 ["Vote pondéré (exam)", "Σ (note 1-5 × coefficient) ; max = 5 × Σ coefficients (ex. 5 × 14 = 70)"],
 ["Matrice multicritère", "Σ (note 1-10 × poids %) ; total des poids = 100 % ; score sur 10"],
 ["Traitement d'un risque", "Éliminer (provisions) → réduire P (préventif) → réduire impact (curatif) → transférer (assurance, SJ/SF, interne, client) → accepter le résiduel"],
 ["Suivi d'un risque", "État latent / actif · traitement non traité / en réduction / maîtrisé · tendance amélioration / dégradation"],
 ["5 structures", "Fonctionnelle · facilitateur (aucune autorité) · coordonnateur (négocie) · matricielle · par projets (forte)"],
 ["3 piliers", "Technique · fonctionnel · financier"], ["Réussite d'un projet", "Délai · coût · performance (efficace et efficient)"],
 ["SWOT", "S/W interne (chaîne de valeur, benchmarking) · O/T externe (PESTEL, 5 forces de Porter)"],
 ["QQOQCP", "Qui · Quoi · Où · Quand · Comment · Combien · Pourquoi"], ["Chaîne de décision", "5 Pourquoi → brainstorming → VP → MMC → WBS / plan d'action / logigramme"],
 ["Logigramme", "Ovale début / fin · rectangle action · losange décision · 2 chemins"], ["RBS (4 familles)", "Techniques · organisationnels · humains · environnementaux"],
 ["Karpman", "Persécuteur, Sauveur, Victime → assertif, soutien, responsable (état Adulte)"]], [26, 74])}
{H("Pièges récurrents")}
{UL(["Noter « Simplicité » ou « Coût » : <b>5 = favorable</b> (simple, pas cher), pas « 5 = très complexe ».", "Ne pas oublier de <b>multiplier</b> avant d'additionner ; vérifier une ligne en entier dans la copie.",
 "Poids MMC : total exactement <b>100 %</b>, le plus fort sur la « priorité absolue » du paragraphe.", "Une solution qui ne traite pas la cause racine reste un <b>palliatif</b>, même si elle sort bien au VP.",
 "WBS = pas de dates ; plan d'action = dates, responsables, indicateurs.", "Logigramme : une décision = un losange avec <b>OUI</b> et <b>NON</b> étiquetés."])}
""")

DOC.index = [
 ("Définitions / lexique", "L1-L3B"), ("Glossaire", "L1-L3B"), ("Mots techniques (cache, API…)", "L3 L3B"), ("Pas à pas (débutant)", "E1-E9"),
 ("Comment faire un vote pondéré", "E3"), ("Comment faire une MMC", "E4"), ("Comment faire une WBS", "E6"), ("Comment évaluer un risque", "E7"),
 ("Comment faire un SWOT", "E8"), ("Comment dessiner un logigramme", "E8"), ("FlowTask expliqué simplement", "E9"), ("Mots de base (projet, livrable…)", "E1"), ("Qui décide (structures)", "E2"),
 ("5 Pourquoi", "B4 C1 V3"), ("Analyse transactionnelle", "X3B V2B"), ("Atelier RDV médicaux", "C1-C3"), ("Barème probable", "A1"), ("Brainstorming", "B3 X1B"),
 ("Capitalisation", "X3 B6"), ("Cause racine", "B4 C1 X4"), ("Chaîne de décision", "B4 A1"), ("Compétences du chef de projet", "B2"), ("Coordonnateur", "B2 X2B"),
 ("Criticité", "X2 B6 M1"), ("Cycle de vie", "B1"), ("Double paiement (PayLink)", "V1-V4"), ("États du moi", "V2B"), ("Facilitateur", "X1B B2"),
 ("FlowTask (examen)", "X4-X7"), ("Gravité", "X3 B6"), ("Idempotence", "V3 V4"), ("Karpman", "X3B"), ("Logigramme", "X7 B5 X2B"),
 ("Matrice de criticité N1-N4", "X2 B6"), ("Matrice multicritère", "X6 B3 C2"), ("Moule du prof", "A1 A2"), ("Parties prenantes", "B1"), ("Piliers (3)", "B1"),
 ("Plan d'action", "X1B B5 C3"), ("PMBOK", "B2"), ("Projet (définition)", "B1"), ("QQOQCP", "X1 B5"), ("Race condition", "X4"),
 ("RBS", "B6 V4"), ("Risques (gestion)", "B6 X3"), ("Sponsor", "B1"), ("Structures organisationnelles", "B2 X2B"), ("Sujet probable", "V1"),
 ("SWOT", "X1 B4 Y2B"), ("Traitement des risques", "X3 B6"), ("Verrouillage optimiste", "X4-X7"), ("Verrouillage pessimiste", "X4"), ("Vote pondéré", "X5 B3 C2"),
 ("VP vs MMC", "X2 B3 Y3"), ("Examen 2025-26 (TeamTrack)", "Y1-Y3"), ("Quick-fix", "Y2B B4"), ("WBS", "X1B B5 C3"),
 ("Résumés de partie", "A0 E0 X0 Y0 B0 C0 V0 M0"), ("Sujets sans réponse", "XS1-XS7 YS1 YS2 CS1 VS1 VS2"),
 ("Méthode de calcul (VP, MMC, criticité)", "CA1 CA2"), ("Plan des 2 heures", "M0 A1"),
]

# ---- ordre d'impression : chaque sujet est suivi directement de son corrigé
DOC.arrange("XS1", "X1", "X1B", "X2", "X2B", "X3", "X3B", "XS2", "X4", "XS3", "XS4", "X5", "XS5", "XS6", "X6", "XS7", "X7")
DOC.arrange("YS1", "Y1", "Y2", "Y2B", "Y3", "YS2")
DOC.arrange("V1", "VS1", "V2", "V2B", "VS2", "V3", "V4")
