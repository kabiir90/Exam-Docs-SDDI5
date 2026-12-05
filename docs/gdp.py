# -*- coding: utf-8 -*-
"""Aide-mémoire Gestion de Projet IT (Pr Mbida Mohamed, ESTEM). Build: py make_pdf.py gdp

Sources : supports du prof dans GestionProjetIT/ (outils initiaux BS/VP/MMC, TD1 bench/vote/matrice,
cours GDP 2024, SWOT, cours 4 « 5 Pourquoi », gestion des risques RBS, TD2 risques, exercice global,
exemple WBS) + examen S1 2026-27 (photos).
"""
from pdfgen import BOX, CHAIN, COVER, Doc, GLOSS, H, KEY, OL, PR, T, UL

DOC = Doc(
    title="Gestion de Projet IT · aide-mémoire",
    footer="Gestion de Projet IT · aide-mémoire",
    pdf="GDP_IT_Gestion_Projet_Aide_Examen.pdf",
    toc_panels=2,
    cover=COVER(
        kicker="Révision · examen sans documents", year="2026 – 2027",
        title="GESTION<br>DE PROJET IT", badge="GDP IT", title_size="40", title_lh=".95", title_ls="-.03", badge_ls="-.02",
        subtitle="Examen S1 2026-27 corrigé (FlowTask) · moule du prof · cours condensé · atelier corrigé · sujet probable v2",
        boxes=("<b>5e année SDDI</b><br>Pr. Mohamed MBIDA · ESTEM", "<b>2 h · documents NON autorisés</b><br>11 questions + exercice applicatif en 4 étapes"),
        howto_title="MODE D'EMPLOI (RÉVISION)",
        howto="(0) Débutant ? commence par <b>E1-E9</b> (tout expliqué pas à pas) et le lexique <b>L</b> → (1) comprends le <b>moule</b> du prof (<b>A1-A2</b>) → (2) refais l'examen 2026-27 puis lis le corrigé (<b>X</b>) → (3) apprends les fiches <b>B</b> et le mémo <b>M</b> → (4) refais l'atelier <b>C</b> → (5) fais le sujet probable <b>V</b> en 2 h, sans documents.",
        legend="<b>A</b> Stratégie du prof · <b>E</b> Comprendre pas à pas · <b>X</b> Examen S1 2026-27 corrigé · <b>L</b> Lexique (définitions) · <b>B</b> Cours condensé · <b>C</b> Atelier corrigé du prof · <b>V</b> Sujet probable v2 + corrigé · <b>M</b> Mémo par cœur",
    ),
    extra_css="""
svg.dg{display:block;width:100%;height:auto;margin:.4mm 0 1.4mm}
svg.dg text{font-family:"Segoe UI",Arial,sans-serif}
.ans p{margin:.3mm 0}
.idx{column-count:2;column-gap:4mm}
.mq{display:grid;grid-template-columns:1fr 1fr;gap:1.4mm;margin:0 0 1.6mm}
.mq div{border:1.1pt solid #000;padding:1mm 1.4mm;font-size:6.9pt;line-height:1.22}
.mq div b.l{display:block;font-size:8.2pt}
.mq div.m{background:#000;color:#fff}.mq div.s{background:#d6d6d6}.mq div.w{border-style:dashed}
.calc{font-family:Consolas,"Courier New",monospace;font-size:6.9pt;background:#efefef;padding:1mm 1.6mm;margin:0 0 1.6mm;line-height:1.3}
table.vt td{text-align:center}table.vt td:first-child{text-align:left}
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
            + _txt(cx, cy, lines, 8.8, bold_first, fg))


def _oval(cx, cy, w, h, t):
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{w / 2}" ry="{h / 2}" fill="#000"/>'
            + _txt(cx, cy, [t], 9.5, True, "#fff"))


def _diam(cx, cy, w, h, lines):
    pts = f"{cx},{cy - h / 2} {cx + w / 2},{cy} {cx},{cy + h / 2} {cx - w / 2},{cy}"
    return f'<polygon points="{pts}" fill="#e6e6e6" stroke="#000" stroke-width="1.4"/>' + _txt(cx, cy, lines, 8.6, True)


def _ar(d, label="", lx=0, ly=0, anchor="middle"):
    s = f'<path d="{d}" fill="none" stroke="#000" stroke-width="1.4" marker-end="url(#ah)"/>'
    if label:
        s += f'<text x="{lx}" y="{ly}" font-size="9" font-weight="900" text-anchor="{anchor}">{label}</text>'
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
    s += f'<text x="{R}" y="200" text-anchor="middle" font-size="8.4" font-style="italic">chemin CONFLIT</text>'
    s += f'<text x="{L - 128}" y="300" font-size="8.4" font-style="italic">chemin SUCCÈS</text>'
    return f'<svg class="dg" viewBox="0 0 520 448">{s}</svg>'


def _maitrise():
    """Schéma du cours : analyse → gestion → maîtrise → capitalisation (boucle vers le référentiel)."""
    s = ARROW
    boxes = [(48, "Identifier", "brainstorming", "+ check-list"), (148, "Évaluer", "P × gravité", "= criticité"),
             (248, "Gérer", "éliminer, réduire", "ou accepter"), (348, "Piloter", "transfert, parade", "plans secours"),
             (452, "CAPITALISER", "leçons apprises", "parades efficaces")]
    for i, (x, a, b, c) in enumerate(boxes):
        fill, fg = ("#000", "#fff") if i == 4 else ("#fff", "#000")
        s += _rect(x, 40, 92 if i < 4 else 100, 46, [a, b, c], fill=fill, fg=fg, bold_first=True)
        if i < 4:
            s += _ar(f"M{x + 46},40 L{x + 54},40")
    s += _ar("M452,63 L452,82 L48,82 L48,64", "retour au référentiel : les risques « connus » du prochain projet", 250, 96)
    return f'<svg class="dg" viewBox="0 0 520 102">{s}</svg>'


def _karpman():
    s = ARROW
    s += '<polygon points="130,20 70,92 190,92" fill="#efefef" stroke="#000" stroke-width="1.6"/>'
    s += _txt(130, 11, ["PERSÉCUTEUR"], 9, True) + _txt(70, 104, ["SAUVEUR"], 9, True) + _txt(190, 104, ["VICTIME"], 9, True)
    s += _txt(130, 70, ["dramatique"], 8)
    s += '<polygon points="390,20 330,92 450,92" fill="#fff" stroke="#000" stroke-width="1.6" stroke-dasharray="5 3"/>'
    s += _txt(390, 11, ["ASSERTIF"], 9, True) + _txt(330, 104, ["SOUTIEN"], 9, True) + _txt(450, 104, ["RESPONSABLE"], 9, True)
    s += _txt(390, 70, ["efficacité"], 8)
    s += _ar("M215,60 L305,60", "sortir (Adulte)", 260, 52)
    return f'<svg class="dg" viewBox="0 0 520 112">{s}</svg>'


SVG_LOGI = _logigramme()
SVG_MAITRISE = _maitrise()
SVG_KARPMAN = _karpman()


def Q(n, title, pts=""):
    p = f'<span class="pts">{pts}</span>' if pts else ""
    return f'<div class="q">{n}. {title}{p}</div>'


def A(html):
    return f'<div class="ans">{html}</div>'


# =================================================================== A stratégie du prof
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
<p class="sm">On fait un brainstorming + on relit la check-list des projets passés, puis on range chaque risque dans <b>4 familles</b> : <b>Techniques</b> (bug, panne, piratage) · <b>Organisationnels</b> (budget, délai, coordination) · <b>Humains</b> (absence, manque de formation, erreur) · <b>Environnementaux</b> (coupure électrique, fournisseur en panne).</p>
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
<p class="sm">Chaque fiche porte un <b>numéro de version</b> (comme « v5 »). Quand on ouvre la fiche, on note ce numéro. À l'enregistrement, le serveur vérifie : « la fiche est-elle toujours en v5 ? » <b>Oui</b> → on enregistre et elle passe en v6. <b>Non</b> (quelqu'un l'a modifiée entre-temps) → on <b>refuse</b>, on montre la nouvelle version et on propose de recommencer. <b>Personne ne perd son travail sans être prévenu.</b></p>
{T(["Les 10 solutions en une phrase", "Verdict simple"], [
 ["1 Verrou optimiste : vérifier le n° de version avant d'enregistrer", "✔ la bonne"], ["2 Dernier écrit gagne : ne rien changer", "✘ le problème continue"],
 ["3 Verrou pessimiste : bloquer la fiche pour les autres pendant qu'on l'édite", "~ marche, mais bloque tout le monde"], ["4 Journalisation : tout garder et fusionner à la main", "~ fiable, mais très lourd"],
 ["5 Bouton désactivé : empêcher le double-clic", "✘ ne concerne qu'une personne"], ["6 Email : prévenir les autres", "✘ arrive trop tard"],
 ["7 Fusion automatique : mélanger les deux versions", "~ risqué, très complexe"], ["8 File d'attente : traiter les enregistrements un par un", "~ lent, lourd"],
 ["9 Recharger la page toutes les 10 s", "✘ fait perdre ce qu'on tape"], ["10 Afficher la date de dernière modif", "✘ informe seulement"]], [74, 26])}
{H("Pourquoi c'est la meilleure pour FlowTask ?")}
<p class="sm">L'entreprise veut avant tout <b>ne perdre aucune donnée</b>, avec <b>un seul développeur</b>, <b>2 semaines</b> et un <b>budget serré</b>, et une application <b>simple et réactive</b>. Le verrouillage optimiste coche tout : fiable, rapide à coder, ne bloque personne. C'est ce que confirment le vote pondéré (60/70) et la matrice (8,4/10).</p>
""")


# =================================================================== X examen corrigé
X = "X · Examen S1 2026-27 corrigé"
add("X1", X, "Questions de compréhension Q1 à Q4", f"""
<p class="xs muted">Corrigé rédigé à partir des supports du prof (pas un corrigé officiel). Réponses calibrées pour 4-6 lignes.</p>
{Q(1, "Deux contextes en GDP IT où l'analyse SWOT peut être utilisée")}
{A("<p><b>SWOT</b> = Forces / Faiblesses (diagnostic <b>interne</b>) × Opportunités / Menaces (diagnostic <b>externe</b>).</p><p>(1) <b>Phase d'avant-projet / diagnostic stratégique</b> : décider si l'entreprise lance le projet (ses compétences, son budget face au marché et à la concurrence). (2) <b>Choix d'une solution ou d'une technologie</b> : un SWOT par option candidate avant la matrice multicritère (ex. IA, API Open Data, Cloud, IoT dans le projet écoresponsable ; kiosques vs alertes géolocalisées). Autres réponses acceptables : préparer l'analyse des risques (menaces → RBS), bilan / retour d'expérience.</p>")}
{Q(2, "Utilité de la méthode QQOQCP (expérience des mini-projets)")}
{A("<p><b>Qui ? Quoi ? Où ? Quand ? Comment ? Combien ? Pourquoi ?</b> : grille de questionnement pour <b>cadrer un problème ou un besoin</b> de façon complète et factuelle.</p><p>Utilité : définir le <b>problème précis et mesurable</b> avant d'analyser (1re étape du 5 Pourquoi), rédiger le cahier des charges, répartir les responsabilités, ne rien oublier. Exemple FlowTask : <i>Quoi</i> modifications écrasées · <i>Qui</i> 2 utilisateurs sur la même tâche · <i>Où</i> écran d'édition / base · <i>Quand</i> éditions simultanées · <i>Comment</i> update sans vérifier l'état précédent · <i>Combien</i> nombre de pertes, budget 2 semaines · <i>Pourquoi</i> intégrité et confiance.</p>")}
{Q(3, "Rôle d'un facilitateur dans la gestion de projet IT")}
{A("<p><b>Cours (structures)</b> : dans la structure « facilitateur », le gestionnaire <b>n'a pas d'autorité</b> sur les intervenants mais <b>s'assure que la communication et la motivation sont maintenues</b>.</p><p><b>En atelier</b> (brainstorming, VP) : il anime, rappelle l'objectif et les règles (pas de jugement, quantité &gt; qualité), <b>note toutes les idées</b>, gère le temps et la parole, regroupe les idées, reste <b>neutre</b>, désamorce les conflits et conduit le groupe au consensus.</p>")}
{Q(4, "Différence entre un plan d'action et une décomposition WBS")}
{A("<p><b>WBS</b> : décomposition <b>arborescente et statique</b> de tout le travail (projet → lots → tâches), <b>sans le temps</b> ni l'ordonnancement (cours) ; elle doit être complète, non ambiguë, avec des tâches mesurables ; elle sert au PERT, au budget, au choix faire / sous-traiter.</p><p><b>Plan d'action</b> : <b>dynamique</b>, il ordonne les actions <b>dans le temps</b> avec responsables, échéances, ressources, risques et <b>mesures de succès</b> (ex. atelier : 6-8 semaines, 2 devs seniors + architecte, temps de réponse &lt; 200 ms). La WBS dit <b>quoi faire</b> ; le plan dit <b>qui, quand, avec quoi et comment vérifier</b>.</p>")}
""")

add("X2", X, "Questions de compréhension Q5 à Q8", f"""
{Q(5, "Méthode d'évaluation des risques et formule associée")}
{A("<p><b>Matrice de criticité</b> (probabilité × impact, échelle 1 à 5) : <b>Gravité = Impact Coût + Impact Délai + Impact Qualité</b> et <b>Criticité = Gravité (Ic + Id + Iq) × Probabilité</b>.</p><p>La criticité classe le risque en 4 zones : <b>N1</b> acceptables · <b>N2</b> risques projet · <b>N3</b> risques entreprise · <b>N4</b> inacceptables. Ex. : Ic 3 + Id 4 + Iq 2 = gravité 9 ; probabilité 3 → criticité <b>27</b>.</p>")}
{Q(6, "Peut-on utiliser dans une MMC des critères et pondérations différents de ceux de la grille VP ?")}
{A("<p><b>Oui.</b> Les deux outils n'ont pas le même rôle : le <b>VP</b> est un <b>pré-classement rapide</b> (appréciation générale du groupe, coefficients fixés, notes 1-5) ; la <b>MMC</b> est l'outil de <b>décision finale objective</b> : ses critères et ses poids (%) sont tirés de l'<b>orientation stratégique</b> de l'entreprise (budget, délai, compétences).</p><p>Preuve dans le cours : atelier RDV médicaux, VP = Fiabilité, UX, Complexité, Coût, Délai ; MMC = Précision 35 %, Performance 25 %, Maintenabilité 20 %, Coût 10 %, Délai 10 %. Avec des critères identiques, la MMC ne ferait que recopier le VP. Seule condition : rester <b>cohérent avec les objectifs</b> et justifier chaque poids.</p>")}
{Q(7, "Deux scénarios où l'on utilise la conception logigramme en GDP IT")}
{A("<p>(1) <b>Analyser l'existant</b> : représenter le processus actuel pour repérer où il casse (ex. flux d'enregistrement de FlowTask sans contrôle → la cause de l'écrasement apparaît). (2) <b>Concevoir et communiquer la solution retenue</b> : modéliser le nouveau flux pour l'équipe avant de coder (ex. flux du verrouillage optimiste, Étape 4) ; le cours modélise aussi la gestion des risques en logigramme.</p><p>Dans les deux cas le logigramme montre le <b>scénario nominal (succès)</b> et le <b>scénario alternatif (échec / conflit)</b> avec les formes standard : ovale début / fin, rectangle action, losange décision.</p>")}
{Q(8, "En quoi connaître la structure organisationnelle de l'entreprise d'accueil est-il utile ?")}
{A("<p>Le cours distingue les structures <b>fonctionnelle, par projets, facilitateur, coordonnateur, matricielle</b> ; l'<b>autorité du chef de projet</b> varie de nulle (facilitateur) à forte (par projets).</p><p>La connaître permet de savoir <b>qui décide et valide</b>, à qui rendre compte, comment <b>obtenir les ressources</b> (négocier avec les chefs de service en coordonnateur / matricielle), identifier le <b>sponsor</b> et les parties prenantes, adapter la communication et <b>anticiper les conflits de priorités</b> (double hiérarchie en matricielle), donc des risques organisationnels.</p>")}
""")

add("X3", X, "Questions Q9 · Q10 · bonus Q11 (triangle de Karpman)", f"""
{Q(9, "Comment mesure-t-on la gravité d'un risque ? Intérêt de cette mesure")}
{A("<p><b>Gravité = Impact Coût + Impact Délai + Impact Qualité</b> (chaque impact noté, par ex. de 1 à 5). Combinée à la probabilité : <b>Criticité = Gravité × Probabilité</b>.</p><p>Intérêt : <b>hiérarchiser</b> les risques et concentrer le temps et le budget sur les plus graves ; choisir la réponse : <b>éliminer</b> (provisions pour aléas), <b>réduire la probabilité</b> (actions préventives), <b>réduire l'impact</b> coût / délai / performance (actions curatives), transférer (assurance, client, interne), accepter le risque résiduel ; préparer un <b>plan de secours</b> pour les plus graves.</p>")}
{Q(10, "Apport de la capitalisation des données dans la phase de maîtrise des risques")}
{SVG_MAITRISE}
{A("<p>Dans le schéma du cours, la <b>capitalisation</b> clôt la maîtrise (pilotage, transfert, plans de secours et de prévention) et <b>revient alimenter le référentiel / la check-list</b> de l'identification. Apports : les risques deviennent des « <b>risques connus</b> » dès le projet suivant ; meilleures estimations des probabilités et impacts ; <b>parades efficaces réutilisées</b> ; mémoire de l'organisation (moins de dépendance aux personnes) ; <b>amélioration continue</b> (leçons apprises).</p>")}
{Q(11, "Bonus : éviter ou sortir du triangle de Karpman en réunion de projet IT")}
{SVG_KARPMAN}
{A("<p><b>Analyse transactionnelle</b> (E. Berne : états du moi Parent / Adulte / Enfant). Le <b>triangle dramatique</b> (S. Karpman) : <b>Persécuteur</b> (« c'est la faute du dev »), <b>Sauveur</b> (fait le travail des autres), <b>Victime</b> (« on ne peut rien faire ») ; les rôles tournent et bloquent la réunion.</p><p><b>Sortir</b> en parlant depuis l'état <b>Adulte</b> : Persécuteur → <b>assertif</b> (faits + besoin, sans attaque) ; Sauveur → <b>soutien</b> (aide seulement si demandée, fait grandir) ; Victime → <b>responsable</b> (demande, propose une solution). <b>Prévenir</b> : ordre du jour et règles, facilitateur neutre, <b>problèmes et pas personnes</b> (5 Pourquoi : « exclure la recherche de coupables »), décisions objectives (VP / MMC), actions avec responsable et échéance.</p>")}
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
        rows.append([f"{n}<div class='xs muted'>{j}</div>", str(r), str(u), str(s), str(p), f"<b>{tot}</b>"])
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
<p class="xs">Ordre justifié : l'intégrité est « absolue » → 1er ; les 3 contraintes (budget, 2 semaines, 1 développeur) pèsent ensemble → 2e ; l'UX simple → 3e ; la réactivité, déjà bonne pour une application légère → 4e. D'autres chiffres sont acceptés si cet <b>ordre</b> est respecté (NB de l'énoncé).</p>
{H("Mission 4 — notes /10 (analyse comparative) et score")}
{T(["Solution", "C1 40 %", "C2 30 %", "C3 20 %", "C4 10 %", "SCORE /10"], _mmc_rows(), [36, 12, 12, 12, 12, 16], cls="t vt")}
<div class="calc">SCORE = (C1 × 0,40) + (C2 × 0,30) + (C3 × 0,20) + (C4 × 0,10)<br>Sol. 1 : 10×0,4 + 7×0,3 + 7×0,2 + 9×0,1 = 4 + 2,1 + 1,4 + 0,9 = <b>8,40</b><br>Sol. 3 : 9×0,4 + 4×0,3 + 2×0,2 + 3×0,1 = 3,6 + 1,2 + 0,4 + 0,3 = 5,50</div>
<p class="sm"><b>Décision : verrouillage optimiste (8,40)</b>, 1er au VP <b>et</b> à la MMC, avec un écart net (+2,9 sur les suivants, pessimiste et journalisation 5,50). Il garantit l'intégrité, tient en 2 semaines pour un seul développeur et ne bloque pas l'interface.</p>
""")

add("X7", X, "Exercice — Étape 4 : logigramme du verrouillage optimiste", f"""
{SVG_LOGI}
{T(["Point noté", "Ce qu'il faut montrer"], [
 ["Formes standard", "<b>Ovale</b> début / fin · <b>rectangle</b> action · <b>losange</b> décision (une seule question OUI / NON)"],
 ["Fidélité au texte", "Les 4 étapes de l'énoncé dans l'ordre : chargement + version, édition locale, soumission + version, vérification"],
 ["Chemin succès", "Versions égales → mise à jour appliquée, <b>version incrémentée</b> (v5 → v6), confirmation"],
 ["Chemin conflit", "Versions différentes → <b>rejet</b>, message clair + nouvelles données, proposition de <b>reprendre l'édition</b> (boucle)"]], [26, 74])}
<p class="xs"><b>Plus technique (bonus)</b> : la vérification et l'écriture doivent être <b>atomiques</b> : <code>UPDATE tache SET …, version = version + 1 WHERE id = ? AND version = ?</code> ; 0 ligne modifiée = conflit (HTTP 409).</p>
""")

# =================================================================== L lexique — définitions clés (A → Z)
L = "L · Lexique — définitions clés"
add("L1", L, "Projet · organisation · planification · décision (A → Z)", GLOSS([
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

add("L2", L, "Analyse de problème · risques · technique (A → Z)", GLOSS([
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

add("L3", L, "Mots techniques des exercices expliqués simplement (A → Z)", GLOSS([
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
<p class="sm">Le projet est <b>décomposé en phases</b> ; l'ensemble des phases = <b>cycle de vie</b>. Chaque phase se termine par un ou plusieurs <b>livrables</b>, généralement <b>approuvés avant</b> la phase suivante (ex. WBS du cours : Analyse → Conception → Réalisation → Livraison → Maintenance).</p>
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
<p class="sm"><b>Diriger</b> (orientations, fédérer, motiver) · <b>communiquer</b> (écrit / oral, interne / externe, formel / informel, vertical / horizontal, conduite de réunion) · <b>négocier</b> (contenu, coûts, délais, contrats, personnel, ressources) · <b>résoudre des problèmes</b> (causes, symptômes, effets). « La bonne solution peut ne pas être la bonne si elle est prise trop tôt ou trop tard. »</p>
""")

add("B3", "B · Cours condensé", "Outils initiaux : brainstorming · VP · MMC", f"""
{PR("BRAINSTORMING — générer des idées en groupe", [("Définition", "Génération d'idées en groupe, <b>sans jugement immédiat</b>"), ("Quand", "Phases initiales : idée, conception, résolution de problème bloquant"),
 ("Étapes", "(1) définir le problème · (2) fixer les règles : liberté, pas de jugement, <b>quantité &gt; qualité</b> · (3) idéation : le <b>facilitateur note tout</b> · (4) regrouper, évaluer, affiner"), ("Avantages", "Créativité collective, beaucoup d'idées vite, innovation")])}
{PR("VOTE PONDÉRÉ (VP) — prioriser", [("Définition", "Chaque participant attribue des <b>points / poids</b> aux options selon leur importance"), ("Quand", "<b>Après le brainstorming</b> : prioriser fonctionnalités, technologies, solutions"),
 ("Étapes", "(1) lister les options · (2) distribuer les points (ex. 5, 10 ou 20 points par personne) · (3) totaliser · (4) discuter des mieux classées"), ("Variante examen", "Notes 1-5 par critère × coefficient (ex. ×5, ×4, ×3, ×2), puis somme"), ("Avantages", "Rapide, implique toute l'équipe, consensus, gère les conflits")])}
{PR("MATRICE MULTICRITÈRE (MMC, grille de benchmarking) — décider", [("Définition", "Comparer des options selon <b>plusieurs critères pondérés</b> ; score total pondéré"),
 ("Étapes", "(1) options · (2) critères (coût, performance, maintenance, support…) · (3) <b>poids</b> (ex. 40/30/20/10 %) · (4) noter chaque option (1-5 ou 1-10) · (5) <b>Σ note × poids</b>"),
 ("Exemple cours", "Cache 10 min : 8×0,30 + 7×0,25 + 9×0,20 + 6×0,25 = <b>7,45</b> · appels parallèles = <b>7,65</b>"), ("Avantages", "Structurée, multi-dimensionnelle, décision objective et justifiable")])}
{T(["", "Vote pondéré", "Matrice multicritère"], [["Rôle", "Prioriser, pré-sélectionner", "Choisir objectivement"], ["Critères / poids", "Simples, donnés", "Issus de la stratégie, en %"], ["Notes", "1-5 (ou points)", "1-10 (ou 1-5)"], ["Place", "Après brainstorming", "Après le VP, avant la conception"]], [20, 40, 40])}
""")

add("B4", "B · Cours condensé", "Analyse SWOT · 5 Pourquoi · chaîne de décision", f"""
<div class="mq"><div class="m"><b class="l">S — Forces (interne)</b>Que faites-vous mieux ? Avantage concurrentiel, réputation, brevet, expérience</div><div class="s"><b class="l">W — Faiblesses (interne)</b>Manque de ressources, moyens financiers / humains, fidélité clients, communication</div>
<div><b class="l">O — Opportunités (externe)</b>Marché en progrès, besoins non satisfaits, partenariats, tendances, technologie</div><div class="w"><b class="l">T — Menaces (externe)</b>Concurrence, nouveaux entrants, juridique, technologie qui freine</div></div>
<p class="sm">Outil de <b>diagnostic stratégique</b> (interne : chaîne de valeur, benchmarking, culture ; externe : <b>PESTEL</b>, <b>5 forces de Porter</b>). Utilité : croiser interne et externe pour décider. <b>Limites</b> : termes flous, à ne pas utiliser seul, investissement élevé, frontière interne / externe pas toujours évidente, concurrents sous-estimés. Conseils : être réaliste, point de vue des clients et parties prenantes, refaire régulièrement, synthétiser.</p>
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
<p class="xs">Le prof justifie chaque ligne par le contexte (« système critique pour la santé ») et clôt par une <b>revue de projet et leçons apprises</b> = capitalisation.</p>
""")

# =================================================================== V sujet probable v2
V = "V · Sujet probable v2 + corrigé"
add("V1", V, "Sujet probable — même moule, nouveau cas", f"""
{H("I. Questions de compréhension (10 + bonus)")}
{OL(["Définissez un projet et citez ses trois critères de réussite.", "Citez les trois piliers d'un projet et donnez un exemple IT pour chacun.", "Quelle différence entre une structure « facilitateur » et une structure « coordonnateur » ?",
 "Quelles sont les règles d'une séance de brainstorming et le rôle de celui qui l'anime ?", "Expliquez le principe des 5 Pourquoi. Comment valide-t-on une cause racine ?",
 "Distinguez diagnostic interne et externe dans une analyse SWOT. Citez deux limites du SWOT.", "Construisez la RBS de 6 risques d'un projet web (4 catégories).",
 "Un risque a Ic = 2, Id = 4, Iq = 3 et une probabilité de 3. Calculez sa criticité et proposez une réponse.", "Quelles sont les quatre stratégies de traitement d'un risque (cours) ?",
 "Pourquoi le VP ne suffit-il pas pour choisir une solution technique ?", "<b>Bonus</b> : décrivez les trois états du moi en analyse transactionnelle et leur intérêt en réunion."])}
{H("II. Exercice applicatif — « PayLink » (paiement en ligne)")}
<p class="sm"><b>Problème</b> : 3 % des clients sont <b>débités deux fois</b> pour la même commande. Quand la banque répond lentement (&gt; 10 s), l'application mobile renvoie automatiquement la requête et le serveur la traite comme un nouveau paiement. Équipe : 2 développeurs, délai 3 semaines, la <b>confiance des clients</b> est la priorité absolue, coût d'infrastructure à maîtriser.</p>
{T(["Étape", "Mission"], [["1", "<b>5 Pourquoi</b> : trouvez la cause racine"], ["2", "Classez les 8 solutions : 1 clé d'idempotence · 2 désactiver le bouton · 3 supprimer le retry automatique · 4 remboursement manuel · 5 contrainte d'unicité en base · 6 timeout porté à 60 s · 7 file de messages « exactly-once » · 8 message « ne cliquez pas deux fois »"],
 ["3", "<b>Vote pondéré</b> : Fiabilité ×5, Expérience client ×4, Simplicité ×3, Coût ×2 (notes 1-5)"], ["4", "<b>MMC</b> : 4 critères tirés du contexte + poids (total 100 %), notes /10"],
 ["5", "<b>WBS</b> de la solution retenue + <b>RBS</b> de ses risques"]], [10, 90])}
<p class="xs">Corrigé : V2 (questions), V3 (5 Pourquoi, tri, VP), V4 (MMC, WBS, RBS).</p>
""")

add("V2", V, "Corrigé — questions de compréhension", f"""
{T(["Q", "Réponse attendue (mots du cours)"], [
 ["1", "Entreprise <b>temporaire</b> (début / fin) pour un résultat <b>unique</b>, objectif spécifique, échéancier et budget. Réussite : <b>délai, coût, performance</b>, ressources utilisées de façon efficace et efficiente."],
 ["2", "<b>Technique</b> (exigences, qualité : tests, sécurité) · <b>fonctionnel</b> (gestion, administration : planning, réunions) · <b>financier</b> (fonds alloués et gérés : budget licences, serveurs)."],
 ["3", "Facilitateur : <b>aucune autorité</b>, maintient communication et motivation. Coordonnateur : rattaché à la <b>direction générale</b>, <b>autorité pour négocier</b> avec les chefs de service."],
 ["4", "Problème défini, liberté, <b>pas de jugement</b>, <b>quantité &gt; qualité</b>, puis regroupement. Le facilitateur note toutes les idées, gère temps et parole, reste neutre."],
 ["5", "Remonter de cause en cause par des « Pourquoi ? » factuels jusqu'à la <b>cause racine</b> ; validation : « si on la supprime, le problème disparaît-il ? » ; traiter la cause, pas le symptôme."],
 ["6", "Interne = forces / faiblesses (ressources, compétences) ; externe = opportunités / menaces (marché, PESTEL, Porter). Limites : termes flous, pas seul, coûteux, frontière interne / externe floue, concurrents sous-estimés."],
 ["7", "Techniques (bugs, intégration API) · organisationnels (budget, délais) · humains (départ d'un dev, manque de formation) · environnementaux (panne serveur, fournisseur indisponible)."],
 ["8", "Gravité = 2 + 4 + 3 = <b>9</b> ; criticité = 9 × 3 = <b>27</b> → risque projet / entreprise selon l'échelle : réduire la probabilité (préventif) et préparer un plan de secours."],
 ["9", "<b>Éliminer</b> (provisions pour aléas) · <b>réduire la probabilité</b> (préventif) · <b>réduire l'impact</b> (curatif) · <b>transférer</b> (assurance, client, interne) ; sinon accepter le risque résiduel."],
 ["10", "Le VP est une appréciation générale avec des coefficients non liés au contexte : une solution simple qui ne résout rien peut bien sortir. La <b>MMC</b> tire critères et poids de la stratégie → décision objective."],
 ["Bonus", "<b>Parent</b> (normatif / nourricier : règles, jugement), <b>Adulte</b> (faits, raisonnement), <b>Enfant</b> (émotions, spontanéité). En réunion : viser des transactions Adulte ↔ Adulte, éviter le triangle de Karpman (X3)."]], [8, 92])}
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
 ("Définitions / lexique", "L1-L3"), ("Glossaire", "L1-L3"), ("Mots techniques (cache, API…)", "L3"), ("Pas à pas (débutant)", "E1-E9"),
 ("Comment faire un vote pondéré", "E3"), ("Comment faire une MMC", "E4"), ("Comment faire une WBS", "E6"), ("Comment évaluer un risque", "E7"),
 ("Comment faire un SWOT", "E8"), ("Comment dessiner un logigramme", "E8"), ("FlowTask expliqué simplement", "E9"), ("Mots de base (projet, livrable…)", "E1"), ("Qui décide (structures)", "E2"),
 ("5 Pourquoi", "B4 C1 V3"), ("Analyse transactionnelle", "X3 V2"), ("Atelier RDV médicaux", "C1-C3"), ("Barème probable", "A1"), ("Brainstorming", "B3 X1"),
 ("Capitalisation", "X3 B6"), ("Cause racine", "B4 C1 X4"), ("Chaîne de décision", "B4 A1"), ("Compétences du chef de projet", "B2"), ("Coordonnateur", "B2 X2"),
 ("Criticité", "X2 B6 M1"), ("Cycle de vie", "B1"), ("Double paiement (PayLink)", "V1-V4"), ("États du moi", "V2"), ("Facilitateur", "X1 B2"),
 ("FlowTask (examen)", "X4-X7"), ("Gravité", "X3 B6"), ("Idempotence", "V3 V4"), ("Karpman", "X3"), ("Logigramme", "X7 B5 X2"),
 ("Matrice de criticité N1-N4", "X2 B6"), ("Matrice multicritère", "X6 B3 C2"), ("Moule du prof", "A1 A2"), ("Parties prenantes", "B1"), ("Piliers (3)", "B1"),
 ("Plan d'action", "X1 B5 C3"), ("PMBOK", "B2"), ("Projet (définition)", "B1"), ("QQOQCP", "X1 B5"), ("Race condition", "X4"),
 ("RBS", "B6 V4"), ("Risques (gestion)", "B6 X3"), ("Sponsor", "B1"), ("Structures organisationnelles", "B2 X2"), ("Sujet probable", "V1"),
 ("SWOT", "X1 B4"), ("Traitement des risques", "X3 B6"), ("Verrouillage optimiste", "X4-X7"), ("Verrouillage pessimiste", "X4"), ("Vote pondéré", "X5 B3 C2"),
 ("VP vs MMC", "X2 B3"), ("WBS", "X1 B5 C3"),
]
