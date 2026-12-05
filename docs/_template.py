# -*- coding: utf-8 -*-
"""Modèle de nouveau document. Créer : py make_pdf.py new <nom> · Générer : py make_pdf.py <nom>

Règles de mise en page (A5, noir & blanc) :
- 1 appel add(...) = 1 page A5. Le code (A1, B2…) s'affiche en onglet en haut à droite.
- Le groupe "X · Nom" crée une section dans le sommaire ; garder la même lettre que le code.
- Si une page déborde, la génération l'indique ("débordements : B2: +40px") → raccourcir ou découper.
- Le nombre de pages est complété automatiquement par une page "Notes" si nécessaire.
"""
from pdfgen import BOX, CHAIN, COVER, Doc, GLOSS, H, KEY, OL, PR, T, UL

DOC = Doc(
    title="NOM DU MODULE · aide-mémoire",
    footer="NOM DU MODULE · aide-mémoire examen",
    pdf="NOM_MODULE_Aide_Examen.pdf",
    cover=COVER(
        kicker="Document autorisé · Examen final", year="2026 – 2027",
        title="NOM<br>DU MODULE", badge="SIGLE",          # titre long → title_size="40", title_lh=".95"
        subtitle="Aide-mémoire · cours condensé · exercices corrigés",
        boxes=("<b>5e année SDDI</b><br>Pr. NOM", "<b>Durée 2 h</b><br>Barème : …"),
        howto_title="MODE D'EMPLOI",
        howto="(1) Lis la question → (2) mot-clé dans l'<b>INDEX (page 3)</b> ou le <b>SOMMAIRE (page 2)</b> → (3) va au <b>code</b> en haut à droite de la page.",
        legend="<b>A</b> Stratégie · <b>B</b> Cours condensé · <b>C</b> Exercices",
    ),
    # extra_css="",   # CSS propre à ce document (optionnel)
)
add = DOC.add

# ------------------------------------------------------------------ A
add("A1", "A · Stratégie", "Titre de la page", f"""
{H("1. Titre de section")}
<p>Paragraphe. <b>gras</b>, <i>italique</i>, <u>souligné</u>. Classes utiles : <span class="sm">sm</span> · <span class="xs">xs</span> · <span class="muted">muted</span>.</p>
{UL(["Puce 1", "Puce 2"])}
{OL(["Étape 1", "Étape 2"])}
{T(["Colonne 1", "Colonne 2"], [["a", "b"], ["c", "d"]], [40, 60])}
{KEY("Encadré « À RETENIR ».")}
""")

add("A2", "A · Stratégie", "Autres composants", f"""
{BOX("Encadré", "Contenu", "g")}
{PR("FICHE — titre", [("Rôle", "…"), ("Auditer", "…"), ("Preuves", "…")])}
{CHAIN([("1", "a"), ("2", "b"), ("3", "c"), ("4", "d"), ("5", "e"), ("6", "f"), ("7", "g")])}
<div class="q">Question d'examen <span class="pts">2 pts</span></div>
<div class="ans">Réponse rédigée.</div>
""")

# ------------------------------------------------------------------ L lexique (obligatoire : définitions clés du cours, A → Z)
add("L1", "L · Lexique — définitions clés", "Définitions clés (A → Z)", GLOSS([
    ("Terme A", "Définition courte, avec les mots du prof."),
    ("Terme B", "…"),
]))

# ------------------------------------------------------------------ index : mot-clé → code(s) de page
DOC.index = [
    ("Exemple", "A1"),
    ("Fiche", "A2"),
]
