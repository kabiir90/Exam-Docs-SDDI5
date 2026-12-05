# -*- coding: utf-8 -*-
"""Aide-mémoire Méthodes Agiles / SCRUM — A4 paysage = 2 pages A5, noir & blanc. Moteur partagé avec ITIL."""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENGINE = HERE.parents[1] / "ITIL-Aide-Examen" / "build_itil.py"
spec = importlib.util.spec_from_file_location("engine", ENGINE)
eng = importlib.util.module_from_spec(spec)
spec.loader.exec_module(eng)
CSS, T, BOX, UL, OL, H, KEY, CHAIN, PR = eng.CSS, eng.T, eng.BOX, eng.UL, eng.OL, eng.H, eng.KEY, eng.CHAIN, eng.PR
OUT = HERE / "SCRUM_Methodes_Agiles_Aide_Examen.pdf"

P = []


def add(code, group, title, html):
    P.append((code, group, title, html))


def QA(rows, w=(62, 38)):
    """Banque QCM : (question, réponse, justification)."""
    body = "".join(f"<tr><td><b>{i}.</b> {q}</td><td><b>{a}</b><div class='xs muted'>{j}</div></td></tr>" for i, q, a, j in rows)
    return f'<table class="t qa"><colgroup><col style="width:{w[0]}%"><col style="width:{w[1]}%"></colgroup><tr><th>Question</th><th>Réponse · pourquoi</th></tr>{body}</table>'


def SC(rows):
    """Scénarios : (situation, verdict, explication)."""
    body = "".join(f"<tr><td><b>{i}.</b> {s}</td><td class='v'>{v}</td><td>{e}</td></tr>" for i, s, v, e in rows)
    return f'<table class="t sc"><colgroup><col style="width:44%"><col style="width:9%"><col style="width:47%"></colgroup><tr><th>Situation</th><th>Scrum ?</th><th>Explication / qui doit agir</th></tr>{body}</table>'


EXTRA = """
table.qa td,table.sc td{font-size:7.05pt;line-height:1.22;padding:.5mm 1.1mm}
table.sc td.v{text-align:center;font-weight:900;font-size:7.4pt}
.toc a{padding:.05mm 0 !important;font-size:6.9pt !important;line-height:1.08 !important}.toc .c{font-size:7.6pt !important}.toc .grp{margin-top:.5mm !important;padding:.15mm 1.6mm !important;font-size:6.9pt !important}.idx{font-size:6.7pt !important;line-height:1.18 !important}.idx .L{font-size:7.2pt !important;margin-top:.4mm !important}
.gc{display:inline-block;border:.8pt solid #000;font-size:6.2pt;font-weight:900;padding:0 1mm;border-radius:1mm;margin-right:.6mm;vertical-align:.2mm}
"""
GUIDE = '<span class="gc">GUIDE</span>'
COURS = '<span class="gc">COURS</span>'

# =================================================================== A stratégie
add("A1", "A · Stratégie", "Comment le prof pense — règles d'or des QCM", f"""
{H("1. D'où viennent les questions")}
{T(["Source", "Poids probable", "Où dans ce document"], [
 ["<b>Scrum Guide 2020</b> (slides 85-174 = copie quasi mot à mot)", "Très fort", "C, D, E, H, I"],
 ["<b>Ajouts du cours</b> (PO organise la Planning, Sprint 0, 3 phases, PO vs PM, charges du PO)", "Moyen — pièges", "A2, C2, F"],
 ["<b>Manifeste agile</b> (4 valeurs, 12 principes), cascade / V / incrémental", "Moyen", "B1-B3"],
 ["<b>Pratiques complémentaires</b> : US, INVEST, Planning Poker, MoSCoW, Buy a Feature, Starfish, Kanban, Burndown, DoD", "Fort (TP Jira)", "F1-F4"],
 ["<b>Exercices de classe</b> : thermostat, burndown parfait, relier énoncés ↔ événements", "Probable", "F5, G"]], [52, 16, 32])}
{H("2. Les 10 réflexes qui donnent la bonne réponse")}
{OL(["<b>« Qui ? »</b> → Product Backlog / valeur / ordre = <b>PO</b> · Sprint Backlog / comment / estimation = <b>Developers</b> · efficacité / Scrum / obstacles = <b>Scrum Master</b>.",
 "Une réponse qui donne un <b>chef</b>, une <b>sous-équipe</b> (testeurs, BA) ou une <b>hiérarchie</b> dans la Scrum Team est <b>fausse</b>.",
 "Le SM <b>ne commande pas</b>, n'assigne pas les tâches : il <b>coache, facilite, retire les obstacles</b>.",
 "Le PO est <b>une personne</b>, pas un comité ; il peut <b>déléguer</b> mais <b>reste responsable</b>.",
 "Seul le <b>PO</b> peut <b>annuler</b> un Sprint (si l'Objectif de Sprint devient obsolète).",
 "La <b>qualité</b> (DoD) ne baisse <b>jamais</b> ; le <b>périmètre</b> se renégocie avec le PO, pas l'<b>Objectif de Sprint</b>.",
 "Timeboxes (Sprint d'1 mois) : <b>8 h · 15 min · 4 h · 3 h</b> ; Sprint ≤ <b>1 mois</b>.",
 "« Toujours / jamais / obligatoire » → vérifier : Scrum est <b>volontairement incomplet</b> (pas de burndown, user story, poker obligatoires).",
 "<b>Refinement</b> = activité continue, <b>pas un événement</b>. <b>Sprint 0</b>, <b>release</b>, <b>vélocité</b> = pas dans le Guide.",
 "3 artefacts ↔ 3 engagements : PB ↔ <b>Product Goal</b> · SB ↔ <b>Sprint Goal</b> · Increment ↔ <b>Definition of Done</b>."])}
{KEY("En cas de doute entre la formulation du Guide et une formulation « bon sens managérial », choisis le Guide.")}
""")

add("A2", "A · Stratégie", "Guide 2020 vs cours — les écarts qui piègent", f"""
<p class="sm">Si la question cite « le cours » ou reprend une phrase du slide, réponds avec le cours ; si elle cite « le Scrum Guide », réponds avec le Guide. Sans précision : <b>le Guide</b>, sauf pour l'organisateur de la Sprint Planning (le prof a écrit PO).</p>
{T(["Sujet", f"{GUIDE} Scrum Guide 2020", f"{COURS} Slides du prof"], [
 ["Organisateur de la Sprint Planning", "Pas d'organisateur : travail collaboratif de toute la Scrum Team ; le PO prépare les éléments", "« Organisateur : <b>Product Owner</b> ; équipe active, ScrumMaster passif » (sl. 147-148)"],
 ["Sprint 0", "N'existe pas", "« Pas une partie officielle », pratique adaptée (sl. 90-91)"],
 ["Phases", "« Scrum ne connaît pas de phases, seulement des Sprints » (sl. 86)", "3 phases : initiale · série de sprints · terminaison (sl. 89)"],
 ["Release", "Absente du Guide", "Release = plusieurs sprints ; le PO définit l'objectif de release (sl. 92, 114)"],
 ["Rôles", "« <b>Accountabilities</b> » : Developers, PO, SM (pas « Development Team »)", "Parfois « équipe de développement », « rôles »"],
 ["Taille", "Habituellement <b>≤ 10 personnes</b> (PO + SM inclus)", "Idem (sl. 105)"],
 ["Daily Scrum", "Pour les <b>Developers</b> ; structure libre ; plus de « 3 questions »", "« Membres obligatoirement présents = Developers » (sl. 108)"],
 ["Sprint Backlog — tâches assignées", "Les Developers s'auto-gèrent (qui fait quoi)", "« Les membres se voient attribuer des responsabilités » (sl. 144)"],
 ["Estimation du Sprint Backlog", "Taille des PBI : par les <b>Developers</b>", "Tâches estimées en heures par l'équipe (sl. 144)"],
 ["Vélocité / burndown", "Pratiques complémentaires, non obligatoires", "Burndown, CFD, Kanban présentés comme pratiques"],
 ["PO vs Product Manager", "Absent", "PO = quoi/comment immédiat ; PM = pourquoi/quand long terme (sl. 121-124)"],
 ["Charge du PO (exemple)", "Absent", "Planning max 8 h · Review max 4 h · Rétro max 3 h (sl. 115)"]], [20, 40, 40])}
{KEY("Retiens les mots exacts du Guide : self-managing (autogérée), cross-functional (pluridisciplinaire), accountable (responsable), Increment « utilisable ».")}
""")

# =================================================================== S  DS1 2025-2026 corrigé
add("S1", "S · DS1 2025-26 corrigé", "Ex.1 — Q1 changement · Q2 incrémental vs cascade · Q3", f"""
<p class="xs muted">DS n°1, 1er semestre 2025-2026 · Méthodes Agiles : Scrum · 2 h · SDDI-5 · Pr. Said NOUH · documents autorisés.</p>
<div class="q">Q1. En développement logiciel, il faut anticiper le changement, pourquoi ?</div>
<div class="ans">{UL([
 "<b>Les besoins ne sont presque jamais stables ni complets au départ</b> : le client découvre souvent ce qu'il veut en voyant le produit ; il est « très difficile de décrire la totalité du logiciel depuis le début ».",
 "<b>L'environnement évolue vite</b> : marché, concurrence, réglementation, technologies (un logiciel peut devenir dépassé rapidement).",
 "<b>Le coût d'un changement augmente avec l'avancement</b> : une erreur découverte tard se propage aux étapes suivantes (correction coûteuse, effets de bord).",
 "<b>Le logiciel est complexe et invisible</b> : une petite modification peut avoir des conséquences critiques ; on ne peut pas tout tester ni tout prévoir.",
 "<b>Crise du logiciel</b> (Garmisch 1968) : dépassements de budget et de délais, logiciels ne satisfaisant pas le besoin → cause majeure : le changement non anticipé.",
 "<b>Comment l'anticiper</b> : cycles courts itératifs et incrémentaux, feedback fréquent du client, architecture évolutive, tests automatisés, backlog ordonné qui peut changer (valeur 4 du Manifeste, principe 2)."])}</div>
<div class="q">Q2. Comment la construction incrémentale diffère-t-elle de la cascade ?</div>
{T(["Critère", "Cascade", "Incrémental"], [
 ["Déroulement", "Phases séquentielles une seule fois ; une phase démarre quand la précédente est finie", "Produit découpé en <b>incréments</b> ; chaque incrément passe par analyse → conception → code → test"],
 ["Livraison", "Un seul produit final, à la fin", "Version utilisable <b>rapidement</b> (noyau), puis enrichie"],
 ["Visibilité client", "Effet tunnel : le client voit le produit à la fin", "Le client voit et teste chaque incrément"],
 ["Risques", "Découverts tard (tests et intégration à la fin)", "Découverts <b>tôt</b>, parties importantes testées plus longtemps"],
 ["Changement", "Coûteux, refaire le processus", "Exigences ajoutables entre incréments"],
 ["ROI", "À la fin", "<b>Rapide</b>"],
 ["Exemple", "Logiciel de ventes livré complet en fin de projet", "Inc.1 authentification → Inc.2 panier → Inc.3 facture"]], [16, 40, 44])}
<div class="q">Q3. Caractéristique clé de l'approche Agile ? → <b>B</b></div>
<div class="ans sm"><b>B. Livraison rapide et fréquente de logiciels fonctionnels</b> (principes 1, 3, 7). A faux : planification fréquente mais <b>courte</b>. C faux : documentation juste suffisante (valeur 2). D faux : le Manifeste valorise les individus <b>et leurs interactions</b> et la <b>collaboration</b> — il ne les oppose pas.</div>
""")

add("S2", "S · DS1 2025-26 corrigé", "Ex.1 — Q4 les 4 valeurs du Manifeste expliquées", f"""
<p class="sm">Règle de rédaction : pour chaque valeur → <b>sens</b> + <b>pourquoi</b> + <b>exemple concret</b>. Préciser que l'élément de droite <b>garde de la valeur</b> : on privilégie celui de gauche.</p>
{T(["Valeur", "Explication", "Exemple concret"], [
 ["<b>V1</b> Individus et interactions plus que processus et outils", "Ce sont les personnes et leur communication qui créent la valeur. Une équipe motivée qui communique bien réussit mieux qu'une équipe qui applique un processus rigide. Les processus et outils restent utiles mais au service de l'équipe.", "Un développeur bloqué va voir directement le PO au lieu d'ouvrir un ticket et d'attendre ; Daily Scrum."],
 ["<b>V2</b> Logiciels opérationnels plus que documentation exhaustive", "L'équipe se concentre sur la production de fonctionnalités qui marchent ; la documentation est réduite à l'essentiel (vision, besoins, spécifications techniques utiles), avec des modèles simples.", "À la fin de chaque Sprint, on montre un Increment qui fonctionne plutôt qu'un dossier de 200 pages."],
 ["<b>V3</b> Collaboration avec les clients plus que négociation contractuelle", "Le client est un partenaire impliqué à chaque itération ; ses retours guident le produit. Le contrat existe mais n'empêche pas d'ajuster.", "Le client assiste à chaque Sprint Review et réordonne les priorités avec le PO."],
 ["<b>V4</b> Adaptation au changement plus que suivi d'un plan", "Tout change (besoins, technologie, marché). On planifie court (2 semaines à 1 mois) : détaillé pour la semaine, vague au-delà. Un nouveau besoin est une opportunité de valeur, pas un obstacle.", "Le PO ajoute au Product Backlog une fonctionnalité demandée par le marché et la place en tête pour le prochain Sprint."]], [24, 48, 28])}
{KEY("Phrase de conclusion à écrire : « Le Manifeste ne rejette pas les éléments de droite ; il donne davantage de valeur à ceux de gauche. »")}
<p class="xs muted">Contexte à citer en introduction : Manifeste agile, février 2001, Snowbird (Utah), 17 experts, réaction aux méthodes lourdes (cascade, RUP), défendu par l'Agile Alliance.</p>
""")

PRINC = [
 ("P1 Satisfaire le client est la priorité", "Livrer rapidement et régulièrement des fonctionnalités à forte valeur ; raccourcir le temps entre le besoin et l'utilisation.", "Mettre en ligne la recherche produit dès le Sprint 1."),
 ("P2 Accueillir les demandes de changement", "Le changement, même tard, est positif : mieux vaut se tromper tôt et corriger vite.", "Nouvelle loi de paiement → story ajoutée au backlog."),
 ("P3 Livrer souvent des versions opérationnelles", "Itérations courtes (2-3 semaines), livrer et tester les nouvelles fonctionnalités à chaque fin d'itération ; abandonner le Gantt d'un an.", "Un Increment Done tous les 15 jours."),
 ("P4 Coopération permanente client / équipe", "Utilisateurs et développeurs travaillent ensemble quotidiennement ; l'agilité construit un pont entre leurs « langages ».", "Le PO répond chaque jour aux questions des devs."),
 ("P5 Projets autour d'individus motivés", "Confiance et transparence ; ne pas contrôler étroitement, laisser l'équipe faire ce qu'elle sait faire.", "Pas de micro-management ; suivi par les résultats du Sprint."),
 ("P6 Conversation en face à face", "Moyen le plus efficace de transmettre l'information ; moins de comptes rendus et de documents.", "Équipe dans le même espace ; Daily Scrum."),
 ("P7 Mesurer l'avancement en fonctionnalités", "La progression = logiciel opérationnel, pas tâches cochées ou temps passé.", "Avancement = stories Done montrées en Review."),
 ("P8 Rythme soutenable et constant", "Éviter fatigue et heures supplémentaires qui dégradent la qualité ; petites tâches pour garder la motivation.", "Pas de « rush » permanent en fin de Sprint."),
 ("P9 Excellence technique et conception", "La rigueur technique (code propre, tests, bon design) rend le changement plus facile.", "Revue de code et refactoring dans la DoD."),
 ("P10 Favoriser la simplicité", "L'art de minimiser le travail inutile : documentation simple, pas de réunions parasites.", "Ne pas développer une option que personne n'a demandée."),
 ("P11 Responsabiliser les équipes", "Équipes auto-organisées / autonomes : décisions rapides ; meilleures architectures émergentes.", "Les devs décident eux-mêmes comment réaliser les stories."),
 ("P12 Ajuster régulièrement son fonctionnement", "Amélioration continue : à intervalles réguliers, l'équipe réfléchit et s'adapte.", "Sprint Retrospective (Starfish) à chaque fin de Sprint."),
]
add("S3", "S · DS1 2025-26 corrigé", "Ex.1 — Q5 les 12 principes expliqués brièvement",
    T(["Principe (intitulé du DS)", "Explication brève", "Exemple"], [[f"<b>{a}</b>", b, c] for a, b, c in PRINC], [27, 47, 26])
    + KEY("« Brièvement » = 1 phrase d'explication + 1 exemple par principe. 12 × 2 lignes suffisent ; ne recopie pas le slide."))

add("S4", "S · DS1 2025-26 corrigé", "Ex.2 — Q1 les 3 rôles et les 3 artefacts", f"""
<p class="sm"><b>Introduction :</b> Scrum est un framework léger pour des problèmes complexes ; il définit 3 responsabilités (rôles), 3 artefacts et 5 événements — 11 éléments.</p>
{T(["Rôle", "Explication"], [
 ["<b>Product Owner</b>", "Responsable de <b>maximiser la valeur</b> du produit. Gère le Product Backlog : définit et communique l'<b>Objectif de Produit</b>, crée et communique les éléments, les <b>ordonne</b>, garantit la transparence du backlog. Une seule personne (pas un comité) ; représente clients et parties prenantes ; seul à pouvoir annuler un Sprint."],
 ["<b>Developers</b>", "Membres qui <b>créent l'Increment</b> à chaque Sprint. Responsables du <b>Sprint Backlog</b> (plan), de la qualité via la <b>Definition of Done</b>, d'adapter leur plan chaque jour vers l'Objectif de Sprint, de se tenir mutuellement responsables. Autogérés, pluridisciplinaires, sans sous-équipes."],
 ["<b>Scrum Master</b>", "Responsable de la <b>mise en place de Scrum</b> et de l'<b>efficacité de l'équipe</b>. Leader au service : coache l'autogestion, <b>supprime les obstacles</b>, s'assure que les événements ont lieu et respectent leur timebox, aide le PO (techniques de backlog) et l'organisation (adoption de Scrum). N'est pas un chef."]], [18, 82])}
{T(["Artefact", "Explication", "Engagement"], [
 ["<b>Backlog de produit</b>", "Liste <b>ordonnée et émergente</b> de tout ce qui est nécessaire pour améliorer le produit (fonctionnalités, corrections, améliorations) ; <b>seule source de travail</b> de l'équipe ; géré par le PO, affiné en continu.", "<b>Objectif de Produit</b>"],
 ["<b>Backlog de sprint</b>", "Objectif de Sprint (pourquoi) + éléments du Product Backlog choisis (quoi) + plan d'action (comment) ; créé à la Sprint Planning <b>par et pour les Developers</b>, mis à jour pendant le Sprint.", "<b>Objectif de Sprint</b>"],
 ["<b>Incrément</b>", "Résultat concret et <b>utilisable</b> du travail, qui s'ajoute aux précédents et respecte la <b>Definition of Done</b> ; plusieurs possibles par Sprint ; présenté en Sprint Review.", "<b>Definition of Done</b>"]], [18, 62, 20])}
<p class="sm">Exemple fil rouge (TP Jira e-commerce) : PO = responsable du site · Product Backlog = stories « rechercher un produit », « gérer le panier »… · Sprint Backlog = « Objectif : permettre d'acheter un produit » + 3 stories + tâches · Incrément = recherche + panier en ligne, testés.</p>
""")

add("S5", "S · DS1 2025-26 corrigé", "Ex.2 — Q1 les 5 événements · Q2 les 3 piliers", f"""
{T(["Événement", "Explication", "Timebox (1 mois)"], [
 ["<b>Sprint</b>", "Itération de durée fixe (≤ 1 mois) qui <b>contient tous les autres événements</b> ; produit un Increment ; le suivant commence immédiatement. Objectif de Sprint protégé, qualité jamais réduite.", "≤ 1 mois"],
 ["<b>Planification de sprint</b>", "Lance le Sprint : <b>pourquoi</b> (Objectif de Sprint), <b>quoi</b> (éléments choisis par les Developers), <b>comment</b> (plan). Produit le Sprint Backlog. Toute la Scrum Team.", "8 h"],
 ["<b>Scrum quotidien</b>", "Réunion des <b>Developers</b>, même heure et lieu : inspecter la progression vers l'Objectif de Sprint et adapter le plan des 24 h suivantes ; identifier les obstacles. Pas de résolution de problèmes.", "15 min"],
 ["<b>Revue de sprint</b>", "Inspection de l'<b>Increment</b> avec les <b>parties prenantes</b> ; session de travail (démo du produit réel + feedback) ; résultat : <b>Product Backlog ajusté</b>.", "4 h"],
 ["<b>Rétrospective de sprint</b>", "La Scrum Team inspecte <b>sa façon de travailler</b> (personnes, interactions, processus, outils, DoD) et décide d'améliorations ; <b>conclut</b> le Sprint.", "3 h"]], [19, 66, 15])}
<div class="q">Q2. Les 3 piliers dans le contexte du développement logiciel</div>
{T(["Pilier", "Explication", "Exemples en développement logiciel"], [
 ["<b>Transparence</b>", "Le travail et le processus sont <b>visibles et compris</b> de la même façon par ceux qui font et ceux qui reçoivent. Sans transparence, l'inspection est trompeuse.", "Product Backlog partagé dans Jira, tableau To Do / Doing / Done, burndown affiché, <b>Definition of Done</b> commune, bugs visibles"],
 ["<b>Inspection</b>", "Vérifier <b>fréquemment</b> les artefacts et la progression pour détecter les écarts, grâce aux 5 événements. L'inspection permet l'adaptation.", "Daily Scrum (progression), Sprint Review (Increment avec le client), Rétrospective (processus), revues de code, tests automatisés"],
 ["<b>Adaptation</b>", "Ajuster <b>le plus vite possible</b> le processus ou le produit quand un écart est détecté ; plus facile si l'équipe est autonome.", "Réordonner le backlog après la Review, replanifier au Daily, renforcer la DoD après la Rétro, refactoring"]], [15, 42, 43])}
<p class="sm"><b>Conclusion à écrire :</b> les trois piliers sont liés — <i>transparence → inspection → adaptation</i> — et forment le contrôle empirique de Scrum : décider à partir de ce qui est observé, pas de prévisions figées (exercice du thermostat).</p>
""")

# =================================================================== P  DS2 probable
add("P1", "P · DS2 probable", "Analyse du DS1 — sa stratégie et ce qui peut changer", f"""
{H("Ce que le DS1 révèle")}
{T(["Observation", "Conséquence pour le DS2"], [
 ["<b>100 % cours</b>, aucune étude de cas longue", "Le DS2 reprendra des slides <b>non encore interrogées</b>"],
 ["Il <b>donne la liste</b> (4 valeurs, 12 principes, 11 éléments, 3 piliers) et demande « expliquer »", "Barème = <b>définition + rôle + exemple</b> pour chaque item"],
 ["Il utilise <b>ses propres intitulés</b> (slide 55 pour les principes) et le mot « <b>rôles</b> »", "Réutiliser ses mots exacts dans la réponse"],
 ["1 seul QCM (Q3) avec distracteurs sur la documentation / planification", "QCM courts avec justification attendue"],
 ["Ex.1 = génie logiciel + Manifeste ; Ex.2 = framework Scrum", "DS2 probable : <b>pratiques complémentaires + Scrum Guide détaillé + application</b>"],
 ["Documents autorisés", "Il ne teste pas la mémoire : il teste la <b>clarté</b> et les <b>exemples</b>"]], [48, 52])}
{H("Parties du cours non interrogées au DS1 (cibles du DS2)")}
<p class="sm">Modèle en V · itératif vs incrémental (Mona Lisa) · complexité (Stacey, thermostat) · Lean · 5 valeurs · Scrum Team (taille, autogestion, pluridisciplinarité) · PO vs Product Manager · vision produit (Elevator Pitch, OmniDrive) · Sprint 0, release · thèmes de la Planning · Objectif de Produit / Sprint / DoD (engagements) · DoD (exemple bibliothèque) · <b>user story + critères + INVEST</b> · <b>Planning Poker</b> · <b>MoSCoW</b> · <b>Buy a Feature (calcul)</b> · burndown (exercice) · Kanban · Starfish · agenda de Review · 1-2-4-All · relier énoncés ↔ événements · <b>TP Jira e-commerce</b>.</p>
{H("Variantes possibles des questions du DS1 (s'il change)")}
{T(["Question DS1", "Variante probable", "Où"], [
 ["Anticiper le changement", "Pourquoi les méthodes classiques échouent ? (tunnel, rigidité, risques tardifs)", "B1, P4"],
 ["Incrémental vs cascade", "Cascade vs V · itératif vs incrémental · agile vs classique", "B1, P4"],
 ["Expliquer les 4 valeurs", "Associer des situations aux valeurs", "S2, P5"],
 ["Expliquer les 12 principes", "Quel principe est violé dans cette situation ?", "S3, P5"],
 ["Expliquer les 11 éléments", "Qui fait quoi ? · engagements des artefacts · timeboxes", "C3, D1, E1"],
 ["3 piliers", "5 valeurs Scrum · lien piliers ↔ événements", "B3, P4"]], [26, 56, 18])}
""")

add("P2", "P · DS2 probable", "Sujet probable DS2 (2 h, documents autorisés)", f"""
<div class="box"><div class="bt">Exercice 1 — Questions de cours (6 pts)</div>
{OL(["Quelle est la différence entre une approche <b>itérative</b> et une approche <b>incrémentale</b> ? Donner un exemple.",
 "Expliquer pourquoi Scrum est adapté aux problèmes <b>complexes</b> (matrice de complexité).",
 "Citer et expliquer les <b>5 valeurs</b> de Scrum.",
 "Quelle est la différence entre un <b>Product Owner</b> et un <b>Product Manager</b> ?",
 "Associer à chaque artefact son <b>engagement</b> et l'expliquer.",
 "Qu'est-ce que la <b>Definition of Done</b> ? Que se passe-t-il si un élément ne la respecte pas ?"])}</div>
<div class="box"><div class="bt">Exercice 2 — Pratiques sur le projet e-commerce du TP Jira (8 pts)</div>
{OL(["Rédiger la <b>vision produit</b> du site au format Elevator Pitch.",
 "Rédiger 3 user stories complètes (format + critère d'acceptation « Étant donné… lorsque… alors… ») : recherche de produits, panier, paiement.",
 "La story « En tant qu'administrateur, je veux gérer tout le site » respecte-t-elle INVEST ? Corriger.",
 "Classer ces stories avec <b>MoSCoW</b> : recherche par nom · panier · paiement en ligne · avis produits · liste de souhaits · programme de fidélité · filtres par taille/couleur.",
 "Décrire le déroulement du <b>Planning Poker</b> pour estimer la story « panier ».",
 "<b>Buy a Feature</b> : 5 features à 40, 120, 60, 200, 80 DH, 3 participants. Combien donner à chacun ? Quelle feature exige une coalition ?"])}</div>
<div class="box"><div class="bt">Exercice 3 — Situations (6 pts) : Scrum ou pas ? Qui doit agir ?</div>
{OL(["Le Scrum Master répartit les tâches du Sprint Backlog entre les développeurs.",
 "Au milieu du Sprint, le directeur demande d'ajouter une fonctionnalité urgente qui change l'objectif du Sprint.",
 "Les développeurs n'ont pas fini les tests d'une story ; ils veulent la montrer quand même en Sprint Review.",
 "Le burndown de l'équipe suit parfaitement la ligne idéale depuis 5 Sprints.",
 "Le Daily Scrum dure 40 minutes car l'équipe y corrige les bugs.",
 "Relier à la <b>Revue</b> ou à la <b>Rétrospective</b> (ou barrer) : inspecter l'Increment · adapter la DoD · le PO impose la vélocité · adapter le Product Backlog · inspecter les relations dans l'équipe."])}</div>
""")

add("P3", "P · DS2 probable", "Corrigé DS2 — Exercice 1 (cours)", f"""
<div class="ans"><b>1. Itératif vs incrémental.</b> <i>Itératif</i> : on répète un cycle et on <b>affine</b> le produit à chaque itération (Mona Lisa : esquisse → détails). <i>Incrémental</i> : on <b>ajoute</b> un morceau fonctionnel à chaque fois (Mona Lisa peinte partie par partie). Scrum combine les deux : chaque Sprint (itération) produit un Increment. Ex. logiciel de ventes : Sprint 1 authentification, Sprint 2 panier, Sprint 3 facture, chacun amélioré ensuite selon le feedback.</div>
<div class="ans"><b>2. Problèmes complexes.</b> Matrice de Stacey (exigences × technologie) : simple (tout est connu), compliqué (plus de connu que d'inconnu), <b>complexe (plus d'inconnu que de connu)</b>, chaotique. Le développement logiciel est complexe (nombreuses variables : personnes, périmètre, budget, technologie, dépendances, marché…). On ne peut pas tout prévoir : Scrum utilise l'<b>empirisme</b> (transparence, inspection, adaptation) et des Sprints courts pour décider sur des faits observés — comme le thermostat qu'on ajuste en mesurant la température plutôt qu'en prévoyant toutes les variables à 9 h.</div>
<div class="ans"><b>3. Les 5 valeurs.</b> <b>Engagement</b> (atteindre les objectifs, se soutenir) · <b>Concentration</b> (focus sur le travail du Sprint) · <b>Ouverture</b> (transparence sur le travail et les difficultés) · <b>Respect</b> (personnes compétentes et indépendantes) · <b>Courage</b> (faire ce qui est juste, problèmes difficiles). Elles rendent possibles les 3 piliers (confiance et courage).</div>
<div class="ans"><b>4. PO vs Product Manager.</b> PO : rôle Scrum, <b>opérationnel</b>, gère et ordonne le Product Backlog, répond aux développeurs, valide les fonctionnalités → « <b>quoi</b> et <b>comment</b> immédiats ». Product Manager : rôle <b>stratégique</b> (marché, concurrence, rentabilité, roadmap), existe même hors agile → « <b>pourquoi</b> et <b>quand</b> à long terme ». Ils collaborent (ex. décider ensemble d'une fonctionnalité coûteuse mais stratégique).</div>
<div class="ans"><b>5. Engagements.</b> Product Backlog → <b>Objectif de Produit</b> (cible long terme, atteinte ou abandonnée avant la suivante) · Sprint Backlog → <b>Objectif de Sprint</b> (seul but du Sprint, donne cohérence et flexibilité) · Increment → <b>Definition of Done</b> (niveau de qualité requis). Ils renforcent la transparence et le focus et permettent de mesurer le progrès.</div>
<div class="ans"><b>6. DoD.</b> Description formelle de l'état de l'Increment quand il satisfait les mesures de qualité (ex. tests unitaires et d'intégration, revue de code, performance, documentation, validation PO). Dès qu'un élément la respecte, un Increment est né. S'il ne la respecte pas : il n'est <b>ni livré ni présenté</b> en Review et <b>retourne au Product Backlog</b>. DoD ≠ critères d'acceptation (DoD : tous les éléments ; critères : un élément).</div>
""")

add("P4", "P · DS2 probable", "Corrigé DS2 — Exercice 2 (pratiques e-commerce)", f"""
<div class="ans sm"><b>1. Vision (Elevator Pitch).</b> <b>Pour</b> les acheteurs en ligne au Maroc <b>qui souhaitent</b> trouver et acheter rapidement des produits en toute sécurité, <b>notre produit est</b> un site e-commerce <b>qui</b> permet de rechercher, comparer, commander et payer en ligne. <b>À la différence</b> des boutiques physiques et des sites généralistes, <b>il permet</b> des recommandations personnalisées et un suivi de commande en temps réel.</div>
{T(["User story", "Critère d'acceptation"], [
 ["En tant que <b>visiteur</b>, je veux rechercher des produits par nom ou catégorie afin de trouver rapidement ce que je cherche.", "Étant donné que je suis sur l'accueil, lorsque je saisis « chaussures » et lance la recherche, alors la liste des produits correspondants s'affiche."],
 ["En tant qu'<b>utilisateur</b>, je veux ajouter des produits à mon panier afin de préparer ma commande.", "Étant donné que mon panier contient 1 article, lorsque j'ajoute un article, alors il en contient 2 et le total est mis à jour."],
 ["En tant qu'<b>utilisateur</b>, je veux payer ma commande en ligne afin de finaliser mon achat en sécurité.", "Étant donné qu'un panier est validé, lorsque je saisis une carte valide et confirme, alors la commande passe à « payée » et je reçois une confirmation."]], [50, 50])}
<div class="ans sm"><b>3. INVEST.</b> « Gérer tout le site » viole <b>S</b>mall (trop grosse, c'est une epic), <b>E</b>stimable et <b>T</b>estable (pas de critère précis). Découper : « gérer les catégories (ajouter/modifier/supprimer) », « gérer les promotions », « gérer les stocks »…</div>
{T(["Must", "Should", "Could", "Won't (cette fois)"], [["Recherche par nom · panier · paiement en ligne", "Filtres taille / couleur", "Avis produits · liste de souhaits", "Programme de fidélité"]])}
<div class="ans sm"><b>5. Planning Poker (story panier).</b> Le PO présente la story et répond aux questions → chaque Developer choisit <b>en secret</b> une carte Fibonacci (1, 2, 3, 5, 8, 13…) → révélation <b>simultanée</b> (évite l'ancrage) → les estimations la plus haute et la plus basse s'expliquent → on revote jusqu'au <b>consensus</b> (pas la moyenne) → story suivante. Taille = effort + complexité + incertitude, relative aux autres stories.</div>
<div class="ans sm"><b>6. Buy a Feature.</b> Total = 40 + 120 + 60 + 200 + 80 = <b>500 DH</b>. Règle du cours : somme ≈ <b>50-60 % du total</b> répartie → 250 à 300 DH, soit environ <b>90 DH par participant</b> (≈ 270 DH distribués). Méthode « du slide » : 500 ÷ (3 + 1) = <b>125 DH</b> chacun (375 DH, 75 %). Dans les deux cas, la feature à <b>200 DH</b> dépasse le budget d'un participant → elle exige une <b>coalition</b> ; on classe ensuite les features par montant reçu.</div>
""")

add("P5", "P · DS2 probable", "Corrigé DS2 — Exercice 3 (situations)", f"""
{T(["Situation", "Scrum ?", "Correction / qui agit"], [
 ["1. Le SM répartit les tâches", "<b>NON</b>", "Les <b>Developers</b> s'autogèrent (qui fait quoi). Le SM coache l'autogestion. Valeur V1, principe P11."],
 ["2. Fonctionnalité urgente qui change l'objectif en cours de Sprint", "<b>NON</b>", "Aucun changement ne doit mettre en danger l'<b>Objectif de Sprint</b>. Le directeur passe par le <b>PO</b>, qui l'ajoute au Product Backlog pour le prochain Sprint. Si l'objectif devient obsolète, <b>seul le PO</b> peut annuler le Sprint."],
 ["3. Story non testée montrée en Review", "<b>NON</b>", "Ne respecte pas la <b>DoD</b> → ni livrée ni présentée, retour au Product Backlog. La qualité ne baisse jamais (principe P9)."],
 ["4. Burndown parfait depuis 5 Sprints", "<b>Suspect</b>", "Exercice du cours : questionner la <b>transparence</b> (données ajustées ? heures consommées ?). Le SM pose des questions au lieu de féliciter."],
 ["5. Daily de 40 min pour corriger les bugs", "<b>NON</b>", "Timebox <b>15 min</b> ; inspecter la progression et planifier la journée. La correction se fait après, entre les personnes concernées. Le SM aide à recentrer."]], [34, 10, 56])}
{H("6. Relier les énoncés")}
{T(["Revue de sprint", "Rétrospective", "À barrer"], [["Inspecter l'Increment · adapter le Product Backlog", "Adapter la DoD · inspecter les relations dans l'équipe", "Le PO impose la vélocité (les Developers choisissent ce qu'ils peuvent faire)"]], [36, 36, 28])}
{H("Méthode de rédaction qui rapporte les points")}
{UL(["Verdict clair (oui / non) en premier.",
 "Règle du <b>Scrum Guide</b> citée (Objectif de Sprint, DoD, timebox, autogestion…).",
 "<b>Qui</b> doit agir (PO, Developers, SM) et <b>comment</b>.",
 "Lien avec une valeur ou un principe du Manifeste si possible (bonus)."])}
{KEY("Le DS1 récompense les listes expliquées ; le DS2 testera probablement l'application. Prépare la matrice C3 et les scénarios G1-G3.")}
""")

# =================================================================== B fondamentaux
add("B1", "B · Fondamentaux", "Génie logiciel · cascade · V · incrémental · itératif", f"""
<p class="sm"><b>Génie logiciel</b> : méthodes, outils et pratiques pour produire un logiciel conforme aux besoins, de qualité, dans les contraintes économiques. <b>Crise du logiciel</b> (OTAN, Garmisch <b>1968</b>) : dépassements de budget et de délais, besoins non satisfaits, qualité et performance insuffisantes. <b>CQFD</b> = Coût · Qualité · Fonctionnalités · Délai.</p>
{T(["Modèle", "Principe", "Avantages", "Limites / quand l'utiliser"], [
 ["<b>Cascade</b> (Royce, <b>1970</b>)", "Phases séquentielles : besoins → conception → implémentation → test → déploiement → maintenance ; une phase démarre quand la précédente est finie", "Simple, structuré, documenté, facile à suivre", "Produit visible à la fin, risques reportés à la fin, client peu impliqué, changement coûteux. Utile si besoins stables, projet court, technologie maîtrisée"],
 ["<b>Modèle en V</b>", "Extension de la cascade : chaque phase de conception a son test associé (besoins ↔ acceptation, architecture ↔ système/intégration, modules ↔ unitaires)", "Erreurs détectées tôt, qualité, coûts de correction réduits", "Plus coûteux, complexe, plus long. Projets critiques, exigences claires"],
 ["<b>Incrémental</b>", "Produit découpé en incréments (sous-parties fonctionnelles cohérentes) définis a priori ; noyau puis extensions", "Version rapide, ROI rapide, risques réduits, problèmes découverts tôt", "Incréments difficiles à définir ; trop peu → cascade, trop → ingérable ; architecture stable difficile"],
 ["<b>Itératif</b>", "Répétition d'un cycle ; le produit est <b>affiné</b> à chaque itération", "Apprentissage, feedback", "Mona Lisa : itératif = esquisse affinée ; incrémental = morceau par morceau"],
 ["<b>Agile</b>", "Itératif <b>et</b> incrémental, collaboratif, « juste ce qu'il faut de formalisme »", "Adaptation au changement, valeur tôt, client impliqué", "Exige implication du client et équipe autonome"]], [14, 34, 22, 30])}
{H("Agile vs classique (7 points du cours)")}
<p class="sm">① Approche : prédictive/séquentielle vs itérative/incrémentale · ② Flexibilité · ③ Communication régulière et ouverte · ④ Client impliqué tout au long · ⑤ Livraisons fréquentes vs produit final · ⑥ Risques traités au fil de l'eau · ⑦ Plus de code, moins de documentation. <b>Limites du classique</b> : rigidité, <b>effet tunnel</b>, mauvaise communication, levée tardive des risques.</p>
""".replace("①", "(1)").replace("②", "(2)").replace("③", "(3)").replace("④", "(4)").replace("⑤", "(5)").replace("⑥", "(6)").replace("⑦", "(7)"))

add("B2", "B · Fondamentaux", "Manifeste agile : 4 valeurs · 12 principes", f"""
<p class="sm"><b>Février 2001</b>, Snowbird (Utah), <b>17 experts</b>. Les méthodes agiles (XP, Scrum, Crystal, FDD…) existaient avant ; le Manifeste fixe leurs dénominateurs communs. Défendu par l'<b>Agile Alliance</b>. Agilité = un <b>état d'esprit</b> (mindset) + 4 valeurs + 12 principes.</p>
{H("4 valeurs — « X plus que Y » (Y garde de la valeur !)")}
{T(["Nous valorisons davantage…", "…que"], [
 ["<b>Les individus et leurs interactions</b>", "les processus et les outils"],
 ["<b>Des logiciels opérationnels</b>", "une documentation exhaustive"],
 ["<b>La collaboration avec les clients</b>", "la négociation contractuelle"],
 ["<b>L'adaptation au changement</b>", "le suivi d'un plan"]], [55, 45])}
{H("12 principes")}
{OL(["Satisfaire le client en livrant <b>rapidement et régulièrement</b> des fonctionnalités à forte valeur.",
 "<b>Accueillir le changement</b>, même tard dans le projet.",
 "Livrer fréquemment un logiciel opérationnel (quelques semaines à quelques mois, le plus court possible).",
 "Utilisateurs (ou représentants) et développeurs travaillent ensemble <b>quotidiennement</b>.",
 "Réaliser les projets avec des <b>personnes motivées</b> ; leur faire confiance.",
 "Le <b>dialogue en face à face</b> est la méthode la plus efficace.",
 "Un <b>logiciel opérationnel</b> est la principale mesure d'avancement.",
 "Rythme de développement <b>soutenable</b> et constant.",
 "Attention continue à l'<b>excellence technique</b> et à une bonne conception.",
 "<b>Simplicité</b> = l'art de minimiser la quantité de travail inutile.",
 "Les meilleures architectures, spécifications et conceptions émergent d'<b>équipes auto-organisées</b>.",
 "À intervalles réguliers, l'équipe <b>réfléchit et ajuste</b> son comportement."])}
{KEY("Piège : « Agile = pas de documentation / pas de plan » → FAUX. On valorise PLUS le logiciel et l'adaptation, sans rejeter la doc ni le plan.")}
""")

add("B3", "B · Fondamentaux", "Complexité · empirisme · Lean · piliers · valeurs", f"""
{H("Pourquoi Scrum ? La complexité (matrice de Stacey)")}
{T(["Zone", "Définition", "Approche"], [["Simple", "Tout est connu", "Processus défini"], ["Compliqué", "Plus de connu que d'inconnu", "Expertise, analyse"], ["<b>Complexe</b>", "Plus d'inconnu que de connu", "<b>Empirisme → Scrum</b>"], ["Chaotique", "On sait très peu", "Agir d'abord"]], [18, 47, 35])}
<p class="sm"><b>Exercice thermostat</b> : impossible de prévoir toutes les variables (personnes, météo, isolation…) à 9 h → solution <b>empirique</b> : rendre la température <b>visible</b> (transparence), la <b>mesurer</b> souvent (inspection), <b>ajuster</b> chauffage/clim (adaptation).</p>
{H("Fondements")}
<p class="sm">Scrum repose sur l'<b>empirisme</b> (connaissance issue de l'expérience, décisions fondées sur des faits observés) et la <b>pensée Lean</b> (éliminer le gaspillage, focaliser sur la valeur). Approche <b>itérative et incrémentale</b> pour optimiser la prévisibilité et contrôler le risque.</p>
<p class="sm"><b>Lean (6 idées du cours)</b> : éliminer le gaspillage · focalisation sur la valeur · flux continu · amélioration continue · autonomie des équipes · juste-à-temps (origine : Toyota).</p>
{H("3 piliers de l'empirisme")}
{T(["Pilier", "Sens", "Phrase clé du Guide"], [
 ["<b>Transparence</b>", "Le processus et le travail sont visibles pour ceux qui font et ceux qui reçoivent", "« La transparence permet l'inspection. L'inspection sans transparence est trompeuse/inefficace. »"],
 ["<b>Inspection</b>", "Inspecter fréquemment artefacts et progression ; cadence = les 5 événements", "« L'inspection permet l'adaptation. Une inspection sans adaptation est inutile. »"],
 ["<b>Adaptation</b>", "Ajuster dès qu'un écart est détecté, le plus vite possible", "Plus difficile si l'équipe n'est pas autonome / autogérée"]], [17, 40, 43])}
{H("5 valeurs Scrum")}
<p><b>Engagement · Concentration (Focus) · Ouverture · Respect · Courage</b>. <span class="sm">Engagement : atteindre les objectifs et se soutenir · Focus : le travail du Sprint · Ouverture : sur le travail et les défis · Respect : personnes compétentes et indépendantes · Courage : faire ce qui est juste, travailler sur des problèmes difficiles.</span></p>
{KEY("Piliers (3) ≠ valeurs (5) ≠ valeurs du Manifeste (4). Les QCM mélangent souvent les trois listes.")}
""")

# =================================================================== C équipe
add("C1", "C · Scrum Team", "La Scrum Team et les Developers", f"""
{BOX("Définition", "Scrum = <b>framework léger</b> qui aide personnes, équipes et organisations à générer de la valeur grâce à des solutions adaptatives pour des problèmes complexes. <b>Simple, volontairement incomplet</b>. Nom : <b>rugby</b> (Takeuchi & Nonaka, 1986).")}
{H("Scrum Team = 1 Product Owner + 1 Scrum Master + Developers")}
{UL(["Petite équipe, <b>pas de sous-équipes, pas de hiérarchie</b> ; un seul objectif à la fois : l'<b>Objectif de Produit</b>.",
 "<b>Pluridisciplinaire</b> (cross-functional) : toutes les compétences pour créer de la valeur à chaque Sprint.",
 "<b>Autogérée</b> (self-managing) : décide en interne <b>qui fait quoi, quand et comment</b>.",
 "Taille : <b>habituellement 10 personnes ou moins</b>. Trop grande → plusieurs Scrum Teams sur le <b>même produit</b>, partageant <b>même Product Goal, même Product Backlog, même PO</b>.",
 "Responsable de <b>toutes les activités liées au produit</b> : collaboration avec les parties prenantes, vérification, maintenance, exploitation, expérimentation, R&D.",
 "<b>Toute la Scrum Team</b> est responsable de créer un Increment de valeur et utile à chaque Sprint."])}
{PR("DEVELOPERS — engagés à créer tout aspect d'un Increment utilisable à chaque Sprint", [
 ("Responsables de", "(1) Créer le plan du Sprint, le <b>Sprint Backlog</b> · (2) Inculquer la qualité en respectant la <b>Definition of Done</b> · (3) <b>Adapter leur plan chaque jour</b> vers l'Objectif de Sprint · (4) Se tenir <b>mutuellement responsables</b> en tant que professionnels"),
 ("Décident", "<b>Comment</b> transformer les PBI en Increment (personne d'autre, même pas le SM) · le <b>dimensionnement</b> (taille) des PBI · combien prendre dans le Sprint"),
 ("Daily Scrum", "Événement <b>des Developers</b> (eux seuls obligatoires)"),
 ("Spécialités", "Compétences spécialisées possibles (test, UX…), mais <b>titre unique : Developer</b> et responsabilité <b>collective</b>")])}
{KEY("« Développeur » dans Scrum ≠ programmeur : un testeur, un designer ou un analyste de l'équipe est un Developer.")}
""")

add("C2", "C · Scrum Team", "Product Owner — maximiser la valeur", f"""
{PR("PRODUCT OWNER — responsable de maximiser la valeur du produit", [
 ("Product Backlog", "Gestion efficace : (1) développer et communiquer explicitement l'<b>Objectif de Produit</b> · (2) créer et communiquer clairement les <b>éléments du PB</b> · (3) <b>ordonner</b> les éléments · (4) s'assurer que le PB est <b>transparent, visible et compris</b>"),
 ("Délégation", "Peut déléguer ce travail à d'autres (ex. Developers) — <b>reste responsable</b>"),
 ("Autorité", "Toute l'organisation doit <b>respecter ses décisions</b>, visibles dans le contenu et l'ordre du PB et dans l'Increment inspecté en Review"),
 ("Une personne", "<b>Pas un comité</b> ; représente les besoins de nombreuses parties prenantes ; pour changer le PB il faut <b>convaincre le PO</b>"),
 ("Pouvoir unique", "<b>Annuler le Sprint</b> si l'Objectif de Sprint devient obsolète"),
 ("Cours (sl. 113-115)", "Vision partagée du produit · définit le contenu et planifie · identifie les exigences et les met au PB · <b>spécifie les tests d'acceptation</b> · définit l'objectif de <b>release</b> · répond aux questions · <b>dit « non »</b>"),
 ("Qualités (cours)", "Curiosité (« quoi / pourquoi » aux utilisateurs, « comment » aux devs) · communication · investissement · pouvoir de dire non · connaître le domaine, négocier")])}
{H("Vision produit (cours)")}
<p class="sm">Idée du futur produit, point de départ de la stratégie ; donne du sens, aligne, permet des décisions autonomes. Formats : <b>Product Vision Board</b> (Roman Pichler) · <b>Elevator Pitch</b> (Geoffrey Moore) : <i>POUR</i> [cible] · <i>QUI SOUHAITENT</i> [besoin] · <i>NOTRE PRODUIT EST</i> [quoi] · <i>QUI</i> [bénéfice] · <i>À LA DIFFÉRENCE DE</i> [concurrence] · <i>PERMET DE</i> [différenciateur]. Ex. <b>OmniDrive</b> : extension de pilotage automatique pour voitures existantes.</p>
{T(["Product Owner", "Product Manager (cours)"], [["Opérationnel, détail du produit, contact direct avec les devs ; gère et priorise le backlog ; « <b>quoi</b> » et « <b>comment</b> » immédiats", "Stratégique, marché, concurrence, rentabilité, roadmap long terme ; « <b>pourquoi</b> » et « <b>quand</b> » ; existe même hors agile"]])}
""")

add("C3", "C · Scrum Team", "Scrum Master — efficacité de l'équipe", f"""
{PR("SCRUM MASTER — responsable de l'établissement de Scrum et de l'efficacité de la Scrum Team", [
 ("Nature", "<b>Vrai leader au service</b> (servant leader) de la Scrum Team et de l'organisation ; aide chacun à comprendre la théorie et la pratique ; <b>n'est pas un chef</b>, ne donne pas d'ordres, n'assigne pas de tâches"),
 ("Sert la Scrum Team", "Coacher en <b>autogestion</b> et <b>pluridisciplinarité</b> · aider à créer des Increments de valeur répondant à la <b>DoD</b> · <b>supprimer les obstacles</b> (impediments) · s'assurer que tous les événements ont lieu, sont <b>positifs, productifs et timeboxés</b>"),
 ("Sert le PO", "Techniques pour définir l'Objectif de Produit et gérer le PB · aider l'équipe à comprendre le besoin d'éléments clairs et concis · planification de produit <b>empirique</b> · faciliter la collaboration avec les parties prenantes"),
 ("Sert l'organisation", "Diriger, former, <b>coacher l'adoption de Scrum</b> · planifier et conseiller les implémentations · aider à comprendre l'approche empirique · <b>supprimer les barrières</b> entre parties prenantes et Scrum Teams"),
 ("Ne fait PAS", "Décider du contenu du Sprint · estimer à la place des devs · prioriser le PB · rapporter l'avancement au manager · résoudre lui-même tous les problèmes techniques")])}
{H("Matrice « qui fait quoi » (la plus utile pour les QCM)")}
{T(["Activité", "PO", "Dev", "SM"], [
 ["Ordonner / prioriser le Product Backlog", "<b>R</b>", "", ""],
 ["Rédiger les PBI / user stories", "<b>R</b> (peut déléguer)", "aide", ""],
 ["Définir l'Objectif de Produit", "<b>R</b>", "", "aide"],
 ["Définir l'Objectif de Sprint", "propose", "collabore", "— (toute la team)"],
 ["Choisir les PBI du Sprint", "discute", "<b>R</b>", ""],
 ["Estimer / dimensionner", "influence", "<b>R</b>", ""],
 ["Créer et modifier le Sprint Backlog", "", "<b>R</b>", ""],
 ["Respecter la Definition of Done", "", "<b>R</b>", "coache"],
 ["Créer la DoD (si pas de norme d'organisation)", "Scrum Team", "Scrum Team", "Scrum Team"],
 ["Annuler un Sprint", "<b>R (seul)</b>", "", ""],
 ["Animer, timeboxer, retirer les obstacles", "", "", "<b>R</b>"],
 ["Accepter un PBI comme fait (cours)", "<b>valide</b>", "", ""]], [52, 16, 16, 16])}
""")

# =================================================================== D événements
add("D1", "D · Événements", "Le Sprint et l'aide-mémoire des événements", f"""
{H("Le Sprint — conteneur de tous les événements")}
{UL(["Durée fixe <b>≤ 1 mois</b>, cohérente ; un nouveau Sprint commence <b>immédiatement</b> après le précédent.",
 "Tout le travail (Planning, Daily, Review, Retro, développement) se fait <b>dans</b> le Sprint. Scrum ne connaît <b>pas de phases</b>.",
 "Pendant le Sprint : <b>aucun changement qui met en danger l'Objectif de Sprint</b> · la <b>qualité ne baisse pas</b> · le PB est <b>affiné</b> si besoin · le <b>périmètre</b> peut être clarifié et <b>renégocié avec le PO</b>.",
 "Sprints courts = plus de cycles d'apprentissage, risque limité. Trop long → Objectif invalide, complexité et risque accrus.",
 "<b>Annulation</b> : si l'Objectif de Sprint devient obsolète ; <b>seul le PO</b> peut annuler.",
 "Les événements créent la régularité et <b>minimisent les autres réunions</b> ; idéalement même heure, même lieu."])}
{T(["Événement", "Timebox (Sprint 1 mois)", "Qui", "Inspecte", "Adapte / produit"], [
 ["<b>Sprint Planning</b>", "<b>8 h</b> max", "Scrum Team (+ invités)", "Product Backlog, Product Goal, DoD, capacité, performance passée", "Objectif de Sprint + Sprint Backlog"],
 ["<b>Daily Scrum</b>", "<b>15 min</b> (toujours)", "<b>Developers</b>", "Progression vers l'Objectif de Sprint", "Sprint Backlog, plan de la journée"],
 ["<b>Sprint Review</b>", "<b>4 h</b> max", "Scrum Team + <b>parties prenantes</b>", "Increment, progrès vers Product Goal, marché", "Product Backlog (ajusté)"],
 ["<b>Sprint Retrospective</b>", "<b>3 h</b> max", "Scrum Team", "Individus, interactions, processus, outils, <b>DoD</b>", "Améliorations (dès que possible), DoD"]], [18, 15, 18, 27, 22])}
<p class="sm"><b>Ordre :</b> Planning → (Daily × n) → Review (<b>avant-dernier</b>) → Retrospective (<b>conclut</b> le Sprint). Pour un Sprint plus court, les timeboxes sont <b>généralement plus courtes</b> (pas de règle de proportion obligatoire ; usage : 2 semaines ≈ 4 h / 2 h / 1 h 30).</p>
{KEY("5 événements = Sprint + Planning + Daily + Review + Retro. Le Refinement n'en fait pas partie.")}
""")

add("D2", "D · Événements", "Sprint Planning · Daily Scrum", f"""
{H("Sprint Planning — initie le Sprint")}
{T(["Thème", "Question", "Qui / résultat"], [
 ["1. <b>Pourquoi</b>", "Pourquoi ce Sprint a-t-il de la valeur ?", "Le PO propose comment augmenter la valeur ; <b>toute la Scrum Team</b> définit l'<b>Objectif de Sprint</b>, finalisé <b>avant la fin</b> de la Planning"],
 ["2. <b>Quoi</b>", "Que peut-on terminer ce Sprint ?", "Les <b>Developers choisissent</b> les PBI en discutant avec le PO ; plus ils connaissent leurs performances passées, capacité et DoD, plus ils sont confiants"],
 ["3. <b>Comment</b>", "Comment réaliser le travail ?", "Les <b>Developers</b> planifient (souvent en éléments d'<b>un jour ou moins</b>) ; <b>personne d'autre</b> ne leur dit comment"]], [12, 28, 60])}
<p class="sm"><b>Sprint Backlog = Objectif de Sprint (pourquoi) + PBI choisis (quoi) + plan (comment).</b> Le PO s'assure que les participants sont prêts à discuter des PBI les plus importants. La Scrum Team peut <b>inviter</b> d'autres personnes pour conseiller. {COURS} : organisateur = PO, SM « passif », équipe « active » ; entrées : PB priorisé, vision, release plan, vélocité + capacité, DoD, engagements de la rétro.</p>
{H("Daily Scrum — 15 minutes")}
{UL(["But : inspecter la progression vers l'<b>Objectif de Sprint</b> et adapter le Sprint Backlog ; produire un <b>plan pour la journée suivante</b>.",
 "Pour les <b>Developers</b> ; même heure, même lieu, chaque jour ouvré. Si le PO ou le SM travaillent activement sur des éléments du Sprint Backlog, ils participent <b>en tant que Developers</b>.",
 "Structure et techniques <b>libres</b> (les « 3 questions » ne sont plus obligatoires depuis 2020).",
 "Améliore la communication, identifie les obstacles, accélère les décisions, <b>élimine d'autres réunions</b>.",
 "<b>N'est pas</b> une réunion de résolution de problèmes ni un reporting au manager ; ce n'est pas le seul moment pour ajuster le plan.",
 "Le SM s'assure qu'il a lieu et apprend aux devs à le tenir en 15 min ; il n'est <b>pas obligé</b> d'y assister."])}
{BOX("Facilitation 1-2-4-All (cours)", "1 min seul → 2 min par paires → 4 min par quatre → toute l'équipe partage l'idée qui ressort. Soutient la valeur <b>Ouverture</b> : chaque voix est entendue.", "g")}
""")

add("D3", "D · Événements", "Sprint Review · Sprint Retrospective", f"""
{H("Sprint Review — inspecter le résultat et décider la suite")}
{UL(["La Scrum Team présente le résultat aux <b>principales parties prenantes</b> ; on discute du progrès vers l'<b>Objectif de Produit</b> et des changements de l'environnement.",
 "Résultat : <b>Product Backlog ajusté</b> (nouvelles opportunités).",
 "<b>Session de travail</b> collaborative, <b>pas une simple démo / présentation</b>, pas une réunion de validation-signature.",
 "<b>Avant-dernier</b> événement ; <b>4 h</b> max pour 1 mois.",
 "La Review <b>n'est jamais une porte</b> pour livrer : un Increment peut être livré <b>avant</b> la fin du Sprint.",
 "Un élément non conforme à la DoD <b>ne peut pas être présenté</b>."])}
<p class="sm">{COURS} Agenda Agile42 : <b>Introduction</b> (SM, 5-10 min) → <b>Inspection</b> : PO présente l'état (avancement, budget, Product Goal, Sprint Goal, 10 min), <b>Developers font la démo</b> du produit réel (30 min), feedback (15-30 min) → <b>Adaptation</b> : Scrum Team intègre le feedback au PB (30 min) → <b>Clôture</b> (SM, 5 min).</p>
{H("Sprint Retrospective — améliorer qualité et efficacité")}
{UL(["La Scrum Team inspecte le dernier Sprint : <b>individus, interactions, processus, outils, Definition of Done</b>.",
 "Ce qui s'est bien passé, les problèmes, comment ils ont été (ou non) résolus.",
 "Identifier les changements les plus utiles ; les plus impactants sont traités <b>dès que possible</b> (peuvent être ajoutés au Sprint Backlog suivant).",
 "<b>Conclut</b> le Sprint ; <b>3 h</b> max pour 1 mois. Participants : <b>Scrum Team uniquement</b>."])}
{BOX("Starfish Retrospective (Patrick Kua — cours)", "Étoile à 5 branches : <b>Start</b> (commencer) · <b>Stop</b> (arrêter) · <b>More</b> (faire plus) · <b>Less</b> (faire moins) · <b>Keep</b> (continuer). Étapes : idées par zone → discussion des tendances → vote pour 1 Start et 1 Stop → expériences mesurables pour le prochain Sprint.", "g")}
{H("Exercice du cours : relier les énoncés")}
{T(["Sprint Review", "Sprint Retrospective", "Faux (à barrer)"], [["Inspecter l'Increment · inspecter le PB et les dates d'achèvement probables · inspecter les changements du marché et l'usage potentiel · adapter le Product Backlog", "Rendre le prochain Sprint plus agréable · la Scrum Team s'inspecte elle-même · adapter la DoD pour améliorer la qualité · inspecter le Sprint vis-à-vis des personnes et relations", "Le PO impose la vélocité requise · démo pour <i>promouvoir</i> le produit · les parties prenantes félicitent l'équipe · réunion de bilan pour le comité directeur"]], [36, 36, 28])}
""")

# =================================================================== E artefacts
add("E1", "E · Artefacts", "Artefacts et engagements · Product Backlog · Sprint Backlog", f"""
<p class="sm">Les artefacts représentent un <b>travail ou une valeur</b> et maximisent la <b>transparence</b>. Chacun a un <b>engagement</b> qui donne le focus et mesure le progrès.</p>
{T(["Artefact", "Engagement", "Propriétaire", "Définition"], [
 ["<b>Product Backlog</b>", "<b>Objectif de Produit</b>", "PO", "Liste <b>ordonnée et émergente</b> de ce qui est nécessaire pour améliorer le produit ; <b>seule source de travail</b> de la Scrum Team"],
 ["<b>Sprint Backlog</b>", "<b>Objectif de Sprint</b>", "Developers", "Objectif de Sprint + PBI choisis + plan ; image <b>temps réel</b>, par et pour les Developers, mise à jour pendant le Sprint"],
 ["<b>Increment</b>", "<b>Definition of Done</b>", "Scrum Team", "Pas concret vers l'Objectif de Produit ; s'ajoute aux précédents, vérifié ; doit être <b>utilisable</b>"]], [16, 18, 13, 53])}
{H("Product Backlog")}
{UL(["Ordonné selon valeur, ROI, risque, dépendances… ; <b>transparent</b>, minimal mais suffisant ; jamais « complet ».",
 "<b>Affinement (refinement)</b> : activité <b>continue</b> de décomposition et de précision (description, ordre, taille) — pas un événement, pas de timebox imposé.",
 "Les PBI qui peuvent être <b>terminés en un Sprint</b> sont « prêts » (Ready) pour la Sprint Planning.",
 "Les <b>Developers</b> qui feront le travail sont responsables du <b>dimensionnement</b> ; le PO peut les influencer (compromis)."])}
{BOX("Objectif de Produit (Product Goal)", "État futur du produit, <b>cible de planification</b> ; dans le Product Backlog ; objectif <b>à long terme</b>. On doit l'<b>atteindre ou l'abandonner</b> avant de passer au suivant. Un produit = moyen de créer de la valeur, frontière claire, parties prenantes et utilisateurs connus (service, produit physique, abstrait).")}
{H("Sprint Backlog")}
<p class="sm">Suffisamment détaillé pour inspecter la progression au Daily. <b>Objectif de Sprint</b> = <b>seul</b> but du Sprint, engagement des Developers, créé à la Planning ; il donne flexibilité sur le travail exact et cohésion. Si le travail diffère des attentes, les Developers <b>négocient le périmètre avec le PO</b> sans affecter l'Objectif. Pratiques de suivi : burndown, Kanban (To Do / Doing / Done).</p>
""")

add("E2", "E · Artefacts", "Increment et Definition of Done", f"""
{H("Increment")}
{UL(["Plusieurs Increments <b>peuvent être créés</b> dans un Sprint ; leur somme est présentée en Review.",
 "Un Increment peut être <b>livré avant la fin</b> du Sprint.",
 "Un travail ne fait partie d'un Increment que s'il respecte la <b>Definition of Done</b>.",
 "« Si Scrum devait être réduit à un seul but : créer des Increments <b>Terminés</b>. »"])}
{H("Definition of Done (DoD)")}
{UL(["Description <b>formelle</b> de l'état de l'Increment quand il satisfait les <b>mesures de qualité</b> requises.",
 "Dès qu'un PBI satisfait la DoD, <b>un Increment est né</b>.",
 "PBI non conforme → <b>ne peut être ni livré ni présenté</b> en Review → <b>retourne au Product Backlog</b>.",
 "Si la DoD est un <b>standard de l'organisation</b>, toutes les Scrum Teams la suivent <b>au minimum</b> ; sinon la <b>Scrum Team crée</b> une DoD adaptée.",
 "Les <b>Developers</b> doivent s'y conformer. Plusieurs équipes sur un produit → <b>DoD commune</b> définie ensemble.",
 "Elle peut être <b>renforcée</b> (Retrospective) mais jamais affaiblie pendant un Sprint."])}
{T(["DoD (pour TOUS les PBI)", "Critères d'acceptation (pour UN PBI)"], [["Qualité commune : tests unitaires et d'intégration, revue de code, régression, performance, refactoring, documentation, UAT, déployé…", "Comportement attendu d'une story précise (Given/When/Then) ; rédigés avec le PO"]])}
{H("Sans DoD claire (cours)")}
<p class="sm">Perte de transparence · pas de vélocité significative · prévisions du PB inexactes · PO ignore la progression · PB en mauvais état · devs ne savent pas combien sélectionner · PO ne sait pas ce qui est inspecté en Review.</p>
{H("Construire la DoD (cours)")}
<p class="sm">① Lister toutes les activités nécessaires pour un Increment livrable (post-it) · ② 3 boîtes concentriques <b>Now</b> (fait dans le Sprint) / <b>Next</b> (possible avec peu d'effort) / <b>Future</b> · benchmark de la DoD actuelle. Exemple du cours : « chercher un livre » — barre de recherche, résultats pertinents, critères titre/auteur, BDD cohérente, tests unitaires et d'intégration, performance, accessibilité, documentation, <b>approbation du PO</b>.</p>
""".replace("①", "(1)").replace("②", "(2)"))

# =================================================================== F pratiques
add("F1", "F · Pratiques complémentaires", "User Story · critères d'acceptation · INVEST", f"""
<p class="sm">Pratiques <b>complémentaires</b> : utiles, <b>non obligatoires</b> dans Scrum (le Guide ne parle ni de user story ni de story points).</p>
{BOX("Format User Story", "<b>En tant que</b> [rôle / type d'utilisateur] <b>je veux</b> [action] <b>afin de</b> [objectif / bénéfice]. Carte : Titre · Priorité · Estimation.")}
{BOX("Critère d'acceptation (Gherkin)", "<b>Étant donné que</b> [contexte] <b>lorsque</b> [action] <b>alors</b> [résultat observable]. Ex. panier : étant donné que mon panier contient 1 article, lorsque j'ajoute un article, alors il en contient 2 et le total est mis à jour. Ex. compte : nom existant + « Créer un compte » → message « Ce nom existe déjà ».")}
{H("INVEST (Bill Wake)")}
{T(["Lettre", "Sens", "Test rapide / exemple du cours"], [
 ["<b>I</b>ndependent", "Le plus indépendante possible", "« Créer un compte » et « se connecter » sont <b>dépendantes</b>"],
 ["<b>N</b>egotiable", "Pas un contrat : invitation à la conversation", "« Rechercher des produits » précisé avec le PO"],
 ["<b>V</b>aluable", "Valeur perceptible pour l'utilisateur/client", "Filtrer par prix → trouver selon son budget"],
 ["<b>E</b>stimable", "Assez claire pour être estimée", "Ajouter au panier : estimable par expérience"],
 ["<b>S</b>mall", "Réalisable dans un Sprint", "Plus petite → estimation plus précise"],
 ["<b>T</b>estable", "Vérifiable pour être « terminée »", "Critères : produit ajouté, panier affiché…"]], [14, 36, 50])}
{H("Repérer une mauvaise user story")}
{T(["Story", "Problème", "Correction"], [
 ["« Créer la table SQL Commandes »", "Technique, pas de valeur utilisateur (V)", "Tâche d'une story « passer une commande »"],
 ["« En tant qu'utilisateur je veux gérer tout le site »", "Trop grosse = epic (S, E)", "Découper : ajouter / modifier / supprimer…"],
 ["« Le site doit être rapide »", "Non testable (T)", "« Page produit < 2 s pour 1 000 utilisateurs »"],
 ["« En tant que dev je veux un framework moderne »", "Rôle et valeur non métier", "Exigence technique / tâche, ou DoD"]], [36, 30, 34])}
<p class="sm"><b>TP Jira</b> : backlog e-commerce de 35 stories (visiteur, utilisateur, administrateur), import CSV, sous-tâches (tickets enfants), filtres par parent, estimation par Planning Poker (app de Jira) lors du refinement hebdomadaire.</p>
""")

add("F2", "F · Pratiques complémentaires", "Estimation : Planning Poker · tailles relatives", f"""
{H("Planning Poker")}
{OL(["Chacun comprend le PBI (le PO répond aux questions).",
 "Chaque <b>Developer</b> choisit une carte <b>en secret</b> (évite l'<b>effet d'ancrage</b>).",
 "Toutes les cartes sont <b>révélées en même temps</b>.",
 "Les estimations <b>la plus haute et la plus basse</b> s'expliquent.",
 "On recommence jusqu'au <b>consensus</b> ; on garde la valeur la plus proche (<b>pas la moyenne</b>).",
 "PBI suivant."])}
<p class="sm"><b>Échelles relatives</b> : suite de <b>Fibonacci</b> (1, 2, 3, 5, 8, 13, 21… souvent modifiée 0, ½, 1, 2, 3, 5, 8, 13, 20, 40, 100, ?), <b>tailles de t-shirts</b> (XS-XL), fruits. <b>Taille</b> = <b>effort + complexité + incertitude</b>, estimée <b>par comparaison</b> avec d'autres stories (plus facile que l'absolu). Analogies du cours : peinture → m² ; livraison → km.</p>
{H("Qui estime ?")}
<p class="sm"><b>Les Developers</b>, pas le PO, pas le SM, pas le manager. Le PO clarifie et peut influencer par des compromis ; le SM facilite.</p>
{H("Vélocité (pratique complémentaire)")}
<p class="sm">Quantité de travail « Terminé » par Sprint (ex. story points). Sert à l'équipe pour <b>prévoir</b> ; ne sert pas à comparer des équipes ni à être imposée (« le PO impose la vélocité » = faux). Ex. Sprints : 18, 22, 20 → vélocité moyenne 20 → backlog restant de 120 pts ≈ <b>6 Sprints</b> (prévision, pas engagement).</p>
{H("Burndown chart")}
<p class="sm">Travail <b>restant</b> en fonction du temps, mis à jour <b>chaque jour</b>, visible, projette une tendance. <b>Ne remplace pas l'empirisme</b> : seul le passé sert aux prévisions.</p>
{T(["Forme du burndown", "Lecture"], [
 ["<b>Ligne parfaitement droite, collée à l'idéal</b> (exercice du cours)", "<b>Suspect</b> : données ajustées / manque de transparence, ou estimation en heures « consommées ». Poser des questions, pas féliciter."],
 ["Plat puis chute brutale en fin de Sprint", "Stories terminées tard, travail non découpé ; risque de ne pas finir"],
 ["Remonte en milieu de Sprint", "Travail découvert / ajouté ; parler avec le PO du périmètre"],
 ["Au-dessus de l'idéal", "Retard : renégocier le périmètre avec le PO, Objectif de Sprint intact"]], [42, 58])}
<p class="sm"><b>Diagramme de flux cumulés (CFD)</b> : bandes par état (To Do / Doing / Done) ; bande « Doing » qui grossit = goulot d'étranglement.</p>
""")

add("F3", "F · Pratiques complémentaires", "Priorisation : MoSCoW · Buy a Feature · Kanban", f"""
{H("MoSCoW")}
{T(["Catégorie", "Sens", "Exemple e-commerce (cours)"], [
 ["<b>M</b>ust have", "Indispensable ; sans lui le produit / la release échoue", "Rechercher par nom · ajouter au panier"],
 ["<b>S</b>hould have", "Important mais contournable, peut attendre", "Filtrer par catégorie · produits similaires"],
 ["<b>C</b>ould have", "Bien d'avoir, faible impact si absent ; premier sacrifié", "Suivi de commande · avis produits"],
 ["<b>W</b>on't have this time", "Pas cette fois, peut-être plus tard ; évite la dérive du périmètre", "Points de fidélité · plusieurs adresses"]], [18, 44, 38])}
<p class="xs">Test Must : que se passe-t-il si on ne le fait pas ? Y a-t-il plus simple ? Le produit fonctionne-t-il sans ? Le cours note la 4e catégorie « Would ».</p>
{H("Buy a Feature (acheter une fonctionnalité)")}
{OL(["Lister les fonctionnalités à prioriser.", "Donner un <b>prix</b> à chacune (taille relative / effort).", "Réunir parties prenantes / clients, expliquer chaque fonctionnalité.", "Donner à chacun la <b>même somme</b> (environ <b>50-60 % du coût total</b>, pour forcer des choix).", "Chacun « achète » (tout sur une, ou réparti ; on peut se regrouper).", "Classer par montant reçu."])}
{BOX("Calcul de l'exemple du cours", "Features : 50 + 150 + 70 + 250 + 30 + 120 = <b>670 DH</b>. Le cours fait <b>670 ÷ 5</b> (4 participants + 1) = <b>134 DH par participant</b> → total distribué 4 × 134 = 536 DH (&lt; 670 : impossible de tout acheter). La feature 4 (250 DH) exige que <b>2 participants se regroupent</b>.", "g")}
{H("Kanban dans le Sprint")}
<p class="sm">Méthode de flux, <b>juste-à-temps</b>, ne pas surcharger. Tableau <b>To Do / Doing / Done</b> : transparence de la progression vers l'Objectif de Sprint et <b>visibilité des blocages</b>. Tâches issues de la décomposition des PBI en Planning : « concevoir le wireframe », « coder la classe », « tester la story », « écrire la doc ».</p>
{H("Sprint 0 · release (cours, hors Guide)")}
<p class="sm"><b>Sprint 0</b> : pratique non officielle de démarrage — vision, périmètre initial, environnement (outils, serveurs, BDD), parties prenantes, risques, critères d'acceptation, formation. <b>Release</b> : livraison d'une fonctionnalité, sur plusieurs Sprints ; planification de release ; objectif de release défini par le PO.</p>
""")

# =================================================================== G scénarios
SCEN1 = [
 (1, "Le manager assiste au Daily Scrum et demande à chaque développeur ce qu'il a fait hier.", "NON", "Le Daily est pour les Developers, pas un reporting. Le <b>SM</b> explique le but et protège l'événement."),
 (2, "Le Scrum Master assigne les tâches du Sprint Backlog aux développeurs.", "NON", "Les Developers s'<b>autogèrent</b> (qui fait quoi). Le SM coache."),
 (3, "Le PO ajoute en milieu de Sprint une story urgente qui change l'Objectif de Sprint.", "NON", "Changement qui met en danger l'Objectif interdit. Mettre la story au PB pour le prochain Sprint ; si l'Objectif devient obsolète, le <b>PO</b> peut annuler le Sprint."),
 (4, "Les devs découvrent plus de travail que prévu ; ils discutent avec le PO pour retirer une story moins importante.", "OUI", "Périmètre renégocié avec le PO <b>sans toucher l'Objectif de Sprint</b>."),
 (5, "Pour finir à temps, l'équipe saute les tests et présente la story en Review.", "NON", "La qualité ne baisse jamais ; non conforme à la DoD → <b>pas présentable</b>, retour au PB."),
 (6, "Le directeur commercial demande directement aux devs de changer l'ordre du backlog.", "NON", "Seul le <b>PO</b> ordonne le PB ; il faut convaincre le PO. Le SM aide à rediriger."),
 (7, "Le PO est absent ; un comité de 3 managers décide des priorités.", "NON", "Le PO est <b>une personne</b>, pas un comité."),
 (8, "Le PO délègue l'écriture des user stories à un développeur.", "OUI", "Délégation possible, le <b>PO reste responsable</b>."),
 (9, "L'équipe compte 15 personnes ; elle se divise en 2 Scrum Teams avec 2 backlogs et 2 PO pour le même produit.", "NON", "Un produit = <b>un PB, un PO, un Product Goal</b> pour toutes les équipes."),
 (10, "L'équipe crée une sous-équipe « testeurs » qui valide le travail des « développeurs ».", "NON", "Pas de sous-équipes ; tous sont Developers, responsabilité collective."),
 (11, "Le Daily dure 45 minutes car on résout les bugs ensemble.", "NON", "Timebox 15 min ; la résolution se fait après, entre les personnes concernées."),
 (12, "Le SM n'assiste pas au Daily ; les devs le tiennent seuls en 12 minutes.", "OUI", "Le SM n'est pas obligé d'y être ; il s'assure qu'il a lieu."),
 (13, "Le PO code aussi des stories du Sprint et participe au Daily.", "OUI", "Il participe <b>en tant que Developer</b>."),
 (14, "Le Sprint dure 6 semaines car la fonctionnalité est grosse.", "NON", "Sprint ≤ <b>1 mois</b> ; découper la fonctionnalité."),
 (15, "Après un Sprint de 2 semaines, l'équipe passe à 3 semaines puis 1 semaine selon la charge.", "NON*", "Durée <b>cohérente</b> recommandée ; on peut la changer mais pas Sprint après Sprint selon la charge."),
 (16, "Entre deux Sprints, l'équipe prend une semaine « de stabilisation ».", "NON", "Un nouveau Sprint commence <b>immédiatement</b> ; tout le travail se fait dans un Sprint."),
 (17, "Le Scrum Master annule le Sprint car l'équipe est en retard.", "NON", "Seul le <b>PO</b> annule, et seulement si l'Objectif de Sprint est obsolète."),
 (18, "Le marché change : la fonctionnalité du Sprint n'a plus d'intérêt ; le PO annule le Sprint.", "OUI", "Objectif obsolète → le PO peut annuler."),
 (19, "La Sprint Review est une démo PowerPoint de 20 min, sans échange.", "NON", "Session de <b>travail</b> collaborative avec les parties prenantes ; démo du produit réel, feedback, PB ajusté."),
 (20, "L'équipe livre une fonctionnalité en production au milieu du Sprint.", "OUI", "Un Increment peut être livré <b>avant</b> la fin ; la Review n'est pas une porte."),
]
SCEN2 = [
 (21, "Les parties prenantes et le manager sont invités à la Rétrospective.", "NON", "Rétro = <b>Scrum Team</b> uniquement (sécurité, ouverture)."),
 (22, "Pendant la Rétro, l'équipe décide d'ajouter des tests d'intégration automatiques à sa DoD.", "OUI", "La Rétro inspecte et peut <b>renforcer la DoD</b>."),
 (23, "La Rétro n'a pas lieu car « tout va bien ».", "NON", "Événement obligatoire ; il y a toujours à améliorer. Le SM s'assure qu'il a lieu."),
 (24, "Le PO estime seul les stories en points.", "NON", "Les <b>Developers</b> dimensionnent ; le PO clarifie."),
 (25, "Le SM fixe la vélocité attendue du prochain Sprint.", "NON", "Les Developers choisissent ce qu'ils peuvent faire (capacité, performance passée)."),
 (26, "Les devs choisissent les PBI du Sprint après discussion avec le PO.", "OUI", "Thème 2 « quoi » de la Planning."),
 (27, "L'Objectif de Sprint est fixé par le PO avant la Planning et imposé.", "NON", "Le PO <b>propose</b> la valeur ; la <b>Scrum Team</b> définit l'Objectif pendant la Planning."),
 (28, "La Planning d'un Sprint de 2 semaines dure 8 h.", "NON*", "8 h = maximum pour 1 mois ; pour un Sprint plus court, généralement plus court."),
 (29, "Un développeur modifie le Sprint Backlog en cours de Sprint après avoir appris quelque chose.", "OUI", "Le SB est mis à jour pendant le Sprint par les Developers."),
 (30, "Le Refinement est planifié comme 5e événement obligatoire timeboxé à 10 %.", "NON", "Refinement = <b>activité continue</b>, pas un événement."),
 (31, "Une story « presque finie » est comptée dans la vélocité et montrée en Review.", "NON", "« Presque fini » = pas Done ; retour au PB."),
 (32, "La DoD de l'entreprise exige les tests de sécurité ; l'équipe ajoute la revue de code.", "OUI", "Suivre la norme <b>au minimum</b>, possible de la renforcer."),
 (33, "Le SM prend toutes les décisions techniques pour aller plus vite.", "NON", "Les Developers décident du comment ; le SM retire les obstacles."),
 (34, "Un développeur bloqué par l'accès à un serveur demande au SM de l'aider ; le SM contacte l'équipe infra.", "OUI", "<b>Supprimer les obstacles</b> = rôle du SM."),
 (35, "Le PO accepte qu'un client lui parle directement d'une nouvelle idée et l'ajoute au PB.", "OUI", "Le PO collecte les besoins des parties prenantes et ordonne le PB."),
 (36, "Le PB ne contient que des fonctionnalités, jamais de bugs ni d'éléments techniques.", "NON", "Le PB contient <b>tout ce qui est nécessaire</b> pour améliorer le produit."),
 (37, "Le PB est figé au début du projet comme un cahier des charges.", "NON", "PB <b>émergent</b>, jamais complet, affiné en continu."),
 (38, "L'équipe sans travail restant au Sprint aide sur un autre projet pendant 3 jours.", "NON*", "Discuter avec le PO pour prendre un PBI <b>prêt</b> du même produit ou améliorer la qualité / dette."),
 (39, "Le SM coache l'organisation (RH, direction) sur l'adoption de Scrum.", "OUI", "Le SM sert aussi l'<b>organisation</b>."),
 (40, "Un « Sprint 0 » de 3 semaines prépare l'environnement sans Increment.", "HORS", "Pas dans le Guide (chaque Sprint produit au moins un Increment) ; le cours le cite comme pratique non officielle."),
]
add("G1", "G · Scénarios « est-ce Scrum ? »", "Scénarios 1 à 20 — rôles, Sprint, Review", f"""
<p class="xs">OUI = conforme au Scrum Guide · NON = contraire · NON* = déconseillé / dépend du contexte · HORS = hors du Guide.</p>
{SC(SCEN1)}
""")
add("G2", "G · Scénarios « est-ce Scrum ? »", "Scénarios 21 à 40 — Rétro, estimation, backlog", f"""
{SC(SCEN2)}
""")
add("G3", "G · Scénarios « est-ce Scrum ? »", "Mini-cas : « que doit faire… ? »", f"""
{T(["Cas", "Meilleure réponse", "Réponses à éviter"], [
 ["Deux développeurs se disputent sur le choix d'une librairie. Que fait le SM ?", "<b>Faciliter</b> la discussion pour que les Developers décident ensemble (autogestion) ; coacher la résolution de conflits", "Trancher lui-même ; remonter au manager"],
 ["Le PO ne vient jamais aux événements et ne répond pas aux questions.", "Le <b>SM</b> l'aide à comprendre son rôle et l'importance de sa disponibilité ; transparence sur l'impact", "Les devs priorisent eux-mêmes en silence ; remplacer le PO par un comité"],
 ["À la Planning, la story la plus prioritaire n'est pas claire.", "Les devs la clarifient avec le PO ou en sélectionnent une prête ; améliorer le <b>refinement</b>", "La prendre telle quelle « on verra »"],
 ["L'équipe n'atteint pas l'Objectif de Sprint.", "Montrer en Review ce qui est <b>Done</b>, les éléments non finis retournent au PB ; analyser en <b>Rétro</b>", "Prolonger le Sprint ; baisser la DoD"],
 ["Les parties prenantes veulent un rapport d'avancement hebdomadaire.", "Le SM les invite à la <b>Sprint Review</b> ; PB et Increment transparents", "Créer un comité de suivi hebdomadaire"],
 ["Une nouvelle norme de sécurité impose un test supplémentaire.", "Mettre à jour la <b>DoD</b> ; le respecter pour tous les Increments suivants", "L'appliquer « quand on a le temps »"],
 ["Le manager veut connaître la date de fin du projet.", "Le PO <b>prévoit</b> à partir du PB et de la performance passée (prévision empirique, révisable)", "Promettre une date fixe définitive"],
 ["Un développeur veut être nommé « testeur de l'équipe ».", "Il peut se spécialiser, mais le titre reste <b>Developer</b> et la qualité est <b>collective</b>", "Créer un rôle Testeur dans la Scrum Team"],
 ["Le PO veut faire valider la Review par le client avant toute mise en production.", "La Review <b>n'est pas une porte</b> ; on peut livrer dès qu'un Increment est Done", "Bloquer toute livraison jusqu'à la Review"],
 ["L'équipe veut un Sprint de 4 jours pour apprendre plus vite.", "Possible : Sprint ≤ 1 mois ; plus court = plus d'apprentissage", "Interdit car « minimum 2 semaines »"],
 ["Le Daily se transforme en réunion de 30 min où le PO pose des questions.", "Le SM aide à recentrer sur l'Objectif de Sprint en 15 min ; questions du PO <b>après</b>", "Allonger le timebox"],
 ["Le burndown est toujours parfaitement aligné sur la ligne idéale.", "Questionner la <b>transparence</b> des données (exercice du cours)", "Féliciter l'équipe et le montrer en exemple"]], [33, 40, 27])}
""")

# =================================================================== H QCM
Q1 = [
 (1, "Scrum est : a) une méthodologie complète b) un framework léger c) un processus de gestion de projet prédictif", "b", "Framework léger, simple, volontairement incomplet."),
 (2, "Scrum repose sur : a) l'empirisme et la pensée Lean b) la planification prédictive c) le modèle en V", "a", "Empirisme + Lean thinking."),
 (3, "Les 3 piliers de l'empirisme ?", "Transparence, inspection, adaptation", "Ne pas confondre avec les 5 valeurs."),
 (4, "Les 5 valeurs de Scrum ?", "Engagement, concentration, ouverture, respect, courage", "Sans « confiance », ni « simplicité »."),
 (5, "Durée maximale d'un Sprint ?", "1 mois", "Durée fixe, cohérente."),
 (6, "Timebox de la Sprint Planning pour un Sprint d'un mois ?", "8 heures", "Plus court pour Sprint plus court."),
 (7, "Timebox du Daily Scrum ?", "15 minutes, quelle que soit la durée du Sprint", "Toujours 15 min."),
 (8, "Timebox de la Sprint Review (1 mois) ?", "4 heures", ""),
 (9, "Timebox de la Rétrospective (1 mois) ?", "3 heures", ""),
 (10, "Combien d'événements dans Scrum ?", "5 (Sprint, Planning, Daily, Review, Retro)", "Refinement exclu."),
 (11, "Quel événement contient tous les autres ?", "Le Sprint", "Conteneur."),
 (12, "Quel événement conclut le Sprint ?", "La Sprint Retrospective", "Review = avant-dernier."),
 (13, "Les 3 accountabilities de la Scrum Team ?", "Product Owner, Scrum Master, Developers", "Pas de chef de projet."),
 (14, "Taille habituelle d'une Scrum Team ?", "10 personnes ou moins", "PO et SM compris."),
 (15, "Qui est responsable de maximiser la valeur du produit ?", "Le Product Owner", ""),
 (16, "Qui ordonne le Product Backlog ?", "Le Product Owner", "Même s'il délègue."),
 (17, "Qui crée le Sprint Backlog ?", "Les Developers", "Plan par et pour eux."),
 (18, "Qui est responsable de l'efficacité de la Scrum Team ?", "Le Scrum Master", ""),
 (19, "Qui peut annuler un Sprint ?", "Uniquement le Product Owner", "Si l'Objectif de Sprint devient obsolète."),
 (20, "Le Product Owner peut-il être un comité ?", "Non, une seule personne", "Il représente plusieurs parties prenantes."),
 (21, "Qui participe obligatoirement au Daily Scrum ?", "Les Developers", "PO/SM s'ils travaillent sur le SB."),
 (22, "Qui décide comment transformer les PBI en Increment ?", "Les Developers", "Personne d'autre."),
 (23, "Qui dimensionne les éléments du Product Backlog ?", "Les Developers qui feront le travail", "Le PO peut influencer."),
 (24, "Qui définit l'Objectif de Sprint ?", "Toute la Scrum Team, pendant la Planning", "Le PO propose la valeur."),
 (25, "Les 3 thèmes de la Sprint Planning ?", "Pourquoi (valeur / Objectif), Quoi (PBI), Comment (plan)", "Le « pourquoi » est apparu en 2020."),
 (26, "Que contient le Sprint Backlog ?", "Objectif de Sprint + PBI sélectionnés + plan d'action", "Pourquoi + quoi + comment."),
 (27, "Engagement associé au Product Backlog ?", "L'Objectif de Produit", ""),
 (28, "Engagement associé au Sprint Backlog ?", "L'Objectif de Sprint", ""),
 (29, "Engagement associé à l'Increment ?", "La Definition of Done", ""),
 (30, "Que devient un PBI qui ne respecte pas la DoD en fin de Sprint ?", "Il retourne au Product Backlog", "Ni livré, ni présenté en Review."),
]
Q2 = [
 (31, "Combien d'Increments peut-on créer dans un Sprint ?", "Un ou plusieurs", "Somme présentée en Review."),
 (32, "Peut-on livrer un Increment avant la fin du Sprint ?", "Oui", "La Review n'est pas une porte."),
 (33, "Le Product Backlog est : a) figé b) ordonné et émergent c) priorisé par les devs", "b", "Liste ordonnée et émergente."),
 (34, "Le refinement du Product Backlog est : a) un événement b) une activité continue c) réservé au SM", "b", "Pas un événement Scrum."),
 (35, "Pendant le Sprint, que peut-on renégocier avec le PO ?", "Le périmètre du Sprint Backlog", "Pas l'Objectif de Sprint, pas la qualité."),
 (36, "La qualité (DoD) peut-elle être réduite pendant un Sprint pour tenir les délais ?", "Non, jamais", ""),
 (37, "Qui crée la DoD s'il n'existe pas de norme d'organisation ?", "La Scrum Team", "Sinon norme suivie au minimum."),
 (38, "Plusieurs Scrum Teams sur un même produit partagent :", "Le même Product Backlog, Product Goal, PO et une DoD commune", ""),
 (39, "Objectif du Daily Scrum ?", "Inspecter la progression vers l'Objectif de Sprint et adapter le Sprint Backlog", "Plan pour les 24 h suivantes."),
 (40, "Le Daily Scrum impose-t-il les 3 questions (hier/aujourd'hui/obstacles) ?", "Non, structure libre", "Depuis le Guide 2020."),
 (41, "La Sprint Review est : a) une démo de validation b) une session de travail c) un reporting au comité", "b", "Collaborative, avec parties prenantes."),
 (42, "Résultat principal de la Sprint Review ?", "Un Product Backlog révisé/ajusté", ""),
 (43, "Qui participe à la Rétrospective ?", "La Scrum Team", "Pas les parties prenantes."),
 (44, "Que inspecte la Rétrospective ?", "Individus, interactions, processus, outils et DoD", ""),
 (45, "Un nouveau Sprint commence :", "Immédiatement après la fin du précédent", "Pas de pause."),
 (46, "Le Scrum Master est : a) un chef de projet b) un leader au service de l'équipe c) un manager technique", "b", "Servant leader."),
 (47, "Le SM sert : a) l'équipe seulement b) l'équipe, le PO et l'organisation", "b", "Trois cibles."),
 (48, "Les Developers sont responsables de (citer 4)", "Sprint Backlog · respecter la DoD · adapter le plan chaque jour · se tenir mutuellement responsables", ""),
 (49, "Les 4 tâches du PO pour gérer le PB ?", "Objectif de Produit · créer/communiquer les PBI · ordonner · transparence du PB", ""),
 (50, "« Self-managing » signifie :", "L'équipe décide en interne qui fait quoi, quand et comment", ""),
 (51, "« Cross-functional » signifie :", "L'équipe a toutes les compétences pour créer de la valeur chaque Sprint", ""),
 (52, "L'Objectif de Produit est :", "L'objectif à long terme, état futur du produit, dans le PB", "Atteint ou abandonné avant le suivant."),
 (53, "L'Objectif de Sprint est :", "Le seul but du Sprint, engagement des Developers", ""),
 (54, "Un PBI est « prêt » pour la Planning quand :", "Il peut être terminé par l'équipe en un Sprint", "Après affinement."),
 (55, "Les événements Scrum servent à :", "Inspecter et adapter, créer de la régularité, réduire les autres réunions", ""),
 (56, "Inspection sans transparence :", "Trompeuse / inefficace", ""),
 (57, "Inspection sans adaptation :", "Inutile (infructueuse)", ""),
 (58, "Scrum convient surtout aux problèmes :", "Complexes", "Plus d'inconnu que de connu."),
 (59, "Le nom « Scrum » vient :", "Du rugby (Takeuchi & Nonaka, 1986)", ""),
 (60, "Le Product Backlog est la seule source de travail de :", "La Scrum Team", ""),
]
Q3 = [
 (61, "Le Manifeste agile date de :", "2001 (Snowbird, Utah), 17 experts", ""),
 (62, "Les 4 valeurs du Manifeste ?", "Individus/interactions · logiciel opérationnel · collaboration client · adaptation au changement", ""),
 (63, "« Logiciel opérationnel plus que documentation exhaustive » signifie qu'il n'y a pas de documentation.", "Faux", "La doc garde de la valeur."),
 (64, "Principale mesure d'avancement selon le Manifeste ?", "Un logiciel opérationnel", "Principe 7."),
 (65, "Méthode la plus efficace pour transmettre l'information ?", "Le dialogue en face à face", "Principe 6."),
 (66, "La simplicité selon le Manifeste ?", "L'art de minimiser la quantité de travail inutile", "Principe 10."),
 (67, "Les meilleures architectures émergent :", "D'équipes auto-organisées", "Principe 11."),
 (68, "Modèle où chaque phase de conception a un test associé ?", "Le modèle en V", ""),
 (69, "Qui a introduit le modèle en cascade et quand ?", "Winston Royce, 1970", ""),
 (70, "« Effet tunnel » désigne :", "Le client ne voit le produit qu'à la fin (méthodes classiques)", ""),
 (71, "Itératif vs incrémental ?", "Itératif = affiner par cycles ; incrémental = ajouter des morceaux", "Agile = les deux."),
 (72, "Méthode agile selon le cours ?", "Approche itérative et incrémentale, collaborative, juste ce qu'il faut de formalisme", ""),
 (73, "Lean vient de :", "Toyota (système de production)", "Éliminer le gaspillage."),
 (74, "Format d'une user story ?", "En tant que… je veux… afin de…", ""),
 (75, "Format d'un critère d'acceptation ?", "Étant donné que… lorsque… alors…", "Gherkin."),
 (76, "INVEST signifie :", "Independent, Negotiable, Valuable, Estimable, Small, Testable", "Bill Wake."),
 (77, "Pourquoi révéler les cartes en même temps au Planning Poker ?", "Éviter l'effet d'ancrage", ""),
 (78, "Au Planning Poker, sans consensus, on prend :", "On discute (extrêmes) et on revote ; pas la moyenne", ""),
 (79, "Suite utilisée au Planning Poker ?", "Fibonacci (ou t-shirts)", ""),
 (80, "3 composantes de la taille d'une story ?", "Effort, complexité, incertitude", ""),
 (81, "MoSCoW signifie :", "Must, Should, Could, Won't have (this time)", ""),
 (82, "Catégorie MoSCoW sacrifiée en premier ?", "Could have", ""),
 (83, "Rôle de la catégorie Won't have ?", "Gérer les attentes et éviter la dérive du périmètre", ""),
 (84, "Buy a Feature : chaque participant reçoit environ :", "50-60 % du coût total (cours : 670/5 = 134 DH)", "Force à choisir."),
 (85, "Starfish : les 5 zones ?", "Start, Stop, More, Less, Keep", "Patrick Kua."),
 (86, "Burndown chart représente :", "Le travail restant en fonction du temps", "Mis à jour chaque jour."),
 (87, "Burndown parfaitement droit sur l'idéal :", "Suspect, questionner la transparence", "Exercice du cours."),
 (88, "Colonnes minimales d'un tableau Kanban de Sprint ?", "To Do, Doing, Done", ""),
 (89, "1-2-4-All sert à :", "Faciliter un Daily/atelier pour que toutes les voix soient entendues (ouverture)", ""),
 (90, "Burndown, user story, vélocité sont obligatoires dans Scrum.", "Faux", "Pratiques complémentaires."),
]
Q4 = [
 (91, "Le Sprint 0 fait partie officielle de Scrum.", "Faux", "Pratique non officielle (cours)."),
 (92, "Selon le cours, qui organise la Sprint Planning ?", "Le Product Owner", "Guide : collaboration de toute la Scrum Team."),
 (93, "Selon le cours, les 3 phases d'un projet Scrum ?", "Initiale · série de sprints · terminaison", "Guide : pas de phases."),
 (94, "Product Manager vs Product Owner (cours) ?", "PM : pourquoi/quand, stratégique ; PO : quoi/comment, opérationnel", ""),
 (95, "Elevator Pitch de la vision (Moore) commence par :", "POUR [cible] QUI SOUHAITENT [besoin]…", ""),
 (96, "Une release (cours) :", "Livraison d'une fonctionnalité, sur plusieurs Sprints", ""),
 (97, "Un développeur peut avoir le titre « testeur » dans la Scrum Team.", "Non (titre Developer)", "Spécialité possible."),
 (98, "Le SM doit assister au Daily Scrum.", "Non", "Il s'assure qu'il a lieu."),
 (99, "Le PO peut participer au Daily Scrum.", "Oui, comme Developer s'il travaille sur le SB", ""),
 (100, "Une DoD peut varier d'un Sprint à l'autre.", "Oui, elle peut être renforcée (Retro)", "Pas affaiblie en cours de Sprint."),
 (101, "Le Product Backlog peut contenir des bugs et du travail technique.", "Oui", "Tout ce qui améliore le produit."),
 (102, "Les parties prenantes peuvent assister à la Sprint Planning.", "Oui, sur invitation pour conseiller", ""),
 (103, "La Sprint Review est le seul moment où l'on peut livrer.", "Faux", ""),
 (104, "Le Daily Scrum est le seul moment pour adapter le plan.", "Faux", "Ajustements tout au long de la journée."),
 (105, "Le Sprint peut être prolongé pour finir une story.", "Faux", "Durée fixe."),
 (106, "Qui est responsable de la création d'un Increment utile chaque Sprint ?", "Toute la Scrum Team", ""),
 (107, "Scrum définit-il des sous-équipes (test, analyse) ?", "Non, aucune exception", ""),
 (108, "Que fait le SM face à un obstacle hors de portée de l'équipe ?", "Il aide à le supprimer (organisation)", ""),
 (109, "Le PO peut-il changer l'ordre du PB pendant un Sprint ?", "Oui", "Le PB change ; le Sprint Backlog est protégé."),
 (110, "Prévisions de vélocité/burndown remplacent-elles l'empirisme ?", "Non", "Seul le passé sert aux décisions."),
 (111, "Les 3 éléments d'un Sprint Backlog dans le flux de Planning (cours) ?", "Objectif du Sprint + prévision + plan", ""),
 (112, "Entrées de la Sprint Planning (cours) ?", "PB (+ Product Goal), DoD, vélocité + capacité, engagements de la Rétro", ""),
 (113, "Le PO est responsable du Sprint Backlog.", "Faux, les Developers", ""),
 (114, "Le Scrum Master gère le Product Backlog.", "Faux, il aide le PO avec des techniques", ""),
 (115, "Une Scrum Team trop grande devrait :", "Se réorganiser en plusieurs Scrum Teams cohésives sur le même produit", ""),
]
add("H1", "H · Banque QCM", "QCM 1-15 — Scrum, piliers, timeboxes, rôles", QA(Q1[:15]))
add("H2", "H · Banque QCM", "QCM 16-30 — qui fait quoi, artefacts", QA(Q1[15:]))
add("H3", "H · Banque QCM", "QCM 31-45 — Increment, backlog, événements", QA(Q2[:15]))
add("H4", "H · Banque QCM", "QCM 46-60 — SM, Developers, théorie", QA(Q2[15:]))
add("H5", "H · Banque QCM", "QCM 61-75 — Manifeste, modèles, user stories", QA(Q3[:15]))
add("H6", "H · Banque QCM", "QCM 76-90 — estimation, priorisation, suivi", QA(Q3[15:]))
add("H7", "H · Banque QCM", "QCM 91-115 — pièges cours / Guide", QA(Q4) + KEY("Si deux réponses semblent justes, choisis celle qui protège : la valeur (PO), l'autogestion (Developers), l'empirisme (transparence → inspection → adaptation)."))

add("I1", "I · Révision éclair", "Vrai / faux pièges · mots exacts · checklist", f"""
{T(["Affirmation", "V/F", "Correction"], [
 ["Le SM est le chef de l'équipe.", "<b>F</b>", "Leader au service, sans autorité hiérarchique."],
 ["Le PO doit être présent au Daily.", "<b>F</b>", "Événement des Developers."],
 ["La Review est la seule occasion d'inspecter l'Increment.", "<b>F</b>", "Inspection continue ; la Review est l'occasion formelle avec les parties prenantes."],
 ["Une équipe Scrum peut avoir 2 PO pour le même produit.", "<b>F</b>", "Un seul PO."],
 ["Les timeboxes sont des maximums.", "<b>V</b>", "Sauf le Daily : toujours 15 min."],
 ["L'Objectif de Sprint peut changer en cours de Sprint.", "<b>F</b>", "Sinon annulation par le PO."],
 ["La DoD est la même chose que les critères d'acceptation.", "<b>F</b>", "DoD : tous les PBI ; critères : un PBI."],
 ["Scrum interdit la documentation.", "<b>F</b>", "Juste ce qu'il faut de formalisme."],
 ["Le refinement prend au plus 10 % de la capacité.", "<b>F</b>", "Règle supprimée du Guide 2020."],
 ["Les Developers sont seulement des programmeurs.", "<b>F</b>", "Toute personne qui crée l'Increment."],
 ["Le PO peut déléguer et rester responsable.", "<b>V</b>", ""],
 ["Le Sprint Backlog appartient au PO.", "<b>F</b>", "Aux Developers."],
 ["Le Product Goal doit être atteint ou abandonné avant le suivant.", "<b>V</b>", ""],
 ["Scrum est un processus complet et prescriptif.", "<b>F</b>", "Volontairement incomplet."]], [56, 7, 37])}
{H("Mots exacts à reconnaître")}
<p class="sm"><b>Accountabilities</b> (responsabilités) · <b>self-managing</b> (autogérée) · <b>cross-functional</b> (pluridisciplinaire) · <b>Increment utilisable</b> · <b>Product Goal / Sprint Goal / Definition of Done</b> · <b>timebox</b> · <b>refinement</b> · <b>impediment</b> (obstacle) · <b>stakeholders</b> (parties prenantes) · <b>emergent</b> · <b>empiricism</b> · <b>lean thinking</b>.</p>
{H("Méthode pendant le QCM")}
<div class="box">{UL([
 "<span class='cb'></span> Lire la question jusqu'au bout : « selon le Guide » ou « selon le cours » ?",
 "<span class='cb'></span> Repérer le <b>qui</b> (PO / Developers / SM / Scrum Team) → matrice C3.",
 "<span class='cb'></span> Repérer le <b>quand</b> (pendant le Sprint ? en Review ? en Rétro ?) → D1.",
 "<span class='cb'></span> Se méfier de <b>toujours / jamais / obligatoire / seul</b>.",
 "<span class='cb'></span> Éliminer toute réponse qui crée un chef, un comité, une sous-équipe ou baisse la qualité.",
 "<span class='cb'></span> Question à plusieurs réponses : vérifier chaque option séparément."])}</div>
""")

INDEX = [
 ("1-2-4-All", "D2"), ("Adaptation", "B3"), ("Agile vs classique", "B1"), ("Annulation du Sprint", "D1 C2"), ("Artefacts", "E1"),
 ("Buy a Feature", "F3"), ("Burndown", "F2"), ("Cascade", "B1"), ("Complexité (Stacey)", "B3"), ("Critères d'acceptation", "F1 E2"),
 ("CFD (flux cumulés)", "F2"), ("Daily Scrum", "D2"), ("Definition of Done", "E2"), ("Developers", "C1"), ("Elevator Pitch", "C2"),
 ("Empirisme", "B3"), ("Estimation", "F2"), ("Événements", "D1"), ("Fibonacci", "F2"), ("Guide vs cours", "A2"),
 ("Increment", "E2"), ("INVEST", "F1"), ("Itératif / incrémental", "B1"), ("Kanban", "F3"), ("Lean", "B3"),
 ("Manifeste agile", "B2"), ("Matrice qui fait quoi", "C3"), ("Modèle en V", "B1"), ("MoSCoW", "F3"), ("Objectif de Produit", "E1"),
 ("Objectif de Sprint", "E1 D2"), ("Planning Poker", "F2"), ("Product Backlog", "E1"), ("Product Manager", "C2"), ("Product Owner", "C2"),
 ("QCM banque", "H1-H7"), ("Refinement", "E1"), ("Release", "F3 A2"), ("Rétrospective", "D3"), ("Scénarios", "G1-G3"),
 ("Scrum Master", "C3"), ("Scrum Team", "C1"), ("Sprint", "D1"), ("Sprint 0", "F3 A2"), ("Sprint Backlog", "E1"),
 ("Sprint Planning", "D2"), ("Sprint Review", "D3"), ("Starfish", "D3"), ("Stratégie", "A1"), ("Taille de l'équipe", "C1"),
 ("Thermostat (exercice)", "B3"), ("Timeboxes", "D1"), ("Transparence", "B3"), ("User Story", "F1"), ("Valeurs (5)", "B3"),
 ("Vélocité", "F2"), ("Vision produit", "C2"), ("Vrai / faux", "I1"), ("DS1 2025-26 corrigé", "S1-S5"), ("DS2 probable", "P1-P5"), ("4 valeurs expliquées", "S2"), ("12 principes expliqués", "S3"), ("11 éléments Scrum", "S4 S5"), ("Anticiper le changement", "S1"), ("Elevator Pitch rédigé", "P4"),
]


def build():
    panels = []
    cover = """
<div style="position:absolute;inset:0;padding:12mm 11mm;display:flex;flex-direction:column">
<div style="display:flex;justify-content:space-between;font-size:7pt;font-weight:700;letter-spacing:.14em;text-transform:uppercase">
<span>Aide-mémoire · QCM & examen</span><span>2026 – 2027</span></div>
<div style="margin-top:20mm;border-top:3pt solid #000;padding-top:4mm;font-size:9pt;font-weight:700;letter-spacing:.2em;text-transform:uppercase">Module</div>
<div style="font-size:40pt;font-weight:900;line-height:.95;letter-spacing:-.03em;margin-top:2mm">MÉTHODES<br>AGILES</div>
<div style="display:inline-block;align-self:flex-start;font-size:40pt;font-weight:900;line-height:1;letter-spacing:-.02em;margin-top:3mm;background:#000;color:#fff;padding:1mm 4mm 2mm">SCRUM</div>
<div style="font-size:11pt;font-weight:600;margin-top:6mm;line-height:1.35">DS1 corrigé · DS2 probable · Guide 2020 · scénarios · 115 QCM</div>
<div style="margin-top:8mm;display:grid;grid-template-columns:1fr 1fr;gap:2mm;font-size:8pt">
<div style="border:1.2pt solid #000;padding:2mm"><b>5e année SDDI</b><br>Pr. Said NOUH</div>
<div style="border:1.2pt solid #000;padding:2mm"><b>Sources</b><br>Cours 26-27 · Scrum Guide 2020 · TP Jira</div></div>
<div style="margin-top:auto;background:#000;color:#fff;padding:3mm 3.5mm;font-size:8.2pt;line-height:1.45">
<b style="font-size:9pt">MODE D'EMPLOI</b><br>
(1) Lis la question → (2) mot-clé dans l'<b>INDEX (page 3)</b> ou le <b>SOMMAIRE (page 2)</b> → (3) va au <b>code</b> en haut à droite (ex. <b>C3</b> = qui fait quoi) → (4) en cas de doute : règles d'or <b>A1</b> et pièges <b>A2</b>.</div>
<div style="margin-top:3mm;font-size:7.5pt;line-height:1.4"><b>A</b> Stratégie · <b>S</b> DS1 corrigé · <b>P</b> DS2 probable · <b>B</b> Fondamentaux · <b>C</b> Scrum Team · <b>D</b> Événements · <b>E</b> Artefacts · <b>F</b> Pratiques · <b>G</b> Scénarios · <b>H</b> Banque QCM · <b>I</b> Révision éclair</div>
</div>"""
    panels.append(("", cover, True))
    panels.append(("TOC", None, False))
    panels.append(("IDX", None, False))
    for code, group, title, html in P:
        panels.append((code, (group, title, html), False))
    if len(panels) % 2:
        notes = '<div class="in">' + "".join('<div style="border-bottom:.4pt solid #999;height:7mm"></div>' for _ in range(24)) + "</div>"
        panels.append(("NOTES", notes, False))
    pageof = {c: i + 1 for i, (c, _, _) in enumerate(panels) if c and c not in ("TOC", "IDX", "NOTES")}

    toc, last = [], None
    for code, group, title, _ in P:
        if group != last:
            toc.append(f'<span class="grp">{group}</span>')
            last = group
        toc.append(f'<a href="#{code}"><span class="c">{code}</span><span>{title}</span><span class="n">{pageof[code]}</span></a>')
    toc_html = f'<div class="toc">{"".join(toc)}</div>'
    items, letter = [], None
    for k, v in sorted(INDEX, key=lambda x: x[0].lower().replace("é", "e").replace("É", "e")):
        L = k[0].upper()
        if L != letter:
            items.append(f'<div class="L"><span>{L}</span><span></span></div>')
            letter = L
        items.append(f"<div><span>{k}</span><b>{v}</b></div>")
    idx_html = '<div class="idx">' + "".join(items) + "</div>"

    out = []
    for i, (code, content, bare) in enumerate(panels):
        n = i + 1
        if bare:
            out.append(f'<div class="p">{content}</div>')
            continue
        if code == "TOC":
            inner, title, tab = toc_html, "Sommaire", "§"
        elif code == "IDX":
            inner, title, tab = '<p class="sm" style="margin-bottom:1.6mm">Mot-clé → <b>code de page</b> (en haut à droite de chaque page).</p>' + idx_html, "Index rapide par mot-clé", "A–Z"
        elif code == "NOTES":
            out.append(f'<div class="p"><div class="ptitle">Notes</div><div class="tab">N</div>{content}<div class="foot"><span>Méthodes Agiles — SCRUM · aide-mémoire</span><b>{n}</b></div></div>')
            continue
        else:
            group, title, inner = content
            tab = code
            title = f'<small>{group.split("·")[0].strip()}</small>{title}'
        out.append(f'<div class="p" id="{code}"><div class="ptitle">{title}</div><div class="tab">{tab}</div>'
                   f'<div class="in">{inner}</div><div class="foot"><span>Méthodes Agiles — SCRUM · aide-mémoire</span><b>{n}</b></div></div>')
    sheets = "".join(f'<section class="sheet">{out[k]}{out[k + 1]}</section>' for k in range(0, len(out), 2))
    doc = (f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Méthodes Agiles — SCRUM · aide-mémoire</title>'
           f'<style>{CSS}{EXTRA}</style></head><body>{sheets}</body></html>')
    p = HERE / "scrum.html"
    p.write_text(doc, encoding="utf-8")
    return p, len(panels)


def render(src, shots=None):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch(channel="msedge")
        pg = b.new_page(viewport={"width": 1123, "height": 794})
        pg.goto(src.as_uri(), wait_until="load")
        over = pg.evaluate("""() => [...document.querySelectorAll('.p')].map((p,i)=>{const c=p.querySelector('.in');
          return c && c.scrollHeight>c.clientHeight+1 ? (p.id||('#'+(i+1)))+': +'+(c.scrollHeight-c.clientHeight)+'px' : null}).filter(Boolean)""")
        print("débordements :", over or "aucun")
        if shots:
            for i, el in enumerate(pg.query_selector_all(".sheet")):
                el.screenshot(path=f"{shots}/s{i + 1:02d}.png")
        pg.pdf(path=str(OUT), width="297mm", height="210mm", print_background=True, prefer_css_page_size=True,
               margin=dict(top="0", bottom="0", left="0", right="0"), tagged=True)
        b.close()
    print("PDF :", OUT)


if __name__ == "__main__":
    s, n = build()
    print(n, "pages A5 →", (n + 1) // 2, "feuilles A4")
    render(s, sys.argv[1] if len(sys.argv) > 1 else None)
