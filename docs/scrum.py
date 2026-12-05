# -*- coding: utf-8 -*-
"""Aide-mémoire Méthodes Agiles / SCRUM. Build: py make_pdf.py scrum"""
import json
from pathlib import Path

from pdfgen import BOX, CHAIN, COVER, Doc, GLOSS, H, KEY, OL, PR, T, UL

DOC = Doc(
    title="Méthodes Agiles — SCRUM · aide-mémoire",
    footer="Méthodes Agiles — SCRUM · aide-mémoire",
    pdf="SCRUM_Methodes_Agiles_Aide_Examen.pdf",
    toc_panels=2,
    cover=COVER(
        kicker="Aide-mémoire · QCM & examen", year="2026 – 2027",
        title="MÉTHODES<br>AGILES", badge="SCRUM", title_size="40", title_lh=".95", title_ls="-.03", badge_ls="-.02",
        subtitle="Examen S1 2026-27 corrigé · études de cas · 198 QCM des TD corrigés · Guide 2020",
        boxes=("<b>5e année SDDI</b><br>Pr. Said NOUH", "<b>Sources</b><br>Cours 26-27 · Guide 2020 · TD2-TD5 · TP Jira · examen S1"),
        howto_title="MODE D'EMPLOI",
        howto="(1) Lis la question → (2) mot-clé dans l'<b>INDEX (page 4)</b> ou le <b>SOMMAIRE (pages 2-3)</b> → (3) va au <b>code</b> en haut à droite (ex. <b>C3</b> = qui fait quoi) → (4) méthode de réponse <b>A3</b>, examen corrigé <b>X</b>, QCM du prof <b>T</b>.",
        legend="<b>A</b> Stratégie · <b>X</b> Examen 2026-27 corrigé · <b>S</b> DS1 corrigé · <b>P</b> DS2 probable · <b>L</b> Lexique (définitions) · <b>B</b> Fondamentaux · <b>C</b> Scrum Team · <b>D</b> Événements · <b>E</b> Artefacts · <b>F</b> Pratiques · <b>N</b> Notes / schémas · <b>G</b> Scénarios · <b>K</b> Études de cas · <b>H</b> Banque QCM · <b>T</b> QCM des TD · <b>I</b> Révision éclair",
    ),
)
add = DOC.add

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
table.tq td{font-size:6.75pt;line-height:1.17;padding:.35mm 1mm}table.tq td.n{font-weight:900;white-space:nowrap}
table.tq tr td.pt{background:#000;color:#fff;font-weight:700;font-size:6.9pt;padding:.3mm 1.4mm}
.idx{column-count:3 !important;column-gap:3mm !important}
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

add("A3", "A · Stratégie", "Examen S1 2026-27 — comment le sujet est construit", f"""
<p class="xs muted">Examen du 1er semestre 2026-2027 · Méthodes Agiles SCRUM · SDDI5 · 2 h · documents autorisés · barème entre crochets.</p>
{T(["Partie", "Pts", "Ce qui est vraiment testé", "Temps", "Aller à"], [
 ["<b>I</b> Vrai / Faux justifié (8 × 0,5)", "4", "Règles <b>exactes</b> du Guide + pièges du cours (sprint de stabilisation, sous-rôles, dette ≠ undone, experts externes)", "20 min", "<b>X1</b>, I1, H"],
 ["<b>II</b> Étude de cas (5 questions)", "8", "<b>Produire</b> les artefacts : Product Goal, PB en user stories + non-fonctionnel + Fibonacci + ordre, justification de l'ordre, DoD, Sprint Goal / Sprint Backlog", "50 min", "<b>X2-X4</b>, K1-K3"],
 ["<b>III</b> Prévision et suivi", "4", "Moyennes de vélocité, <b>fourchette</b> en Sprints et semaines, burndown « parfait »", "25 min", "<b>X5</b>, K4"],
 ["<b>IV</b> Mises en situation (vous êtes SM)", "4", "Action du SM + justification par la théorie, les <b>valeurs</b> et les <b>règles</b>", "20 min", "<b>X6-X7</b>, K5"]], [24, 6, 46, 10, 14])}
{H("Sa consigne = son barème")}
<p class="sm">« Toute réponse doit être <b>justifiée</b> en s'appuyant sur la théorie et les règles de Scrum ; une réponse non justifiée ne rapporte pas la totalité des points. » → Un « Vrai » seul vaut ≈ 0. <b>Chaque réponse = verdict + règle + conséquence.</b></p>
{T(["Type", "Gabarit à recopier"], [
 ["V/F", "« <b>Faux.</b> Selon le Scrum Guide, [règle exacte]. Donc [ce qui se passe réellement / qui décide]. »"],
 ["Situation SM", "« <b>Je</b> [action concrète, sans ordonner]. <b>Parce que</b> [règle / événement / artefact]. Cela respecte [pilier ou valeur]. <b>Je ne</b> [mauvaise réaction] pas. »"],
 ["Calcul", "Formule → valeurs → résultat → <b>arrondi au Sprint supérieur</b> → conversion en semaines → hypothèses."],
 ["Production (PB, DoD…)", "Format imposé respecté à la lettre (tableau N° / Élément / Taille / Rang) + 1 ligne d'explication."]], [18, 82])}
{H("Ce que révèle le sujet (et les TD qui l'ont préparé)")}
{UL(["Il <b>recycle ses TD</b> : MédiRDV (TD4 Q21) → l'étude de cas « rendez-vous médicaux » ; burndown parfait (TD5 Q30) → Q8 ; FoodExpress, SportFacile, e-commerce du TP Jira = contextes probables du rattrapage.",
 "Il met en scène des <b>personnages</b> (Hugo, Cindy, Mme Sara…) : identifie d'abord <b>qui</b> a la responsabilité (PO / Developers / SM / organisation).",
 "Il oppose toujours une <b>pression</b> (direction, retard, client) à une <b>règle</b> (timebox, Objectif de Sprint, DoD, autogestion) : la règle gagne, mais le SM <b>propose une solution</b>.",
 "Il valorise les <b>chiffres</b> et les <b>contraintes</b> de l'énoncé : réutilise-les (3 mois, 5 devs, Sprints de 2 semaines, 99,5 %, 2 s, loi 09-08)."])}
""")

add("X1", "X · Examen S1 2026-27 corrigé", "Partie I — Vrai ou Faux justifié [4 pts]", f"""
<p class="xs muted">0,5 pt par affirmation · recopier le numéro, V ou F, puis 1 à 2 phrases de justification.</p>
{T(["N°", "Affirmation", "V/F", "Justification attendue"], [
 ["1", "Scrum est particulièrement adapté aux problèmes complexes, où il y a plus d'inconnu que de connu.", "<b>V</b>", "Scrum est fondé sur l'<b>empirisme</b> : dans un domaine complexe (matrice de Stacey), on ne peut pas tout prévoir ; on décide sur des faits observés grâce à la transparence, l'inspection et l'adaptation, Sprint après Sprint."],
 ["2", "Avant une mise en production, une équipe peut planifier un « Sprint de stabilisation » consacré uniquement aux tests.", "<b>F</b>", "Chaque Sprint doit produire un <b>Increment utilisable</b> qui respecte la <b>DoD</b> ; les tests font partie de la DoD et se font <b>dans chaque Sprint</b>. Un Sprint « de stabilisation » sans valeur nouvelle signale du travail non terminé caché : il n'existe pas dans Scrum."],
 ["3", "Le Daily Scrum est une réunion où chaque développeur rend compte de son avancement au Scrum Master.", "<b>F</b>", "Le Daily (15 min) est un événement <b>des Developers pour les Developers</b> : inspecter la progression vers l'<b>Objectif de Sprint</b> et adapter le Sprint Backlog. Ce n'est pas un compte rendu au SM ni au manager ; le SM veille seulement à ce qu'il ait lieu."],
 ["4", "La Revue de Sprint est une session de travail collaborative avec les parties prenantes, et non une simple démonstration.", "<b>V</b>", "Le Guide : la Scrum Team et les parties prenantes inspectent le résultat et décident de la suite ; c'est une <b>session de travail</b>, à ne pas limiter à une présentation. Résultat : un <b>Product Backlog ajusté</b>."],
 ["5", "Le PO peut confier la rédaction d'éléments du Product Backlog aux Developers, mais demeure redevable de leur qualité.", "<b>V</b>", "Le PO peut <b>déléguer</b> le travail sur le Product Backlog, mais il <b>reste responsable</b> (accountable) : contenu, ordre et clarté du backlog restent sa responsabilité."],
 ["6", "Pour être efficaces, les Developers doivent avoir des sous-rôles fixes : analyste, codeur, testeur, rédacteur.", "<b>F</b>", "La Scrum Team n'a <b>ni sous-équipes ni hiérarchie</b> ; les Developers sont <b>pluridisciplinaires et autogérés</b> et décident eux-mêmes qui fait quoi. Les spécialités existent, mais la responsabilité de l'Increment est <b>collective</b>."],
 ["7", "La dette technique et le travail non terminé (undone work) désignent la même chose.", "<b>F</b>", "<b>Undone work</b> = travail requis par la DoD mais pas fait : l'élément n'est pas « Terminé », il ne peut être ni livré ni présenté. <b>Dette technique</b> = coût futur créé par des raccourcis de conception ou de code, qui peut exister même dans un élément « Done ». L'undone work accumulé crée de la dette, mais ce sont deux notions distinctes."],
 ["8", "Une équipe Scrum qui fait appel à des experts externes cesse d'être autogérée.", "<b>F</b>", "Autogérée = l'équipe <b>décide en interne</b> qui fait quoi, quand et comment. Elle peut <b>inviter</b> des personnes extérieures pour conseiller (le Guide le prévoit en Sprint Planning) : c'est elle qui choisit de les solliciter et elle reste responsable de son travail."]], [5, 33, 6, 56])}
{KEY("Le correcteur cherche le mot-clé de la règle : empirisme · DoD / Increment · Developers / Objectif de Sprint · session de travail · déléguer ≠ responsabilité · autogestion · ni sous-équipe ni hiérarchie.")}
""")

add("X2", "X · Examen S1 2026-27 corrigé", "Partie II — énoncé utile · Q1 Product Goal [1 pt]", f"""
{BOX("Contexte à exploiter (souligne ces données dans ton sujet)", "Clinique privée de Casablanca · app <b>web + mobile</b> · un <b>2e site ouvre dans 3 mois</b> → <b>première version utilisable</b> à cette date · Scrum Team : <b>5 Developers</b> + PO + SM · <b>Sprints de 2 semaines</b> (≈ 6 Sprints en 3 mois).<br><b>Patients</b> : prendre / modifier / annuler un RDV, disponibilités par spécialité, rappels, paiement en ligne. <b>Médecins</b> : agenda (consulter, bloquer des créneaux), dossier médical, comptes rendus, ordonnances. <b>Secrétaires</b> : RDV téléphoniques, arrivée des patients, factures. <b>Direction</b> : comptes et droits, spécialités et horaires, indicateurs.<br><b>Contraintes</b> : données de santé (authentification forte, chiffrement, <b>loi 09-08</b>) · disponibilité <b>99,5 %</b> · réponse <b>&lt; 2 s</b> · intégration <b>facturation existante</b> + <b>laboratoire</b> partenaire.", "g")}
<div class="q">Q1. Formuler un Product Goal pour les trois prochains mois. En quoi est-il un engagement ?</div>
<div class="ans"><b>Product Goal :</b> « <i>D'ici l'ouverture du second site, dans trois mois, mettre à disposition des patients et du personnel de la clinique une première version sécurisée de l'application web et mobile permettant de prendre et de gérer des rendez-vous en ligne, de gérer l'agenda des médecins et l'accueil des patients, dans le respect de la loi 09-08.</i> »</div>
<p class="sm"><b>Pourquoi il est bon :</b> un <b>état futur</b> du produit (pas une tâche) · une <b>échéance</b> issue de l'énoncé · une <b>valeur</b> pour des utilisateurs nommés · <b>mesurable</b> (version utilisable au 2e site) · intègre la contrainte critique (09-08). Il laisse dehors ce qui peut attendre (téléconsultation, tableau de bord).</p>
<p class="sm"><b>En quoi c'est un engagement :</b></p>
{UL(["Dans le Scrum Guide, chaque artefact a un engagement : le <b>Product Goal est l'engagement du Product Backlog</b>. Il est la <b>cible à long terme</b> de la Scrum Team et fait partie du Product Backlog.",
 "La Scrum Team doit l'<b>atteindre ou l'abandonner</b> avant d'en viser un autre : <b>un seul Product Goal à la fois</b>, ce qui donne le <b>focus</b>.",
 "Il oriente tout : le PO <b>ordonne</b> le backlog selon ce but, chaque <b>Objectif de Sprint</b> doit en rapprocher, et la <b>Sprint Review</b> inspecte le progrès vers lui.",
 "Il renforce la <b>transparence</b> : tout le monde (équipe, direction de la clinique) sait vers quoi on va et peut mesurer le progrès. C'est un engagement de <b>focus</b>, pas une promesse contractuelle de contenu figé."])}
{KEY("Formule : « D'ici [échéance], permettre à [utilisateurs] de [valeur principale] en respectant [contrainte clé]. »")}
""")

PB_ROWS = [
 ["1", "En tant que <b>patient</b>, je souhaite prendre un RDV en ligne avec un médecin afin d'éviter d'appeler la clinique.", "F", "5", "1"],
 ["2", "En tant que <b>médecin</b>, je souhaite consulter mon agenda et bloquer des créneaux afin que les patients ne réservent que mes créneaux libres.", "F", "5", "2"],
 ["3", "En tant que <b>direction</b>, je souhaite que l'accès exige une authentification forte et que les données de santé soient chiffrées afin d'être conforme à la loi 09-08.", "<b>NF</b>", "8", "3"],
 ["4", "En tant que <b>direction</b>, je souhaite paramétrer les spécialités et les horaires afin que l'offre de RDV corresponde à l'organisation de chaque site.", "F", "3", "4"],
 ["5", "En tant que <b>patient</b>, je souhaite consulter les disponibilités par spécialité afin de choisir rapidement un créneau.", "F", "3", "5"],
 ["6", "En tant que <b>patient</b>, je souhaite modifier ou annuler mon RDV afin de libérer le créneau si je ne peux pas venir.", "F", "3", "6"],
 ["7", "En tant que <b>secrétaire</b>, je souhaite saisir les RDV pris par téléphone dans le même agenda afin d'éviter les doublons.", "F", "5", "7"],
 ["8", "En tant que <b>secrétaire</b>, je souhaite enregistrer l'arrivée d'un patient afin que le médecin sache qu'il est présent.", "F", "2", "8"],
 ["9", "En tant que <b>direction</b>, je souhaite gérer les comptes et les droits d'accès afin que chacun n'accède qu'aux données autorisées.", "F", "5", "9"],
 ["10", "En tant que <b>patient</b>, je souhaite que chaque écran réponde en moins de 2 s et que le service soit disponible 99,5 % du temps afin de réserver à tout moment.", "<b>NF</b>", "8", "10"],
 ["11", "En tant que <b>patient</b>, je souhaite recevoir un rappel par SMS ou e-mail la veille afin de ne pas oublier mon RDV.", "F", "5", "11"],
 ["12", "En tant que <b>médecin</b>, je souhaite accéder au dossier médical du patient afin de préparer la consultation.", "F", "13", "12"],
 ["13", "En tant que <b>médecin</b>, je souhaite saisir un compte rendu et une ordonnance afin d'assurer le suivi du patient.", "F", "8", "13"],
 ["14", "En tant que <b>secrétaire</b>, je souhaite éditer les factures via le logiciel de facturation existant afin de ne pas ressaisir les données.", "F", "8", "14"],
 ["15", "En tant que <b>patient</b>, je souhaite payer ma consultation en ligne afin de gagner du temps à l'accueil.", "F", "13", "15"],
 ["16", "En tant que <b>médecin</b>, je souhaite recevoir les résultats du laboratoire partenaire dans le dossier afin de ne pas les chercher ailleurs.", "F", "13", "16"],
]

add("X3", "X · Examen S1 2026-27 corrigé", "Partie II — Q2 Product Backlog ordonné et estimé [3 pts]", f"""
<p class="xs muted">≥ 12 user stories « En tant que…, je souhaite…, afin de… » · ≥ 2 non fonctionnelles · tailles Fibonacci · ordre (rang). F = fonctionnel · NF = non fonctionnel.</p>
{T(["N°", "Élément du Product Backlog (user story)", "Type", "Taille", "Rang"], PB_ROWS, [5, 71, 8, 8, 8])}
<p class="xs"><b>Total</b> = 108 points ≈ 5 à 6 Sprints de ~20 points : tout tient à peu près dans les 3 mois, mais les éléments 15-16 (paiement, laboratoire) sont les premiers à sortir de la 1re version si la vélocité est plus faible. Hors Product Goal (plus bas) : téléconsultation, tableau de bord de la direction.</p>
<p class="xs"><b>Repères de taille</b> (relatifs, effort + complexité + incertitude) : 2 = un écran simple · 3 = écran + règle simple · 5 = parcours complet avec règles · 8 = transverse (sécurité, performance) ou intégration simple · 13 = intégration externe / données sensibles · 21+ = epic à découper.</p>
{KEY("Les éléments non fonctionnels peuvent aussi devenir des critères de la DoD (ex. < 2 s) : dis-le en une phrase, c'est un bonus.")}
""")

add("X4", "X · Examen S1 2026-27 corrigé", "Partie II — Q3 ordre · Q4 DoD · Q5 Sprint 1", f"""
<div class="q">Q3. Justifier le rang des 3 premiers éléments (valeur, risque, dépendances, ROI) <span class="pts">1 pt</span></div>
{T(["Rang", "Critère dominant", "Justification"], [
 ["1 · Prendre un RDV", "<b>Valeur + ROI</b>", "Cœur du Product Goal et raison d'être de l'app : réduit les appels dès la 1re version ; plus tôt elle est livrée, plus tôt on a du feedback en Review."],
 ["2 · Agenda du médecin", "<b>Dépendance</b>", "Sans créneaux définis et bloqués, aucune réservation fiable ; 1 et 2 forment ensemble le premier Increment utilisable."],
 ["3 · Sécurité 09-08", "<b>Risque</b>", "Données de santé : risque légal et technique élevé, coûteux à ajouter tard ; condition pour ouvrir au public au 2e site (Must have réglementaire)."]], [22, 18, 60])}
<p class="xs">À l'inverse, paiement (13) et laboratoire (13) : grosse taille, dépendance externe, valeur non indispensable à la 1re version → plus bas.</p>
<div class="q">Q4. Definition of Done (≥ 4 critères) et pourquoi sans elle ni vélocité ni Review n'ont de sens <span class="pts">1,5 pt</span></div>
{OL(["Code revu par un autre Developer et intégré à la branche principale.",
 "Tests unitaires et d'intégration écrits et réussis ; aucun test de régression en échec.",
 "Critères d'acceptation de la story vérifiés, sur web <b>et</b> mobile.",
 "Sécurité : accès authentifié, données de santé chiffrées, aucune donnée personnelle dans les journaux (loi 09-08).",
 "Performance : écrans concernés < 2 s sous charge prévue.",
 "Déployé en pré-production, documentation mise à jour."])}
<p class="sm"><b>Vélocité :</b> elle ne compte que les points des éléments <b>Terminés</b>. Sans DoD, chacun compte « presque fini » : vélocité gonflée, non comparable d'un Sprint à l'autre, prévisions fausses. <b>Revue :</b> on y inspecte l'<b>Increment</b> ; un élément hors DoD ne peut être ni présenté ni livré. Sans DoD, les parties prenantes jugent une illusion : <b>inspection sans transparence = trompeuse</b>, et le Product Backlog est adapté sur de mauvaises bases.</p>
<div class="q">Q5. Sprint 1 (capacité ≈ 20 points) : objectif, éléments, contenu et gestion du Sprint Backlog <span class="pts">1,5 pt</span></div>
<p class="sm"><b>Objectif de Sprint :</b> « <i>À la fin du Sprint 1, un patient authentifié peut réserver en ligne un créneau libre dans l'agenda d'un médecin.</i> » <b>Éléments :</b> rangs 1 + 2 + 3 = 5 + 5 + 8 = <b>18 points</b> ≤ 20 (marge : premier Sprint, aucune vélocité connue). <b>Sprint Backlog</b> = Objectif de Sprint (<b>pourquoi</b>) + éléments sélectionnés (<b>quoi</b>) + <b>plan</b> d'action découpé en tâches d'un jour ou moins (<b>comment</b> : écran de réservation, API des créneaux, règle anti-doublon, chiffrement, tests…). Il est <b>créé à la Sprint Planning par et pour les Developers</b>, ce sont <b>eux seuls</b> qui le gèrent et le mettent à jour (Daily) ; si le travail diffère, ils <b>renégocient le périmètre avec le PO</b> sans toucher à l'Objectif.</p>
""")

add("X5", "X · Examen S1 2026-27 corrigé", "Partie III — Q6 vélocités · Q7 fourchette · Q8 burndown [4 pts]", f"""
<div class="q">Q6. Vélocité moyenne des 8 Sprints et moyenne des 3 plus faibles <span class="pts">1 pt</span></div>
{T(["Sprint", "1", "2", "3", "4", "5", "6", "7", "8", "Total"], [["Vélocité", "21", "24", "<b>18</b>", "26", "22", "<b>17</b>", "25", "23", "<b>176</b>"]])}
<p class="sm">Moyenne = 176 ÷ 8 = <b>22 points / Sprint</b>. Trois plus faibles : 17 + 18 + 21 = 56 ÷ 3 = <b>18,7 points</b>. <span class="muted">(Bonus : trois plus fortes = 26 + 25 + 24 = 75 ÷ 3 = 25.)</span></p>
<div class="q">Q7. Quand la « Téléconsultation vidéo » sera-t-elle livrée ? Fourchette + calcul + pourquoi pas une date unique <span class="pts">2 pts</span></div>
{T(["Rang", "1", "2", "3", "4", "5", "6", "7", "<b>8</b>"], [["Élément", "Agenda partagé", "Doublons", "Paiement", "Rappels", "Dossier médical", "Lenteur", "Labo", "<b>Téléconsult.</b>"], ["Taille", "8", "3", "13", "5", "21", "5", "13", "<b>13</b>"], ["Cumul", "8", "11", "24", "29", "50", "55", "68", "<b>81</b>"]])}
<p class="sm">Le backlog est <b>ordonné</b> : la téléconsultation sera faite après tout ce qui la précède → <b>81 points</b> à réaliser.</p>
{T(["Hypothèse", "Calcul", "Sprints (arrondi sup.)", "Semaines"], [
 ["Moyenne (22)", "81 ÷ 22 = 3,7", "<b>4 Sprints</b>", "8 semaines"],
 ["Pessimiste (18,7)", "81 ÷ 18,7 = 4,3", "<b>5 Sprints</b>", "10 semaines"]], [26, 26, 26, 22])}
<p class="sm"><b>Réponse au directeur :</b> « Si l'ordre du backlog et les estimations ne changent pas, la téléconsultation sera livrée <b>dans 4 à 5 Sprints, soit 8 à 10 semaines</b> : à la fin du Sprint 12 au plus tôt, du Sprint 13 au plus tard. Nous mettrons cette prévision à jour à chaque Revue. »</p>
<p class="sm"><b>Pourquoi une date unique serait trompeuse :</b> la vélocité varie de 17 à 26 (≈ ± 20 %) ; les story points sont des estimations <b>relatives</b> et incertaines (le 21 points du dossier médical l'est particulièrement) ; le Product Backlog est <b>émergent</b> : de nouveaux défauts et besoins s'ajouteront devant, et le PO peut réordonner après chaque Revue. Le Guide : les prévisions (burndown, burn-up…) <b>ne remplacent pas l'empirisme</b> ; seul ce qui s'est déjà passé sert à décider. Une date unique serait prise pour une promesse → pression, qualité sacrifiée, transparence perdue.</p>
<div class="q">Q8. Burndown qui suit exactement la ligne idéale, Sprint après Sprint <span class="pts">1 pt</span></div>
<p class="sm"><b>C'est suspect, pas admirable.</b> Dans un travail complexe, le travail restant ne suit jamais une droite parfaite : du travail est découvert, des tâches sont plus longues ou plus courtes. Une courbe parfaite suggère un <b>manque de transparence</b> : données ajustées pour « faire bien », travail restant calculé comme « heures prévues − heures passées » (on mesure le temps consommé, pas le travail restant), estimations gonflées, ou travail découvert non ajouté. Le SM <b>pose des questions</b> (comment est calculée la courbe ? les éléments respectent-ils la DoD ?) et rappelle que le but est un Increment Terminé et l'Objectif de Sprint, pas de suivre une ligne.</p>
""")

add("X6", "X · Examen S1 2026-27 corrigé", "Partie IV — Q9 sans Rétro · Q10 prolonger le Sprint", f"""
<p class="xs muted">Vous êtes le Scrum Master : <b>ce que je fais</b> + justification par la théorie, les valeurs et les règles. 1 pt par situation.</p>
<div class="q">Q9. « Moins de temps perdu » : sous la pression, les Developers veulent supprimer la Rétrospective</div>
<div class="ans sm"><b>Je ne l'accepte pas, et je les aide à rendre la Rétro plus utile.</b><br>
<b>Règle :</b> la Sprint Retrospective est l'un des <b>5 événements</b> obligatoires ; elle <b>conclut le Sprint</b> et est l'occasion formelle d'inspecter et d'adapter la façon de travailler (individus, interactions, processus, outils, DoD). La supprimer, c'est supprimer l'<b>adaptation</b> précisément quand il y a un problème (le retard). Principe 12 du Manifeste : « à intervalles réguliers, l'équipe réfléchit et ajuste ».<br>
<b>Ce que je fais :</b> je garde la Rétro <b>dans sa timebox</b> (≤ 3 h pour 1 mois, donc plus courte pour 2 semaines, ≈ 1 h 30) et <b>centrée</b> sur « pourquoi sommes-nous en retard, que changer ? » ; on en sort 1 ou 2 actions concrètes ajoutées au prochain Sprint Backlog. Avec la direction, je mise sur la <b>transparence</b> : prévision en fourchette (Partie III), et c'est le <b>PO</b> qui renégocie le périmètre, jamais la qualité. Je protège un <b>rythme soutenable</b> (principe 8).<br>
<b>Valeurs :</b> courage (dire non à une fausse économie), ouverture, concentration.</div>
<div class="q">Q10. « Un peu plus de temps » : à 3 jours de la fin, les Developers veulent prolonger le Sprint d'un ou deux jours pour finir les tests</div>
<div class="ans sm"><b>Je refuse la prolongation et j'aide l'équipe à maximiser ce qui sera Terminé.</b><br>
<b>Règle :</b> le Sprint a une <b>durée fixe</b> (timebox) ; le suivant commence immédiatement. La cadence régulière rend la vélocité et les prévisions fiables ; prolonger cacherait le problème.<br>
<b>Maintenant :</b> au Daily, les Developers ré-inspectent le plan vers l'<b>Objectif de Sprint</b> : toute l'équipe se met sur les tests (travail collectif, pas de « c'est le travail du testeur ») et <b>renégocie le périmètre avec le PO</b> pour retirer ce qui ne pourra pas être fini. La <b>DoD ne baisse jamais</b>.<br>
<b>À la fin :</b> un élément non testé n'est <b>pas Terminé</b> : ni présenté en Revue, ni compté dans la vélocité ; il <b>retourne au Product Backlog</b>, où il sera réestimé et réordonné.<br>
<b>En Rétro :</b> pourquoi les tests arrivent-ils en fin de Sprint ? → tester au fil de l'eau, automatiser, prendre moins de travail en Planning, découper plus finement. <b>Valeurs :</b> engagement, courage, concentration ; pilier <b>transparence</b>.</div>
""")

add("X7", "X · Examen S1 2026-27 corrigé", "Partie IV — Q11 le héros du week-end · Q12 compétence rare", f"""
<div class="q">Q11. Hugo (senior, rattaché au DSI, 2 jours / semaine) restructure le code le week-end sans prévenir : lundi, les tests échouent, équipe démotivée</div>
<div class="ans sm"><b>Diagnostic :</b> travail <b>hors Sprint Backlog</b> (transparence perdue) · décision <b>individuelle</b> au lieu de l'autogestion collective · l'Increment ne respecte plus la <b>DoD</b> (tests en échec = rien n'est Terminé) · culture du « héros » contraire au <b>rythme soutenable</b> (P8) et au <b>respect</b> · <b>obstacle organisationnel</b> : membre à temps partiel qui dépend du DSI et non de l'équipe.<br>
<b>Ce que je fais :</b><br>
(1) <b>Tout de suite</b> : je facilite une décision <b>des Developers</b> pour retrouver un Increment stable (revenir à la dernière version qui passe les tests, ou corriger ensemble) ; le Daily replanifie pour protéger l'Objectif de Sprint. Je ne décide pas à leur place.<br>
(2) <b>Avec Hugo</b>, en privé et sans reproche : je reconnais l'intention (la dette technique est peut-être réelle) et j'explique comment on travaille ensemble.<br>
(3) <b>En Rétro</b> : accords d'équipe — toute restructuration devient un élément <b>visible</b> (dette technique dans le Product Backlog, ordonnée avec le PO, ou tâche du Sprint Backlog) ; revue de code et intégration continue « verte » obligatoires (ajoutées à la DoD) ; binômage pour partager la connaissance.<br>
(4) <b>Avec le DSI</b> : je traite l'obstacle — les demandes passent par le PO, et un membre de l'équipe doit être engagé envers l'équipe et son Objectif.<br>
<b>Valeurs :</b> respect, ouverture, engagement ; principes 8 et 11.</div>
<div class="q">Q12. Trois Scrum Teams, un même Product Backlog : toutes doivent modifier la base de données, seule Cindy maîtrise ce domaine</div>
<div class="ans sm"><b>Diagnostic :</b> <b>goulot d'étranglement</b> et dépendance entre équipes ; risque de surcharge de Cindy et de blocage des trois Objectifs de Sprint ; les équipes ne sont pas pleinement <b>pluridisciplinaires</b>.<br>
<b>Ce que je fais :</b> rendre la dépendance <b>transparente</b> dès l'affinement et la Sprint Planning (avec les autres SM) · aider le <b>PO</b> (unique, même Product Backlog, même Product Goal) à <b>ordonner</b> le backlog pour <b>étaler</b> les travaux BDD sur les 3 Sprints, les dépendances étant un critère d'ordonnancement · Cindy <b>conseille</b> les équipes (invitée en Planning, revues de schémas) plutôt que de tout faire · <b>partage de compétence</b> : binômes / mob programming avec un Developer de chaque équipe, guide de bonnes pratiques, scripts de migration versionnés · règles BDD communes dans la <b>DoD partagée</b> · à moyen terme, chaque équipe acquiert la compétence.<br>
<b>À éviter :</b> créer une « équipe BDD » séparée (sous-équipe, file d'attente) ou laisser Cindy travailler le soir pour suivre (rythme soutenable).<br>
<b>Valeurs :</b> respect, engagement, ouverture ; piliers transparence et adaptation.</div>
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

# =================================================================== L lexique — définitions clés (A → Z)
L = "L · Lexique — définitions clés"
add("L1", L, "Agilité · Scrum : rôles, événements, artefacts (A → Z)", GLOSS([
 ("Adaptation", "Pilier : ajuster processus ou produit <b>dès qu'un écart</b> est détecté, le plus vite possible."),
 ("Agilité", "Système de croyances (Simon Powers) : collaborer pour livrer en <b>incréments courts</b>, à moindre risque, en environnement complexe ; un <b>mindset</b>, 4 valeurs, 12 principes."),
 ("Annulation du Sprint", "Possible si l'Objectif de Sprint devient <b>obsolète</b> ; <b>seul le PO</b> peut annuler."),
 ("Autogestion", "La Scrum Team décide en interne <b>qui fait quoi, quand et comment</b> (self-managing)."),
 ("Daily Scrum", "<b>15 min</b> pour les Developers : inspecter le progrès vers l'Objectif de Sprint, adapter le Sprint Backlog, plan des 24 h."),
 ("Definition of Done", "Description <b>formelle</b> de l'état de l'Increment quand il satisfait les mesures de qualité ; engagement de l'Increment."),
 ("Developers", "Membres qui créent l'Increment : Sprint Backlog, qualité (DoD), adaptation du plan, responsabilité mutuelle."),
 ("Empirisme", "La connaissance vient de l'<b>expérience</b> ; décisions fondées sur des <b>faits observés</b>."),
 ("Increment", "Pas concret vers l'Objectif de Produit, <b>utilisable</b>, conforme à la DoD ; plusieurs possibles par Sprint."),
 ("Incrémental / itératif", "<b>Incrémental</b> : livrer par morceaux qui s'ajoutent · <b>itératif</b> : refaire et améliorer par cycles."),
 ("Inspection", "Pilier : examiner fréquemment artefacts et progrès (cadence = les 5 événements)."),
 ("Lean", "Maximiser la valeur en <b>éliminant le gaspillage</b> (Toyota) : valeur, flux, amélioration continue, autonomie, juste-à-temps."),
 ("Manifeste agile", "2001, Snowbird, 17 experts : <b>4 valeurs</b> (individus, logiciel opérationnel, collaboration client, adaptation au changement) et <b>12 principes</b>."),
 ("Product Backlog", "Liste <b>ordonnée et émergente</b> de ce qui est nécessaire pour améliorer le produit ; <b>seule source</b> de travail ; engagement : Product Goal."),
 ("Product Goal", "État futur du produit, <b>objectif à long terme</b> ; atteint ou abandonné avant le suivant."),
 ("Product Owner", "<b>Une personne</b> responsable de maximiser la valeur : Product Goal, éléments du PB, ordre, transparence ; peut déléguer, reste responsable."),
 ("Refinement", "Activité <b>continue</b> (pas un événement) : décomposer, préciser, ordonner, estimer les PBI."),
 ("Scrum", "Cadre de travail <b>léger, volontairement incomplet</b>, fondé sur l'empirisme et le Lean, pour résoudre des problèmes complexes."),
 ("Scrum Master", "Responsable de l'<b>efficacité</b> de la Scrum Team : établit Scrum, coache, retire les obstacles ; leader au service."),
 ("Scrum Team", "1 PO + 1 SM + Developers, <b>≤ 10 personnes</b>, pluridisciplinaire, autogérée, sans sous-équipes ni hiérarchie."),
 ("Sprint", "Conteneur de tous les événements, durée fixe <b>≤ 1 mois</b>, commence aussitôt après le précédent."),
 ("Sprint Backlog", "Objectif de Sprint (pourquoi) + PBI choisis (quoi) + plan (comment) ; par et pour les Developers."),
 ("Sprint Goal", "<b>Seul</b> objectif du Sprint, créé à la Planning ; engagement du Sprint Backlog."),
 ("Sprint Planning", "≤ 8 h : <b>pourquoi</b> (Sprint Goal), <b>quoi</b> (PBI), <b>comment</b> (plan)."),
 ("Sprint Retrospective", "≤ 3 h, conclut le Sprint : améliorer qualité et efficacité (personnes, outils, DoD) ; Scrum Team seule."),
 ("Sprint Review", "≤ 4 h : inspecter l'Increment avec les parties prenantes ; résultat : <b>Product Backlog ajusté</b> ; session de travail, pas une démo."),
 ("Timebox", "Durée <b>maximale</b> d'un événement (le Daily dure toujours 15 min)."),
 ("Transparence", "Pilier : travail et processus <b>visibles</b> pour ceux qui font et ceux qui reçoivent."),
 ("Valeurs (5)", "<b>Engagement, Concentration, Ouverture, Respect, Courage</b>."),
]))

add("L2", L, "Pratiques complémentaires · estimation · suivi (A → Z)", GLOSS([
 ("1-2-4-All", "Facilitation du Daily : 1 min seul → 2 min à 2 → 4 min à 4 → partage à tous ; soutient l'<b>Ouverture</b>."),
 ("Burndown chart", "Travail <b>restant</b> en fonction du temps, mis à jour chaque jour ; projette une tendance."),
 ("Burn-up chart", "Travail <b>terminé</b> cumulé face au périmètre total ; montre aussi les ajouts de périmètre."),
 ("Buy a Feature", "Priorisation : chaque partie prenante « achète » des fonctionnalités avec un budget (≈ 50-60 % du coût total)."),
 ("Capacité", "Disponibilité réelle de l'équipe pour le prochain Sprint (absences, jours fériés) ; ajuste la prévision."),
 ("CFD", "Diagramme de flux cumulés : bandes To Do / Doing / Done ; bande « Doing » qui grossit = goulot."),
 ("Critères d'acceptation", "Conditions qu'<b>une</b> story doit remplir (Étant donné que… lorsque… alors…) ; ≠ DoD (tous les PBI)."),
 ("Dette technique", "Raccourcis de qualité qui coûteront plus tard (refactoring, tests manquants)."),
 ("Effet tunnel", "Cascade : le client ne voit rien entre le cahier des charges et la livraison → mauvaises surprises tardives."),
 ("Elevator Pitch", "Vision produit en 6 éléments (G. Moore) : pour · qui souhaitent · notre produit est · qui · à la différence de · permet de."),
 ("Epic", "User story trop grosse pour un Sprint ; à <b>découper</b>."),
 ("Fibonacci", "Échelle relative 1, 2, 3, 5, 8, 13, 21… : les écarts grandissent avec l'incertitude."),
 ("INVEST", "Qualité d'une story (Bill Wake) : <b>I</b>ndépendante, <b>N</b>égociable, <b>V</b>aleur, <b>E</b>stimable, <b>S</b>mall, <b>T</b>estable."),
 ("Kanban", "Gestion visuelle du flux, juste-à-temps : tableau To Do / Doing / Done, blocages visibles."),
 ("MoSCoW", "Priorisation : <b>Must</b> (indispensable) · <b>Should</b> (important, contournable) · <b>Could</b> (bonus) · <b>Won't</b> (pas cette fois)."),
 ("Planning Poker", "Estimation relative : cartes cachées révélées ensemble, extrêmes s'expliquent, <b>consensus</b> (jamais la moyenne)."),
 ("Product Vision Board", "Vision produit en tableau (R. Pichler) : vision, groupe cible, besoins, produit, objectifs business."),
 ("Release", "Mise à disposition d'un ensemble de fonctionnalités, souvent sur plusieurs Sprints."),
 ("Sprint 0", "Pratique <b>hors Guide</b> de démarrage (environnement, vision) ; doit rester court."),
 ("Starfish", "Rétrospective (P. Kua) : Start, Stop, More, Less, Keep ; vote 1 Start + 1 Stop."),
 ("Story point", "Unité <b>relative</b> de taille = effort + complexité + incertitude ; propre à chaque équipe."),
 ("Tâche", "Élément du plan du Sprint Backlog (souvent ≤ 1 jour) issu de la décomposition d'un PBI."),
 ("User story", "Besoin exprimé du point de vue de l'utilisateur : « En tant que… je veux… afin de… »."),
 ("Vélocité", "Somme des points des stories <b>terminées (DoD)</b> pendant un Sprint ; sert à prévoir, ne s'impose pas."),
 ("Vision produit", "Idée du futur produit à court, moyen, long terme ; donne du sens et aligne ; point de départ de la stratégie."),
]))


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

# =================================================================== N notes « Doc SCRUM » — schémas du cours
# Une page claire par point des notes manuscrites : schéma événements, user story (US · INVEST · MoSCoW · Planning Poker),
# vélocité, 1-2-4-All, Starfish, Definition of Done (création, slides 215-218).
NOTES_CSS = """
svg.dg{display:block;width:100%;height:auto;margin:.4mm 0 1.4mm}
svg.dg text{font-family:"Segoe UI",Arial,sans-serif}
.usc{border:1.3pt solid #000;border-radius:1mm;font-size:7pt;line-height:1.25;margin:0 0 1.6mm}
.usc .hd{display:grid;grid-template-columns:2fr 1fr 1fr;border-bottom:1pt solid #000}
.usc .hd div{padding:.6mm 1.2mm;border-right:.6pt solid #000}.usc .hd div:last-child{border-right:0}
.usc .lb{background:#000;color:#fff;font-weight:700;font-size:6.4pt;letter-spacing:.05em;text-transform:uppercase;padding:.3mm 1.2mm}
.usc .bd{padding:.7mm 1.4mm}
.nest{border:1.4pt solid #000;border-radius:1.4mm;padding:1mm 1.6mm 1.6mm;margin:0 0 1.6mm;font-size:6.8pt;line-height:1.2}
.nest .nt{font-weight:900;font-size:7.6pt;text-transform:uppercase;letter-spacing:.04em}
.nest .nest{margin:1mm 0 0}
.nest.n2{border-style:dashed}.nest.n1{background:#e8e8e8}
.mq{display:grid;grid-template-columns:1fr 1fr;gap:1.4mm;margin:0 0 1.6mm}
.mq div{border:1.1pt solid #000;padding:1mm 1.4mm;font-size:6.9pt;line-height:1.22}
.mq div b.l{display:block;font-size:8.4pt}
.mq div.m{background:#000;color:#fff}.mq div.s{background:#d6d6d6}.mq div.w{border-style:dashed}
.cards{display:flex;gap:1mm;margin:.6mm 0 1.6mm}
.cards span{flex:1;border:1pt solid #000;border-radius:1mm;text-align:center;font-weight:900;font-size:8.2pt;padding:1.4mm 0}
.calc{font-family:Consolas,"Courier New",monospace;font-size:7pt;background:#efefef;padding:1mm 1.6mm;margin:0 0 1.6mm;line-height:1.3}
"""

ARROW = '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#000"/></marker></defs>'


def _bx(x, y, w, h, lines, fill="#fff", fg="#000", r=4, dash=False, nb=1):
    """Boîte SVG avec lignes de texte centrées ; la 1re ligne en gras."""
    d = ' stroke-dasharray="4 2"' if dash else ""
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="#000" stroke-width="1.4"{d}/>']
    n = len(lines)
    for i, t in enumerate(lines):
        ty = y + h / 2 + (i - (n - 1) / 2) * 11 + 3.5
        fw, fs = ("800", 10.5) if i < nb else ("400", 8.6)
        out.append(f'<text x="{x + w / 2}" y="{ty}" text-anchor="middle" font-size="{fs}" font-weight="{fw}" fill="{fg}">{t}</text>')
    return "".join(out)


def _ar(path, label="", lx=0, ly=0):
    s = f'<path d="{path}" fill="none" stroke="#000" stroke-width="1.5" marker-end="url(#ah)"/>'
    if label:
        s += f'<text x="{lx}" y="{ly}" font-size="8.2" font-style="italic" text-anchor="middle">{label}</text>'
    return s


SVG_EVENTS = ('<svg class="dg" viewBox="0 0 520 262">' + ARROW
    + _bx(4, 92, 82, 62, ["Product", "Backlog", "Product Goal", "(PO)"], nb=2)
    + _ar("M86,123 L100,123")
    + _bx(102, 92, 82, 62, ["Sprint", "Planning", "≤ 8 h", "pourquoi·quoi·comment"], nb=2)
    + _ar("M184,123 L198,123")
    + _bx(200, 92, 78, 62, ["Sprint", "Backlog", "Sprint Goal", "(Developers)"], nb=2)
    + _ar("M278,123 L294,123")
    + '<circle cx="345" cy="123" r="50" fill="#e8e8e8" stroke="#000" stroke-width="2"/>'
    + '<text x="345" y="116" text-anchor="middle" font-size="13" font-weight="900">SPRINT</text>'
    + '<text x="345" y="130" text-anchor="middle" font-size="8.6">≤ 1 mois · durée fixe</text>'
    + '<text x="345" y="141" text-anchor="middle" font-size="8.6">conteneur des événements</text>'
    + '<circle cx="345" cy="34" r="31" fill="#000" stroke="#000"/>'
    + '<text x="345" y="31" text-anchor="middle" font-size="9.5" font-weight="800" fill="#fff">Daily Scrum</text>'
    + '<text x="345" y="43" text-anchor="middle" font-size="8.4" fill="#fff">15 min / 24 h</text>'
    + _ar("M322,77 C305,68 305,58 312,50") + _ar("M378,50 C385,58 385,68 368,77")
    + _ar("M395,123 L410,123")
    + _bx(412, 92, 104, 62, ["Increment", "utilisable", "engagement : DoD", "(plusieurs possibles)"], fill="#000", fg="#fff")
    + _ar("M464,154 L464,180")
    + _bx(412, 182, 104, 60, ["Sprint Review", "≤ 4 h · avant-dernier", "inspecte l'Increment", "→ PB ajusté"])
    + _ar("M412,212 L372,212")
    + _bx(250, 182, 120, 60, ["Sprint Retrospective", "≤ 3 h · conclut le Sprint", "personnes, outils, DoD", "→ améliorations"])
    + _ar("M250,212 L45,212 L45,156", "Sprint suivant : commence immédiatement", 148, 207)
    + '<text x="148" y="232" text-anchor="middle" font-size="8.2" font-style="italic">feedback de la Review → Product Backlog ajusté</text>'
    + '<text x="6" y="12" font-size="8.6" font-weight="800">Timeboxes = maximum pour un Sprint d\'1 mois</text>'
    + '<text x="6" y="24" font-size="8.2">(Daily : toujours 15 min)</text>'
    + '<text x="516" y="12" text-anchor="end" font-size="8.2" font-weight="800">Refinement = activité</text>'
    + '<text x="516" y="24" text-anchor="end" font-size="8.2">continue, PAS un événement</text>'
    + "</svg>")


def _star():
    """Étoile Starfish : 5 branches Start · Stop · More · Less · Keep."""
    import math
    cx, cy, R, r = 260, 118, 108, 44
    pts = []
    for k in range(10):
        a = math.radians(-90 + k * 36)
        rad = R if k % 2 == 0 else r
        pts.append(f"{cx + rad * math.cos(a):.1f},{cy + rad * math.sin(a):.1f}")
    s = f'<polygon points="{" ".join(pts)}" fill="#efefef" stroke="#000" stroke-width="1.8"/>'
    for k in range(5):  # rayons du centre vers les creux = 5 secteurs
        a = math.radians(-90 + (2 * k + 1) * 36)
        s += f'<line x1="{cx}" y1="{cy}" x2="{cx + r * math.cos(a):.1f}" y2="{cy + r * math.sin(a):.1f}" stroke="#000" stroke-width="1"/>'
    labels = [("START", "commencer"), ("STOP", "arrêter"), ("LESS", "faire moins"), ("KEEP", "continuer"), ("MORE", "faire plus")]
    for k, (a_, b_) in enumerate(labels):
        a = math.radians(-90 + k * 72)
        x, y = cx + 66 * math.cos(a), cy + 66 * math.sin(a)
        s += f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="middle" font-size="12" font-weight="900">{a_}</text>'
        s += f'<text x="{x:.1f}" y="{y + 11:.1f}" text-anchor="middle" font-size="8.4">{b_}</text>'
    side = [(8, 70, "start", "More : ce qu'on fait bien"), (8, 82, "start", "→ en faire plus"),
            (512, 70, "end", "Stop : ce qui n'apporte pas"), (512, 82, "end", "de valeur → à arrêter"),
            (8, 196, "start", "Keep : pratiques qui ont produit"), (8, 208, "start", "un changement positif → garder"),
            (512, 196, "end", "Less : coûte plus (temps, énergie)"), (512, 208, "end", "que la valeur créée → réduire"),
            (8, 14, "start", "Start : que commencer au"), (8, 26, "start", "prochain Sprint pour mieux"), (8, 38, "start", "travailler et livrer ?")]
    for x, y, a, t in side:
        s += f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="8.4">{t}</text>'
    return f'<svg class="dg" viewBox="0 0 520 232">{s}</svg>'


SVG_STAR = _star()


def _124():
    """1-2-4-All : seul → paires → quatre → tous."""
    dot = lambda x, y: f'<circle cx="{x}" cy="{y}" r="6" fill="#000"/>'
    s = ARROW
    cols = [(10, "1", "1 min · seul", "réflexion silencieuse", [(55, 40)]),
            (138, "2", "2 min · par paires", "idées construites à 2", [(172, 40), (196, 40)]),
            (266, "4", "4 min · par quatre", "similitudes, différences", [(296, 32), (320, 32), (296, 50), (320, 50)]),
            (394, "ALL", "toute l'équipe", "l'idée qui se démarque", [(420 + 14 * i, 32 + 18 * j) for i in range(5) for j in range(2)])]
    for x, n, t1, t2, dots in cols:
        s += f'<rect x="{x}" y="4" width="114" height="96" rx="5" fill="#fff" stroke="#000" stroke-width="1.4"/>'
        s += "".join(dot(a, b) for a, b in dots)
        s += f'<text x="{x + 57}" y="76" text-anchor="middle" font-size="10.5" font-weight="900">{n} · {t1}</text>'
        s += f'<text x="{x + 57}" y="90" text-anchor="middle" font-size="8.6">{t2}</text>'
    for x in (124, 252, 380):
        s += _ar(f"M{x},52 L{x + 13},52")
    return f'<svg class="dg" viewBox="0 0 512 104">{s}</svg>'


SVG_124 = _124()

add("N1", "N · Notes « Doc SCRUM » — schémas du cours", "Schéma des événements Scrum (le cycle du Sprint)", f"""
{SVG_EVENTS}
{H("Lire le schéma — à reproduire à l'examen")}
{T(["Événement", "Timebox (1 mois)", "Qui", "Inspecte →", "Produit / adapte"], [
 ["<b>Sprint</b>", "≤ 1 mois", "Scrum Team", "contient tout", "≥ 1 Increment « Done »"],
 ["<b>Sprint Planning</b>", "8 h", "Scrum Team", "PB, Product Goal, DoD, vélocité + capacité", "Sprint Goal + Sprint Backlog"],
 ["<b>Daily Scrum</b>", "15 min", "Developers", "progrès vers le Sprint Goal", "plan des 24 h suivantes"],
 ["<b>Sprint Review</b>", "4 h", "Scrum Team + parties prenantes", "Increment, marché, Product Goal", "Product Backlog ajusté"],
 ["<b>Sprint Retrospective</b>", "3 h", "Scrum Team seule", "personnes, interactions, outils, DoD", "améliorations (+ DoD)"]], [18, 11, 17, 29, 25])}
{H("Le flux de la Sprint Planning (slide 143)")}
<div class="flow"><div class="st"><b>Entrées</b>DoD · Scrum Team (<strong>vélocité + capacité</strong>) · engagements de la Rétro (facultatifs) · Product Backlog (Product Goal + PBI)</div><div class="ar">→</div><div class="st"><b>1 Pourquoi</b>définir le Sprint Goal</div><div class="ar">→</div><div class="st"><b>2 Quoi</b>analyser, évaluer, sélectionner les PBI</div><div class="ar">→</div><div class="st"><b>3 Comment</b>décomposer en un plan réalisable</div></div>
<p class="sm"><b>Sortie : Sprint Backlog = Objectif du Sprint + Prévision (PBI) + Plan.</b> 3 artefacts ↔ 3 engagements : PB ↔ <b>Product Goal</b> · SB ↔ <b>Sprint Goal</b> · Increment ↔ <b>DoD</b>. Détails : D1-D3, E1-E2.</p>
{KEY("Ordre : Planning → Daily × n → Review (avant-dernier) → Retro (conclut). 5 événements = Sprint + 4. Le Sprint suivant commence immédiatement.")}
""")

add("N2", "N · Notes « Doc SCRUM » — schémas du cours", "User Story — schéma de la carte (slides 176-180)", f"""
<p class="sm">La user story (US) est <b>une façon d'exprimer un besoin</b> dans le Product Backlog. Pratique <b>complémentaire</b> (le Scrum Guide ne l'impose pas).</p>
<div class="two"><div>
<div class="usc"><div class="lb">Product Backlog — User Story (modèle)</div><div class="hd"><div><b>Titre :</b> …</div><div><b>Priorité :</b> …</div><div><b>Estim. :</b> …</div></div>
<div class="bd"><b>En tant que</b> … [rôle, type d'utilisateur, acteur]<br><b>Je veux</b> … [réaliser une tâche, une action]<br><b>afin que je puisse</b> … [atteindre un objectif]</div>
<div class="lb">Critère d'acceptation</div><div class="bd"><b>Étant donné que</b> … [contexte]<br><b>lorsque</b> … [action menée]<br><b>alors</b> … [résultat observable]</div></div>
</div><div>
<div class="usc"><div class="lb">Exemple du cours (slide 177)</div><div class="hd"><div><b>Titre :</b> Ajout au panier</div><div><b>Priorité :</b> high</div><div><b>Estim. :</b> 3</div></div>
<div class="bd"><b>En tant qu'</b>acheteur en ligne<br><b>je veux</b> pouvoir ajouter des items à mon panier<br><b>afin que je puisse</b> enregistrer les achats que je souhaite faire</div>
<div class="lb">Critère d'acceptation</div><div class="bd"><b>Étant donné que</b> mon panier contient un seul article<br><b>lorsque</b> je clique pour ajouter un nouvel article<br><b>alors</b> le panier contient deux articles et le total est mis à jour</div></div>
</div></div>
{T(["Étant donné que", "Lorsque", "Alors (slide 180)"], [
 ["Le nom de l'utilisateur existe déjà", "L'acheteur clique sur « Créer un compte »", "Message d'erreur « Ce nom existe déjà »"],
 ["La liste des articles du panier est affichée", "L'acheteur clique sur « Supprimer du panier »", "Confirmation « Êtes-vous sûr de vouloir supprimer cet article ? »"]], [34, 33, 33])}
{H("Le parcours d'une US (accolade « User Story » des notes)")}
<div class="flow"><div class="st"><b>Écrire</b>carte : rôle · action · but + critères</div><div class="ar">→</div><div class="st"><b>INVEST</b>vérifier la qualité (N3)</div><div class="ar">→</div><div class="st"><b>Planning Poker</b>estimer la taille (N5)</div><div class="ar">→</div><div class="st"><b>MoSCoW</b>prioriser (N4)</div><div class="ar">→</div><div class="st"><b>PB ordonné</b>→ Sprint Planning</div></div>
<p class="sm"><b>Hiérarchie :</b> Product Goal → <b>Epic</b> (trop grosse) → <b>User Stories</b> (tiennent dans un Sprint) → <b>tâches</b> du Sprint Backlog (« coder la classe », « tester la story »…). Exemples du cours : investisseur → récapitulatif des placements ; client → suivi de commande pour être présent à la livraison ; recruteur → déposer des offres ; jeune diplômé → déposer un CV.</p>
{KEY("Rôle métier + action + bénéfice. Une « story » sans bénéfice ou avec un rôle « développeur » = tâche technique, pas une US.")}
""")

add("N3", "N · Notes « Doc SCRUM » — schémas du cours", "Les critères INVEST des US (Bill Wake, slides 181-184)", f"""
<p class="sm">Mnémonique créé par <b>Bill Wake</b> : ligne directrice pour un <b>PBI de bonne qualité</b>, en général au format user story — pour qu'elle puisse effectivement être incluse dans une itération.</p>
{T(["Critère", "Définition du cours", "Exemple du cours", "Question à se poser"], [
 ["<b>I</b> — Independent<br>indépendante", "Aussi indépendante que possible : réalisée, testée, livrée sans dépendre d'une autre US", "« Créer un compte » et « me connecter » sont <b>dépendantes</b> (la 2e exige la 1re)", "Peut-on la livrer seule ?"],
 ["<b>N</b> — Negotiable<br>négociable", "Pas un contrat : <b>invitation à une conversation</b> ; fruit d'une collaboration équipe / client (PO)", "« Rechercher des produits » : détails négociés en Planning", "Les détails sont-ils encore discutables ?"],
 ["<b>V</b> — Valuable<br>précieuse", "Valeur perceptible pour l'utilisateur / client ; sinon elle ne doit pas être faite", "Filtrer par prix → trouver selon son budget", "Qui en tire quel bénéfice ?"],
 ["<b>E</b> — Estimable", "Assez claire pour être estimée (temps, effort)", "Ajouter au panier : estimable par expérience", "Les Developers peuvent-ils la dimensionner ?"],
 ["<b>S</b> — Small<br>petite", "Réalisable dans <b>un seul Sprint</b> ; plus elle est petite, plus l'estimation est précise", "Ajouter au panier : faite dans un Sprint de 2 semaines", "Tient-elle dans un Sprint ?"],
 ["<b>T</b> — Testable", "Vérifiable pour être « terminée » (critères d'acceptation)", "Critères Given / When / Then", "Comment saura-t-on qu'elle est Done ?"]], [17, 33, 28, 22])}
{H("Exercice type : la story respecte-t-elle INVEST ?")}
{T(["Story", "Critère violé", "Correction"], [
 ["« En tant qu'utilisateur je veux gérer tout mon compte »", "<b>S, E</b> (epic)", "Découper : modifier mon e-mail / changer mon mot de passe / supprimer mon compte"],
 ["« Le site doit être rapide »", "<b>T</b> (non mesurable)", "« Page produit affichée en &lt; 2 s pour 1 000 utilisateurs simultanés »"],
 ["« Créer la table SQL Commandes »", "<b>V</b> (aucune valeur utilisateur)", "Tâche technique de la story « passer une commande »"],
 ["« Payer » ne peut se faire qu'après « Créer le panier »", "<b>I</b>", "Ordonner, ou découper autrement (paiement d'un article unique)"],
 ["Story copiée d'un cahier des charges figé", "<b>N</b>", "La traiter comme base de conversation avec le PO"]], [38, 20, 42])}
{KEY("INVEST = qualité d'UNE story (avant le Sprint). DoD = qualité de TOUS les PBI (pour être Done). Critères d'acceptation = rendent la story Testable.")}
""")

add("N4", "N · Notes « Doc SCRUM » — schémas du cours", "MoSCoW — technique de priorisation (slides 189-194, 199)", f"""
<div class="mq">
<div class="m"><b class="l">M — Must have</b>DOIT être fait : exigence <b>essentielle</b>, non négociable. Si elle n'est pas faite, <b>le projet / la release échoue</b>. = priorité haute.</div>
<div class="s"><b class="l">S — Should have</b>DEVRAIT être fait si possible : essentielle mais <b>pas vitale</b> ; si absente on peut la <b>contourner et la livrer plus tard</b>.</div>
<div><b class="l">C — Could have</b>« Bien à avoir » : pas nécessaire à la fonction principale ; impact <b>beaucoup plus faible</b> si ignorée → <b>première dépriorisée</b>.</div>
<div class="w"><b class="l">W — Won't / Would have</b>Pas pour cette version (peut-être plus tard). Gère les attentes et <b>prévient la dérive du périmètre</b> (scope creep).</div>
</div>
{T(["Catégorie", "Exemples e-commerce du cours (slide 194)"], [
 ["<b>Must</b>", "Rechercher des produits par nom · ajouter des articles au panier"],
 ["<b>Should</b>", "Filtrer les produits par catégorie · voir des recommandations de produits similaires"],
 ["<b>Could</b>", "Suivre l'état de ma commande · laisser des avis sur les produits achetés"],
 ["<b>Won't (Would)</b>", "Points de fidélité pour des réductions · enregistrer plusieurs adresses de livraison"]], [16, 84])}
{H("Est-ce vraiment un Must ? (3 questions du cours)")}
{OL(["Que se passera-t-il si cette initiative n'est pas incluse dans cette version ?", "Y a-t-il un moyen plus simple de l'accomplir ?", "Le produit fonctionnera-t-il sans elle ? → s'il ne fonctionne pas, ou si la version n'a plus de sens : <b>Must</b>."])}
{H("Méthode d'application (template slide 199)")}
<p class="sm">(1) Lister les US de la version · (2) le <b>PO</b> les classe avec les parties prenantes dans les 4 colonnes · (3) tester chaque Must avec les 3 questions · (4) ordonner le PB : Must → Should → Could ; les Won't restent hors de la version. Si un Must ou Should grossit, on sacrifie d'abord les <b>Could</b>.</p>
{BOX("Exemple d'examen : rendez-vous médicaux", "<b>M</b> : rechercher un médecin, réserver un créneau, s'authentifier · <b>S</b> : annuler / déplacer, rappel SMS · <b>C</b> : avis sur le médecin, historique · <b>W</b> : téléconsultation vidéo. Justifier chaque Must par « sans elle, le produit ne remplit pas son objectif ».", "g")}
{KEY("Le PO priorise (ordonne le PB) ; MoSCoW et Buy a Feature (F3) sont des outils complémentaires, pas des règles du Guide.")}
""")

add("N5", "N · Notes « Doc SCRUM » — schémas du cours", "Planning Poker — estimer les US (slides 185-188)", f"""
<p class="sm">Outil très populaire pour estimer les PBI ; il <b>minimise l'ancrage</b> : chaque Developer joue une carte <b>cachée</b>, toutes sont révélées <b>en même temps</b>. Estimation <b>relative</b> (comparaison), pas en heures.</p>
<div class="cards"><span>0</span><span>½</span><span>1</span><span>2</span><span>3</span><span>5</span><span>8</span><span>13</span><span>20</span><span>40</span><span>100</span><span>?</span><span>pause</span></div>
<div class="flow"><div class="st"><b>1 Comprendre</b>le PO présente le PBI, on pose les questions</div><div class="ar">→</div><div class="st"><b>2 Choisir</b>chaque Developer choisit une carte en secret</div><div class="ar">→</div><div class="st"><b>3 Révéler</b>toutes les cartes en même temps</div><div class="ar">→</div><div class="st"><b>4 Expliquer</b>le plus haut et le plus bas argumentent</div><div class="ar">→</div><div class="st"><b>5 Rejouer</b>jusqu'au consensus → PBI suivant</div></div>
{H("Exemple corrigé : « Filtrer les produits par prix »")}
{T(["Tour", "Cartes des 5 Developers", "Ce qui se passe"], [
 ["1", "3 · 5 · 5 · 13 · 3", "Écart trop grand. Le <b>13</b> explique (index BDD à créer, risque de performance) ; le <b>3</b> explique (composant de filtre déjà existant)."],
 ["2", "5 · 5 · 8 · 5 · 5", "Presque consensus ; courte discussion, le 8 se rallie."],
 ["Résultat", "<b>5 points</b>", "On prend la valeur <b>la plus proche du consensus</b>, <b>pas la moyenne</b> (5,6 n'existe pas)."]], [12, 26, 62])}
{T(["Notion", "À retenir"], [
 ["Taille d'une story", "<b>Effort</b> (quantité de travail) + <b>complexité</b> (difficulté) + <b>incertitude</b> (ce qu'on ignore)"],
 ["Relatif", "Comparer à une story de référence est plus facile et plus fiable qu'estimer dans l'absolu (peinture → m², livraison → km)"],
 ["Échelles", "Suite de <b>Fibonacci</b> (modifiée), <b>tailles de t-shirt</b> XS-XL, fruits ; les grands écarts reflètent l'incertitude"],
 ["Qui joue ?", "<b>Les Developers</b> uniquement ; le PO clarifie (ne vote pas), le SM facilite"],
 ["Carte ? / 13+", "Story pas comprise ou trop grosse → la clarifier / la <b>découper</b> (Small d'INVEST)"],
 ["Quand ?", "Pendant le <b>refinement</b> du Product Backlog (TP Jira : refinement hebdomadaire) ou en Planning"]], [22, 78])}
{KEY("Cartes cachées puis révélées ensemble · le plus haut et le plus bas s'expliquent · consensus, jamais la moyenne · ce sont les Developers qui estiment.")}
""")

add("N6", "N · Notes « Doc SCRUM » — schémas du cours", "Calcul de la vélocité d'une équipe — méthode + exemples", f"""
<p class="sm"><b>Vélocité</b> = somme des points des US <b>terminées (conformes à la DoD)</b> pendant un Sprint. Elle sert d'entrée à la Sprint Planning (« Scrum Team : <b>vélocité + capacité</b> », slide 143). Sans DoD claire, <b>aucune vélocité significative</b> (slide 173).</p>
{H("1. Vélocité d'un Sprint")}
<div class="calc">Sprint 3 : US-A 5 pts Done · US-B 3 pts Done · US-C 8 pts Done · US-D 5 pts « à 90 % » (tests non faits)<br>Vélocité = 5 + 3 + 8 = <b>16 pts</b>  (US-D compte 0 : pas Done → retour au Product Backlog, pas de points partiels)</div>
{H("2. Vélocité moyenne et fourchette")}
<div class="calc">Sprints 1-4 : 18, 22, 20, 24<br>Moyenne = (18+22+20+24) / 4 = 84 / 4 = <b>21 pts/Sprint</b><br>Pessimiste = moyenne des 3 plus faibles = (18+20+22) / 3 = <b>20</b>  ·  Optimiste = plus forte = <b>24</b></div>
{H("3. Prévoir la date de livraison")}
<div class="calc">Reste au Product Backlog : 105 pts · Sprints de 2 semaines<br>Moyenne : 105 / 21 = 5 Sprints · Pessimiste : 105 / 20 = 5,25 → 6 · Optimiste : 105 / 24 = 4,4 → 5<br>→ <b>5 à 6 Sprints = 10 à 12 semaines</b> (on arrondit toujours au Sprint supérieur)</div>
{H("4. Ajuster par la capacité du prochain Sprint")}
<div class="calc">Habituel : 5 Developers × 10 jours = 50 jours-personne pour 21 pts<br>Sprint suivant : 1 congé de 5 j + 1 jour férié pour tous (5 j) → 50 − 5 − 5 = 40 jours<br>Prévision = 21 × 40 / 50 = 16,8 → <b>≈ 16 pts</b> : on prend les PBI dans l'ordre du PB jusqu'à ~16</div>
{T(["Piège", "Bonne réponse"], [
 ["« Le PO informe l'équipe de la vélocité requise » (slide 157)", "<b>Faux</b> : la vélocité se <b>mesure</b>, elle ne s'impose pas ; les Developers choisissent ce qu'ils peuvent faire"],
 ["Comparer la vélocité de deux équipes", "Impossible : les points sont relatifs à chaque équipe"],
 ["Augmenter la vélocité en gonflant les estimations / en baissant la qualité", "Perte de transparence ; la DoD ne baisse jamais"],
 ["Prévision = engagement ferme", "Non : <b>prévision</b> empirique, revue à chaque Review (seul le passé sert à prévoir)"]], [42, 58])}
<p class="xs">Calcul de l'examen 2026-27 : X5 · exercices supplémentaires : K4.</p>
""")

add("N7", "N · Notes « Doc SCRUM » — schémas du cours", "1-2-4-All au Daily Scrum · Starfish rétrospective", f"""
{H("1-2-4-All — faciliter le Daily Scrum (slides 212-214)")}
<p class="sm">« Structure libératrice » : toutes les voix sont entendues. Question posée : <b>« Quelles opportunités voyez-vous pour progresser sur l'Objectif de Sprint de l'équipe ? »</b></p>
{SVG_124}
<p class="sm">(1) <b>1 min</b> de réflexion <b>silencieuse</b> seul · (2) <b>2 min par paires</b> : générer des idées à partir de l'auto-réflexion · (3) <b>4 min par quatre</b> : partager, développer, noter similitudes, différences, modèles · (4) <b>All</b> : « Quelle idée s'est vraiment démarquée ? » chaque groupe partage. Soutient la valeur Scrum d'<b>Ouverture</b> : chacun partage en sécurité. Daily = 15 min, pour les Developers, structure libre.</p>
{H("Starfish Retrospective (Patrick Kua, slides 200-202)")}
{SVG_STAR}
{OL(["Dessiner une étoile au tableau, 5 sections : <b>Start, Stop, More, Less, Keep</b> ; expliquer les questions de chaque zone.",
 "Les participants génèrent un maximum d'idées par zone, les inscrivent et les lisent à voix haute.",
 "Discussion courte : souligner <b>tendances et modèles</b>.",
 "Chacun <b>vote pour 1 élément Start et 1 élément Stop</b>.",
 "Explorer les Start et Stop les plus votés → <b>changements mesurables / expériences</b> pour le prochain Sprint."])}
{KEY("1-2-4-All → Daily (valeur Ouverture). Starfish → Rétrospective (vote 1 Start + 1 Stop). Les deux sont des pratiques complémentaires.")}
""")

add("N8", "N · Notes « Doc SCRUM » — schémas du cours", "Definition of Done — définir et créer la DoD (slides 215-218)", f"""
<p class="sm"><b>Définition (slide 215)</b> : la DoD est atteinte lorsque toutes les conditions qu'un produit logiciel doit satisfaire sont remplies et prêtes à être acceptées par un utilisateur, client, équipe ou système. Elle <b>assure la qualité</b>, <b>réduit les retouches</b> et empêche une story non conforme d'être promue ou livrée. <b>Guide</b> : description formelle de l'état de l'Increment quand il satisfait les mesures de qualité ; engagement de l'<b>Increment</b>.</p>
<div class="two"><div>
{H("Step 1 — rendre les activités transparentes")}
<p class="sm">L'équipe liste <b>toutes les activités</b> à faire avant qu'un PBI soit considéré terminé et l'Increment livrable : <b>un post-it par activité</b> (coder, revue de code, tests unitaires, intégration, régression, performance, UAT, doc utilisateur, déploiement…).</p>
{H("Step 2 — 3 boîtes emboîtées")}
<p class="sm">Dessiner 3 cases, chacune <b>autour</b> de la précédente. <b>Now</b> = ce que l'équipe fait (ou devrait faire) <b>dans un Sprint</b> · <b>Next</b> = activités qu'on pourrait inclure avec <b>peu d'effort ou d'autorisation</b> · <b>Future</b> = tout le reste.</p>
<p class="sm"><b>Benchmark</b> : « Quelle est la DoD actuelle et qu'est-ce qui n'y est <b>pas</b> inclus ? » → Now = DoD actuelle ; Next / Future = pistes pour la <b>renforcer</b> en Rétrospective.</p>
</div><div>
<div class="nest"><span class="nt">Future</span> · déploiement continu en production, tests de charge, audit sécurité
<div class="nest n2"><span class="nt">Next</span> · tests de performance, tests de régression automatisés, doc utilisateur
<div class="nest n1"><span class="nt">Now</span> · code revu par un pair · tests unitaires verts · intégré à la branche principale · critères d'acceptation validés · approuvé par le PO</div></div></div>
<p class="xs">Schéma de la slide 218 : Now au centre, Next autour, Future à l'extérieur.</p>
</div></div>
{H("Exemple de DoD du cours : « Chercher un livre » (slide 171)")}
<p class="sm">Barre de recherche présente et fonctionnelle · résultats pertinents, critères titre / auteur · résultats clairs (titre, auteur, couverture) · clic → détails, « Emprunter / Ajouter au panier » selon disponibilité · données <b>cohérentes avec la BDD</b> · tests unitaires et d'intégration · performance · accessibilité · documentation · approbation du PO.</p>
{T(["Règle", "Conséquence"], [
 ["PBI non conforme à la DoD", "Ni livré <b>ni présenté</b> en Review → <b>retour au Product Backlog</b> ; 0 point de vélocité"],
 ["DoD = standard de l'organisation", "Toutes les Scrum Teams la suivent <b>au minimum</b> ; sinon la Scrum Team crée la sienne"],
 ["Plusieurs équipes, un produit", "<b>Une même DoD</b>, définie ensemble"],
 ["Qui s'y conforme ?", "Les <b>Developers</b> ; on la renforce en <b>Rétrospective</b>, jamais affaiblie en cours de Sprint"],
 ["DoD vs critères d'acceptation", "DoD : <b>tous</b> les PBI (qualité) · critères : <b>un</b> PBI (comportement)"]], [36, 64])}
<p class="xs">Suite : Increment et DoD (E2) · rédiger une DoD à l'examen (X4, K1) · checklist du cours (slide 170) : intégration, performance, stabilité, refactoring, UAT, doc utilisateur, régression, revues de code.</p>
""")


def _pillars():
    """Temple de l'empirisme : 3 piliers sur la base Confiance & Courage, toit Empirisme."""
    s = ('<polygon points="20,50 260,2 500,50" fill="#000"/>'
         '<text x="260" y="43" text-anchor="middle" font-size="11" font-weight="900" fill="#fff">EMPIRISME — décider sur des faits observés</text>'
         '<rect x="20" y="50" width="480" height="6" fill="#000"/>')
    for i, (t, a, b) in enumerate([("TRANSPARENCE", "« nous savons tous", "ce qui se passe »"),
                                   ("INSPECTION", "« vérifiez votre travail", "au fur et à mesure »"),
                                   ("ADAPTATION", "« OK pour changer de", "direction tactique »")]):
        x = 40 + i * 160
        s += f'<rect x="{x}" y="58" width="120" height="96" fill="#efefef" stroke="#000" stroke-width="1.4"/>'
        s += f'<text x="{x + 60}" y="96" text-anchor="middle" font-size="11" font-weight="900">{t}</text>'
        s += f'<text x="{x + 60}" y="114" text-anchor="middle" font-size="8.4" font-style="italic">{a}</text>'
        s += f'<text x="{x + 60}" y="125" text-anchor="middle" font-size="8.4" font-style="italic">{b}</text>'
    for x in (160, 320):
        s += f'<path d="M{x + 2},106 L{x + 36},106" stroke="#000" stroke-width="1.5" marker-end="url(#ah)"/>'
    s += ('<rect x="20" y="156" width="480" height="20" fill="#000"/>'
          '<text x="260" y="170" text-anchor="middle" font-size="10" font-weight="800" fill="#fff">BASE : CONFIANCE &amp; COURAGE + LES 5 VALEURS SCRUM</text>')
    return f'<svg class="dg" viewBox="0 0 520 180">{ARROW}{s}</svg>'


def _tunnel():
    """Effet tunnel (cascade) vs livraisons incrémentales."""
    s = ARROW
    s += '<text x="4" y="14" font-size="9.5" font-weight="900">CASCADE — effet tunnel</text>'
    s += '<rect x="4" y="20" width="60" height="28" fill="#fff" stroke="#000" stroke-width="1.3"/><text x="34" y="38" text-anchor="middle" font-size="8.6">Spécifications</text>'
    s += '<rect x="70" y="20" width="330" height="28" fill="#000"/><text x="235" y="38" text-anchor="middle" font-size="9" fill="#fff" font-weight="700">TUNNEL : le client ne voit rien (conception → code → tests)</text>'
    s += '<rect x="406" y="20" width="110" height="28" fill="#fff" stroke="#000" stroke-width="1.3"/><text x="461" y="31" text-anchor="middle" font-size="8.6">Livraison finale</text><text x="461" y="43" text-anchor="middle" font-size="8.2" font-style="italic">mauvaise surprise ?</text>'
    s += '<text x="4" y="68" font-size="9.5" font-weight="900">AGILE — Sprints courts, Increment visible à chaque Review</text>'
    for i in range(6):
        x = 4 + i * 86
        s += f'<rect x="{x}" y="74" width="78" height="26" rx="3" fill="#efefef" stroke="#000" stroke-width="1.2"/><text x="{x + 39}" y="91" text-anchor="middle" font-size="8.6">Sprint {i + 1} → Inc.</text>'
        s += f'<path d="M{x + 39},100 L{x + 39},114" stroke="#000" stroke-width="1.2" marker-end="url(#ah)"/>'
    s += '<text x="260" y="126" text-anchor="middle" font-size="8.6" font-style="italic">feedback client à chaque Sprint → risques levés tôt, changement accepté</text>'
    return f'<svg class="dg" viewBox="0 0 520 130">{s}</svg>'


SVG_PILLARS = _pillars()
SVG_TUNNEL = _tunnel()

add("N9", "N · Notes « Doc SCRUM » — schémas du cours", "Empirisme · 3 piliers · 5 valeurs · équipe Lean (slides 94-101)", f"""
{SVG_PILLARS}
<p class="sm"><b>Empirisme (slide 94)</b> : la connaissance vient de l'<b>expérience</b> et les décisions sont fondées sur des <b>faits observés</b>. Scrum est fondé sur l'empirisme et la <b>pensée Lean</b> ; approche <b>itérative et incrémentale</b> pour optimiser la prévisibilité et contrôler le risque. Les 4 événements dans le Sprint mettent en œuvre les 3 piliers.</p>
{T(["Pilier", "Définition (Guide / cours)", "Règle à citer", "Où dans Scrum"], [
 ["<b>Transparence</b>", "Processus et travail visibles pour ceux qui font et ceux qui reçoivent ; décisions fondées sur les 3 artefacts", "La transparence permet l'inspection ; inspection sans transparence = inefficace", "Artefacts, DoD, burndown, Kanban"],
 ["<b>Inspection</b>", "Inspecter fréquemment artefacts et progrès pour détecter les écarts", "L'inspection permet l'adaptation ; sans adaptation = infructueuse", "Cadence des 5 événements"],
 ["<b>Adaptation</b>", "Ajuster processus ou produit hors limites, le plus vite possible", "Plus difficile si l'équipe n'est pas autogérée", "Sprint Backlog (Daily), PB (Review), process (Rétro)"]], [15, 37, 28, 20])}
{H("Les 5 valeurs de Scrum (slides 99-101)")}
{T(["Valeur", "Sens", "Comportement observable"], [
 ["<b>Engagement</b>", "S'engager à atteindre les objectifs, se soutenir", "L'équipe vise le Sprint Goal ensemble"],
 ["<b>Concentration</b> (Focus)", "Le travail du Sprint d'abord", "Pas de travail hors Sprint Goal, pas de multitâche"],
 ["<b>Ouverture</b>", "Transparents sur le travail et les difficultés", "Dire « je suis bloqué » au Daily · 1-2-4-All"],
 ["<b>Respect</b>", "Personnes compétentes et indépendantes", "Les Developers décident du « comment »"],
 ["<b>Courage</b>", "Faire ce qu'il faut, affronter les problèmes difficiles", "Dire non à une baisse de qualité, annoncer un retard"]], [22, 38, 40])}
{H("Équipe Lean — pensée Lean (slide 95, origine Toyota)")}
<p class="sm">Maximiser la valeur en réduisant le gaspillage : (1) <b>éliminer le gaspillage</b> (attentes, fonctionnalités inutiles, processus lourds, révisions multiples) · (2) <b>focus sur la valeur</b> client · (3) <b>flux continu</b> · (4) <b>amélioration continue</b> par petits pas · (5) <b>autonomie des équipes</b> (identifient les problèmes, proposent des solutions) · (6) <b>juste-à-temps</b> (seulement les fonctionnalités nécessaires). Une équipe Lean = petite, autonome, pluridisciplinaire, qui mesure la valeur et supprime ce qui n'en apporte pas.</p>
{KEY("3 piliers (Transparence, Inspection, Adaptation) ≠ 5 valeurs (Engagement, Concentration, Ouverture, Respect, Courage) ≠ 4 valeurs du Manifeste. Voir aussi B3.")}
""")

add("N10", "N · Notes « Doc SCRUM » — schémas du cours", "XP · Scrum · Crystal · FDD · effet tunnel · mindset", f"""
<p class="sm">Slide 39 « Histoire de l'agilité » : <b>XP, Scrum, Crystal, FDD</b> existaient <b>avant</b> le Manifeste (Snowbird, février <b>2001</b>, 17 experts) ; le Manifeste fixe leurs dénominateurs communs et consacre le mot « agile ». <span class="xs muted">Détails ci-dessous : complément de culture générale (le cours ne donne que les noms).</span></p>
{T(["Méthode", "Auteurs · date", "Idée centrale", "Pratiques à citer"], [
 ["<b>Scrum</b>", "Ken Schwaber, Jeff Sutherland · 1995 (Guide 2020)", "Cadre <b>empirique</b> léger pour produits complexes", "3 responsabilités, 5 événements, 3 artefacts, Sprint ≤ 1 mois"],
 ["<b>XP</b> (eXtreme Programming)", "Kent Beck · 1996-1999", "Pousser à l'extrême les <b>bonnes pratiques d'ingénierie</b>", "Programmation en binôme, <b>TDD</b>, intégration continue, refactoring, petites releases, client sur site, rythme soutenable"],
 ["<b>Crystal</b>", "Alistair Cockburn · années 1990", "Famille de méthodes <b>centrées sur les personnes</b> ; « couleur » selon taille et criticité (Clear, Yellow, Orange, Red…)", "Livraisons fréquentes, amélioration réflexive, communication osmotique (même pièce)"],
 ["<b>FDD</b> (Feature Driven Development)", "Jeff De Luca, Peter Coad · 1997", "Piloté par les <b>fonctionnalités</b> (features) courtes, orientées client", "5 processus : modèle global → liste des features → planifier par feature → concevoir par feature → construire par feature"]], [17, 20, 30, 33])}
{H("L'effet tunnel — limite des méthodes classiques (slides 64-66)")}
{SVG_TUNNEL}
<p class="sm">Une fois le plan validé, le client ne voit <b>rien</b> jusqu'à la fin : <b>pas de jalons intermédiaires</b>, premiers écrans découverts tard, <b>mauvaises surprises en fin de cycle</b>, changement refusé, risques (performance, intégration, IHM) <b>levés tardivement</b> → correction coûteuse. <b>Réponse agile</b> : Sprints courts, Increment utilisable à chaque Sprint, Review avec les parties prenantes (transparence + inspection).</p>
{H("Growth mindset vs Fixed mindset (« l'agilité est un état d'esprit », slide 41)")}
{T(["", "Fixed mindset (état d'esprit fixe)", "Growth mindset (état d'esprit de croissance)"], [
 ["Capacités", "Innées, figées", "Se développent par l'effort et l'apprentissage"],
 ["Défis", "Évités (peur d'échouer)", "Recherchés : occasions d'apprendre"],
 ["Échec / erreur", "Preuve de ses limites, on le cache", "Information pour s'améliorer (empirisme)"],
 ["Feedback / critique", "Ignoré, vécu comme une attaque", "Utilisé pour progresser (Review, Rétro)"],
 ["Succès des autres", "Menace", "Source d'inspiration"],
 ["En Scrum", "« On a toujours fait comme ça »", "Inspection-adaptation, amélioration continue, courage, ouverture"]], [18, 38, 44])}
<p class="xs">Notion de Carol Dweck. Agilité (slide 41) : un <b>mindset</b>, décrit par <b>4 valeurs</b> et <b>12 principes</b>, visible dans chaque pratique.</p>
""")

add("N11", "N · Notes « Doc SCRUM » — schémas du cours", "Vision produit · Vision Board · Elevator Pitch", f"""
<p class="sm"><b>Vision produit</b> : idée du futur produit, ce qu'on entrevoit à court, moyen et long terme ; <b>point de départ de la stratégie</b> (« pas de vision, pas de stratégie, pas de produit »). Bien partagée, elle <b>donne du sens</b> (motivation), <b>aligne</b> tout le monde sur le même but et permet des <b>décisions autonomes</b> (priorisation, réalisation). Portée par le <b>PO</b> ; elle mène au <b>Product Goal</b>.</p>
{H("1. Product Vision Board (format tableau — Roman Pichler)")}
<table class="t"><colgroup><col style="width:25%"><col style="width:25%"><col style="width:25%"><col style="width:25%"></colgroup>
<tr><th colspan="4" style="text-align:center">VISION — le but ultime, pourquoi le produit existe</th></tr>
<tr><th>Groupe cible</th><th>Besoins</th><th>Produit</th><th>Objectifs business</th></tr>
<tr><td class="sm">Qui sont les clients / utilisateurs ?</td><td class="sm">Quel problème résout-il ? Quel bénéfice ?</td><td class="sm">Qu'est-ce que c'est ? 3-5 caractéristiques clés</td><td class="sm">Quel intérêt pour l'entreprise ? (revenu, part de marché…)</td></tr>
<tr><th colspan="4" style="text-align:center">Exemple OmniDrive (cas du cours)</th></tr>
<tr><td colspan="4" class="sm" style="text-align:center"><b>Vision</b> : rendre toute voiture existante autonome et plus sûre</td></tr>
<tr><td class="sm">Propriétaires de voitures</td><td class="sm">Pilote automatique sans racheter de voiture</td><td class="sm">Extension (rétro-ajustement) : conduite auto, évitement de collision, vitesse adaptative</td><td class="sm">Jalons de viabilité → tranches des 100 M$ de capital-risque</td></tr></table>
{H("2. Elevator Pitch (Geoffrey Moore, 6 éléments, à travailler en binôme)")}
{T(["Élément", "Contenu", "OmniDrive (slide 120)"], [
 ["<b>POUR</b>", "public concerné par le produit", "tous les propriétaires de voitures"],
 ["<b>QUI SOUHAITENT</b>", "le besoin des cibles", "avoir un pilote automatique dans leur voiture"],
 ["<b>NOTRE PRODUIT EST</b>", "ce qu'est le produit", "la solution de guidage OmniDrive, une extension aux voitures existantes"],
 ["<b>QUI</b>", "bénéfice majeur, utilité", "ajoute la conduite automatique, l'évitement des collisions, le contrôle adaptatif de la vitesse"],
 ["<b>À LA DIFFÉRENCE DE</b>", "pratique actuelle, concurrence", "la conduite manuelle ou la voiture Google"],
 ["<b>PERMET DE</b>", "différenciateurs majeurs", "ne pas acheter une nouvelle voiture : on améliore la sienne"]], [22, 28, 50])}
{BOX("Modèle à remplir à l'examen (rendez-vous médicaux)", "<b>Pour</b> les patients <b>qui souhaitent</b> obtenir vite un rendez-vous, <b>notre produit est</b> une application de réservation en ligne <b>qui</b> affiche les créneaux libres et confirme en 1 clic ; <b>à la différence</b> du téléphone au secrétariat, <b>il permet de</b> réserver 24 h/24 avec rappel automatique.", "g")}
{KEY("Vision = long terme, le « pourquoi ». Product Goal = objectif du PB (Guide). Sprint Goal = objectif d'un Sprint. Vision Board = tableau (Pichler) ; Elevator Pitch = phrase en 6 éléments (Moore).")}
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

# =================================================================== K études de cas d'entraînement
add("K1", "K · Études de cas — entraînement", "Méthode pour toute étude de cas (format de l'examen)", f"""
{H("1. Lire l'énoncé (5 min) — souligner 4 choses")}
<p class="sm"><b>Échéance</b> (3 mois, salon, rentrée…) · <b>utilisateurs</b> (un rôle = une famille de stories) · <b>contraintes</b> (sécurité, loi, performance, disponibilité, intégrations → stories non fonctionnelles ou DoD) · <b>équipe</b> (nb de Developers, durée des Sprints, capacité).</p>
{H("2. Banques de formulations")}
{T(["À produire", "Formule"], [
 ["Product Goal", "« D'ici [échéance], permettre à [utilisateurs] de [valeur principale] en respectant [contrainte clé]. » + engagement du Product Backlog, un seul à la fois, atteint ou abandonné."],
 ["User story F", "« En tant que [rôle précis], je souhaite [action] afin de [bénéfice métier]. » — jamais « en tant que développeur », jamais une tâche technique."],
 ["User story NF", "Sécurité : « En tant que [direction / patient], je souhaite que [l'accès soit authentifié / les données chiffrées] afin de [conformité / confiance]. » Performance : « … que chaque écran réponde en moins de [x] s afin de… ». Disponibilité, accessibilité, compatibilité mobile, sauvegardes."],
 ["Critère d'acceptation", "« Étant donné que [contexte], lorsque [action], alors [résultat observable]. »"],
 ["Justifier l'ordre", "Valeur (cœur du but, nb d'utilisateurs) · <b>risque</b> (technique, légal → tôt) · <b>dépendances</b> (prérequis avant) · <b>ROI</b> (valeur ÷ taille). Toujours 1 critère dominant par élément."],
 ["Objectif de Sprint", "« À la fin du Sprint, [utilisateur] peut [résultat utilisable de bout en bout]. » — un seul objectif, cohérent avec le Product Goal."],
 ["Sélection", "Additionner les tailles dans l'<b>ordre</b> jusqu'à la capacité, sans la dépasser ; marge au 1er Sprint (pas de vélocité connue). Ce sont les <b>Developers</b> qui sélectionnent, avec le PO."]], [20, 80])}
{H("3. Échelle de tailles à recopier (Fibonacci, relatif)")}
{T(["1-2", "3", "5", "8", "13", "21+"], [["Libellé, écran statique, champ", "Écran + règle simple", "Parcours complet avec règles", "Transverse (sécurité, perf.) ou intégration simple", "Intégration externe, paiement, données sensibles", "Epic → <b>à découper</b> (INVEST : Small)"]])}
{H("4. DoD : banque de critères (en choisir ≥ 4 adaptés au produit)")}
<p class="sm">Revue de code · tests unitaires et d'intégration réussis · tests de non-régression · critères d'acceptation validés · <b>approbation du PO</b> · sécurité (authentification, chiffrement, pas de données sensibles dans les logs) · performance (&lt; x s) · compatible web / mobile · accessible · documentation à jour · déployé en pré-production.</p>
{KEY("Erreurs qui coûtent des points : story technique, story sans « afin de », taille non Fibonacci, total sélectionné > capacité, Sprint Backlog « géré par le SM / PO », Product Goal qui est une liste de tâches.")}
""")

FE_PB = [
 ["1", "En tant que <b>client</b>, je souhaite consulter les restaurants ouverts près de chez moi afin de choisir un repas.", "F", "3", "1"],
 ["2", "En tant que <b>client</b>, je souhaite composer mon panier dans un restaurant afin de préparer ma commande.", "F", "5", "2"],
 ["3", "En tant que <b>client</b>, je souhaite payer en ligne par carte afin de valider ma commande.", "F", "8", "3"],
 ["4", "En tant que <b>restaurant</b>, je souhaite recevoir et accepter les commandes afin de les préparer à temps.", "F", "5", "4"],
 ["5", "En tant que <b>client</b>, je souhaite que mes données de paiement soient protégées (norme PCI-DSS, HTTPS) afin d'avoir confiance.", "<b>NF</b>", "8", "5"],
 ["6", "En tant que <b>livreur</b>, je souhaite voir les commandes prêtes et l'adresse de livraison afin de livrer rapidement.", "F", "5", "6"],
 ["7", "En tant que <b>client</b>, je souhaite suivre ma livraison en temps réel afin d'être chez moi à l'arrivée.", "F", "13", "7"],
 ["8", "En tant que <b>client</b>, je souhaite que l'application reste fluide (&lt; 2 s) le soir à l'heure de pointe afin de commander sans attendre.", "<b>NF</b>", "8", "8"],
 ["9", "En tant que <b>restaurant</b>, je souhaite gérer mon menu et marquer un plat indisponible afin d'éviter les annulations.", "F", "5", "9"],
 ["10", "En tant que <b>client</b>, je souhaite recevoir une notification à chaque étape afin de savoir où en est ma commande.", "F", "3", "10"],
 ["11", "En tant que <b>client</b>, je souhaite noter le restaurant et le livreur afin d'aider les autres clients.", "F", "3", "11"],
 ["12", "En tant que <b>gérant</b>, je souhaite voir le chiffre d'affaires par restaurant afin de piloter l'activité.", "F", "8", "12"],
]

add("K2", "K · Études de cas — entraînement", "Cas FoodExpress (livraison de repas) — énoncé · Q1 · Q2", f"""
{BOX("Énoncé (type examen, contexte des TD du prof)", "Une start-up de Casablanca lance « FoodExpress », application mobile de livraison de repas. Un salon professionnel a lieu dans <b>10 semaines</b> : la direction veut y montrer une version utilisable dans un quartier pilote. Équipe : PO, SM, <b>4 Developers</b> ; <b>Sprints de 2 semaines</b> ; capacité estimée <b>16 points</b>. Utilisateurs : <b>clients</b> (choisir, commander, payer, suivre), <b>restaurants</b> (recevoir les commandes, gérer le menu), <b>livreurs</b> (voir les courses), <b>gérant</b> (indicateurs). Contraintes : paiement sécurisé, application fluide aux heures de pointe, intégration avec la passerelle de paiement de la banque. <b>Q1</b> Product Goal · <b>Q2</b> backlog ≥ 12 (≥ 2 NF) estimé et ordonné · <b>Q3</b> justifier 3 rangs · <b>Q4</b> DoD · <b>Q5</b> Sprint 1.", "g")}
<p class="sm"><b>Q1 · Product Goal :</b> « <i>D'ici le salon, dans 10 semaines, permettre aux clients du quartier pilote de commander, payer en ligne et recevoir un repas d'un restaurant partenaire, avec un paiement sécurisé.</i> » Engagement du Product Backlog : cible unique de l'équipe, guide l'ordre du backlog et chaque Objectif de Sprint, inspecté en Revue.</p>
{T(["N°", "Élément (user story)", "Type", "Taille", "Rang"], FE_PB, [5, 71, 8, 8, 8])}
<p class="xs"><b>Total</b> 74 points · 5 Sprints × 16 = 80 points disponibles avant le salon → tout tient de justesse : les rangs 11-12 sont les premiers sacrifiés (Could have).</p>
""")

add("K3", "K · Études de cas — entraînement", "Cas FoodExpress — Q3 ordre · Q4 DoD · Q5 Sprint 1 · prévision", f"""
<div class="q">Q3. Justifier les 3 premiers rangs</div>
<p class="sm"><b>1 Consulter les restaurants</b> : <b>dépendance</b>, point d'entrée de tout parcours de commande, petite taille (3) donc ROI élevé. <b>2 Panier</b> : <b>valeur</b>, cœur du Product Goal, réutilise le catalogue du rang 1. <b>3 Paiement</b> : <b>risque</b> — intégration bancaire externe et sécurité : la traiter tôt laisse le temps de réagir si la banque tarde ; sans paiement, pas de commande réelle au salon.</p>
<div class="q">Q4. Definition of Done</div>
<p class="sm">Code revu · tests unitaires et d'intégration réussis · critères d'acceptation validés par le PO · testé sur Android et iOS · paiement en HTTPS, aucune donnée de carte stockée · écrans principaux &lt; 2 s · déployé en environnement de recette. <b>Sans elle</b> : la vélocité compte du « presque fini », les prévisions vers le salon sont fausses, et la Revue montre un produit qui n'est pas réellement utilisable.</p>
<div class="q">Q5. Sprint 1 (capacité 16)</div>
<p class="sm"><b>Objectif :</b> « <i>Un client peut choisir un restaurant et composer son panier.</i> » <b>Sélection</b> dans l'ordre : 1 (3) + 2 (5) = 8 ; + 3 (8) = <b>16</b> = capacité → possible, mais au 1er Sprint, prudence : les Developers peuvent prendre 1 + 2 + 4 (5) = 13 et garder le paiement entier pour le Sprint 2 <i>en accord avec le PO</i>. Sprint Backlog = objectif + éléments + plan (tâches), géré par les Developers.</p>
{H("Variante Partie III sur ce cas")}
<p class="sm">Après 4 Sprints (vélocités 14, 17, 12, 15), les rangs 1 à 8 sont Terminés ; le PO a ajouté en tête 2 défauts (3 et 5 points). Quand le tableau de bord (rang 12) sera-t-il livré ? <b>Moyenne</b> = 58 ÷ 4 = <b>14,5</b> ; <b>2 plus faibles</b> = (12 + 14) ÷ 2 = <b>13</b>. Restant = 3 + 5 + (5 + 3 + 3 + 8) = <b>27 points</b>. 27 ÷ 14,5 = 1,9 → <b>2 Sprints</b> ; 27 ÷ 13 = 2,1 → <b>3 Sprints</b> ; soit <b>4 à 6 semaines</b>. Or le salon est dans <b>1 seul Sprint</b> (10 − 8 semaines ≈ 13 à 15 points) → le PO <b>annonce dès maintenant</b> que le tableau de bord ne sera pas prêt (les 2 défauts + le menu passent avant) : transparence plutôt que promesse.</p>
{KEY("Même raisonnement à chaque fois : cumul des tailles jusqu'à l'élément → ÷ vélocité moyenne et ÷ vélocité basse → arrondi supérieur → × durée du Sprint → hypothèses.")}
""")

add("K4", "K · Études de cas — entraînement", "Prévision et suivi — méthode + exercices corrigés", f"""
{T(["Étape", "Ce qu'on écrit"], [
 ["1. Vélocités", "Moyenne = Σ ÷ n · moyenne basse (k plus faibles) · moyenne haute (k plus fortes). Ignorer un Sprint anormal seulement en le disant."],
 ["2. Travail restant", "Le backlog est <b>ordonné</b> : cumul des tailles de <b>tous</b> les éléments placés avant + l'élément demandé."],
 ["3. Fourchette", "Restant ÷ vélocité haute (optimiste) et ÷ vélocité basse (pessimiste) → <b>arrondi au Sprint supérieur</b> (un élément est Terminé en fin de Sprint au plus tard)."],
 ["4. Conversion", "Nb de Sprints × durée du Sprint = semaines ; « fin du Sprint n+a à n+b »."],
 ["5. Hypothèses", "Ordre et estimations inchangés, équipe stable, pas de nouveaux éléments devant ; mise à jour à chaque Revue."]], [20, 80])}
{H("Exercice A — capacité réduite")}
<p class="sm">Vélocité moyenne 30 avec 6 Developers sur 10 jours. Au prochain Sprint : 1 Developer en congé 5 jours, jour férié pour tous. Capacité = 6 × 10 = 60 jours-personne ; disponible = 60 − 5 − 6 = 49 → 30 × 49 ÷ 60 ≈ <b>24 points</b>. Les Developers sélectionnent ≈ 24 points ; on ne « force » pas 30.</p>
{H("Exercice B — burn-up et périmètre qui grossit")}
<p class="sm">Backlog de 200 points, vélocité 25. Après 4 Sprints : 100 points Terminés, mais le backlog est passé à 240. Restant = 140 → 140 ÷ 25 = 5,6 → <b>6 Sprints</b> (et non 4 comme prévu au départ). Le <b>burn-up</b> (2 courbes : Terminé + périmètre total) montre que le retard vient de l'<b>ajout de périmètre</b>, pas d'une baisse de productivité → décision du PO : réordonner ou repousser (MoSCoW : Won't have this time).</p>
{H("Exercice C — lire un burndown de Sprint")}
<p class="sm">Plat 6 jours puis chute le dernier jour → stories trop grosses, testées à la fin : découper, tester en continu. Remonte au jour 4 → travail découvert : en parler au PO (périmètre), l'Objectif reste. Parfaitement droit plusieurs Sprints → <b>suspect</b> (voir X5 Q8).</p>
{KEY("Phrase du Guide à citer : les pratiques de prévision (burndown, burn-up, flux cumulés) ne remplacent pas l'empirisme ; seul ce qui s'est déjà passé peut servir à décider.")}
""")

SM_SIT = [
 ("Le PO est absent depuis deux Sprints ; les Developers devinent les priorités.", "Rendre l'obstacle visible ; rencontrer le PO et sa hiérarchie : il doit être disponible ; ne pas devenir PO à sa place.", "Le PO maximise la valeur et ordonne le PB ; le SM sert le PO et retire les obstacles."),
 ("Un manager veut assister au Daily pour noter l'avancement de chacun.", "Expliquer que le Daily est pour les Developers ; l'inviter à la Revue ; lui proposer le PB et le burn-up.", "Daily = événement des Developers ; Revue = parties prenantes ; transparence."),
 ("La direction veut comparer la vélocité de deux équipes et récompenser la meilleure.", "Expliquer que les points sont relatifs à chaque équipe ; proposer de mesurer la valeur livrée.", "La vélocité est un outil de prévision de l'équipe ; comparer pousse à gonfler les estimations."),
 ("Pour livrer à temps, l'équipe propose de supprimer la revue de code de la DoD pour ce Sprint.", "Refuser ; renégocier le périmètre avec le PO ; analyser la cause en Rétro.", "La qualité ne baisse jamais ; DoD renforcée, jamais affaiblie en cours de Sprint."),
 ("Le directeur ajoute directement une tâche urgente au Sprint Backlog.", "Orienter la demande vers le PO, qui l'ordonne dans le PB pour un prochain Sprint ; si l'Objectif devient obsolète, seul le PO peut annuler.", "Sprint Backlog = Developers ; rien ne met en danger l'Objectif de Sprint."),
 ("L'Objectif de Sprint est atteint au 7e jour sur 10.", "Les Developers, avec le PO, prennent des éléments prêts, réduisent la dette ou affinent le PB ; le Sprint n'est pas raccourci.", "Durée fixe ; un Increment peut être livré avant la fin du Sprint."),
 ("Deux Developers se disputent sur l'architecture et bloquent l'équipe.", "Faciliter la discussion (options, critères, essai court) ; l'équipe décide ; ne pas trancher à leur place.", "Autogestion ; valeurs respect et ouverture ; le SM coache."),
 ("Les tests sont faits par une équipe qualité séparée, un Sprint plus tard.", "Intégrer les compétences de test dans l'équipe ; tester dans le Sprint ; travailler la DoD.", "Équipe pluridisciplinaire, Increment Terminé à chaque Sprint."),
 ("Le PO demande au SM d'estimer les stories pour gagner du temps.", "Refuser ; faciliter un Planning Poker avec les Developers.", "Les Developers qui feront le travail dimensionnent."),
 ("Un nouveau Developer arrive en milieu de Sprint.", "L'équipe l'intègre (binôme) ; on ne change pas l'Objectif ; capacité revue au prochain Sprint.", "Autogestion ; l'Objectif de Sprint est protégé."),
 ("Les Developers demandent au SM de leur répartir les tâches chaque matin.", "Les coacher pour qu'ils s'organisent eux-mêmes au Daily (tableau To Do / Doing / Done).", "Autogestion : l'équipe décide qui fait quoi ; le SM n'est pas un chef."),
 ("Le client veut signer un cahier des charges complet avant le Sprint 1.", "Proposer une vision produit et un Product Goal, un PB émergent, et l'inviter à chaque Revue.", "Valeur 3 du Manifeste (collaboration > contrat) ; PB émergent."),
 ("Les Daily à distance durent 40 min avec écrans partagés de code.", "Rappeler la timebox de 15 min et le but ; discussions techniques après, entre les personnes concernées ; essayer 1-2-4-All.", "Daily 15 min ; focus sur l'Objectif de Sprint."),
 ("Après une Revue, des parties prenantes exigent que leurs demandes passent en premier.", "Les orienter vers le PO, qui ordonne selon la valeur et explique ses choix.", "Le PO décide de l'ordre ; ses décisions sont respectées par l'organisation."),
]

add("K5", "K · Études de cas — entraînement", "14 mises en situation SM supplémentaires", f"""
{T(["Situation", "Ce que fait le SM", "Règle / valeur"], [[f"<b>{i + 1}.</b> {s}", a, r] for i, (s, a, r) in enumerate(SM_SIT)], [33, 38, 29])}
<p class="xs"><b>Réflexe en 4 temps :</b> (1) <b>qui</b> est responsable (PO : quoi / ordre · Developers : comment / qualité · SM : efficacité, obstacles · organisation) → (2) <b>quelle règle</b> est menacée (timebox, Objectif de Sprint, DoD, autogestion, transparence) → (3) <b>action du SM</b> : coacher, faciliter, rendre visible, orienter, retirer l'obstacle — jamais ordonner ni faire à la place → (4) <b>suite</b> en Rétro / dans le Product Backlog.</p>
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

# =================================================================== T QCM des TD du prof (corrigés Evalbox)
# Données : docs/data/scrum_qcm_td.json, extraites par tools/evalbox_qcm.py depuis MéthodesAgilesCRUM/QCM-TD-corriges/
QTD = json.loads((Path(__file__).parent / "data" / "scrum_qcm_td.json").read_text(encoding="utf-8"))
QTD_SRC = {"TD2_CorrigQCM1": "TD2", "TD3_CorrigQCM2": "TD3", "TD4_CorrigQCM3": "TD4", "TD5_CorrigQCM4": "TD5", "Pratiques_CorrigQCM5": "PR"}
QTD_PART = {"Classique vs agile": "Classique vs agile", "Methodes classiques": "Méthodes classiques", "Manifeste et definition": "Manifeste et définition",
            "4 valeurs": "4 valeurs", "12 principes": "12 principes", "Generalites agiles": "Généralités agiles",
            "Definition et Scrum Team": "Définition et Scrum Team", "Complexite et empirisme": "Complexité et empirisme",
            "3 piliers": "3 piliers", "5 valeurs": "5 valeurs", "Scrum Team et Developers": "Scrum Team et Developers",
            "Product Owner": "Product Owner", "Vision produit": "Vision produit", "Scrum Master": "Scrum Master",
            "Le Sprint": "Le Sprint", "Planning et Daily": "Planning et Daily", "Review et Retrospective": "Review et Retrospective",
            "Artefacts": "Artefacts", "User stories et suivi": "User stories et suivi"}
QTD_PR = [(8, "User story · critères"), (21, "INVEST"), (28, "Estimation · Planning Poker"), (37, "MoSCoW"), (42, "Buy a Feature"),
          (48, "Starfish"), (53, "Sprint Review"), (57, "Suivi · 1-2-4-All"), (60, "Definition of Done")]
QTD_PAGE_LINES = 51   # budget de lignes estimées par page A5 (ajusté avec le contrôle de débordement)


def _qtd_part(q):
    src = QTD_SRC[q["src"]]
    if src == "PR":
        return "Pratiques (QCM 5) · " + next(name for last, name in QTD_PR if q["n"] <= last)
    part = q["part"] or "TD3,Partie C,5 valeurs"          # 1 question non étiquetée dans le PDF
    _, p, name = part.split(",")
    return f"{src} · {p} — {QTD_PART[name]}"


def _qtd_lines(q):
    """Hauteur estimée d'une ligne du tableau (en lignes de texte)."""
    ql = -(-len(q["q"]) // 70)
    al = sum(-(-len(a) // 52) for a in q["ok"])
    return max(ql, al) + 0.3


def _qtd_pages():
    pages, cur, used, last = [], [], 0, None
    for q in QTD:
        part = _qtd_part(q)
        cost = _qtd_lines(q) + (1.2 if part != last else 0)
        if cur and used + cost > QTD_PAGE_LINES:
            pages.append(cur)
            cur, used, last = [], 0, None
            cost = _qtd_lines(q) + 1.2
        cur.append((part, q))
        used += cost
        last = part
    return pages + [cur]


def QTD_TABLE(items):
    rows, last = [], None
    for part, q in items:
        if part != last:
            rows.append(f'<tr><td colspan="3" class="pt">{part}</td></tr>')
            last = part
        ok = "<br>".join(f"✔ {a}" for a in q["ok"])
        rows.append(f'<tr><td class="n">{QTD_SRC[q["src"]]}·{q["n"]}</td><td>{q["q"]}</td><td><b>{ok}</b></td></tr>')
    return ('<table class="t tq"><colgroup><col style="width:8%"><col style="width:52%"><col style="width:40%"></colgroup>'
            '<tr><th>N°</th><th>Question du TD</th><th>Bonne(s) réponse(s) — corrigé du prof</th></tr>' + "".join(rows) + "</table>")


QTD_PAGES = _qtd_pages()


def _qtd_range(src):
    idx = [i for i, page in enumerate(QTD_PAGES, 1) if any(QTD_SRC[q["src"]] == src for _, q in page)]
    return f"T{idx[0]}" if idx[0] == idx[-1] else f"T{idx[0]}-T{idx[-1]}"


add("T0", "T · QCM des TD — corrigés du prof", "Ce que ses 198 QCM révèlent (TD2 → TD5 + pratiques)", f"""
<p class="sm">Corrigés officiels Evalbox (réponses soulignées par le prof). N° = <b>TD·question</b> (PR = QCM 5 « pratiques »). Consigne de tous ses QCM : « cochez la ou les bonne(s) réponse(s) ; <b>ne vous fiez pas aux pluriels</b> dans l'énoncé ».</p>
{T(["TD", "Thème", "Pages"], [
 ["TD2 (40)", "Classique vs agile · cascade, V, incrémental, itératif · Manifeste, 4 valeurs, 12 principes", _qtd_range("TD2")],
 ["TD3 (40)", "Généralités agiles · définition de Scrum, Scrum Team · complexité, empirisme, Lean · 3 piliers · 5 valeurs", _qtd_range("TD3")],
 ["TD4 (28)", "Scrum Team, Developers · Product Owner, vision produit (Vision Board, Elevator Pitch) · Scrum Master", _qtd_range("TD4")],
 ["TD5 (30)", "Sprint, Planning, Daily, Review, Rétro · artefacts et engagements · user stories, INVEST, burndown", _qtd_range("TD5")],
 ["PR (60)", "User story, critères, INVEST, Planning Poker, MoSCoW, Buy a Feature, Starfish, Review, 1-2-4-All, DoD", _qtd_range("PR")]], [12, 74, 14])}
{H("Ses réponses « surprenantes » (à connaître par cœur)")}
{UL(["<b>Plusieurs réponses justes</b> sont fréquentes (jusqu'à 3 sur 4) : vérifier chaque option séparément.",
 "Équipe auto-organisée : « <b>chacun a un rôle précis</b> » est coché juste (TD2·39) — mais « sous-rôles fixes » est faux (examen I.6).",
 "Le <b>PO</b> décide <b>quand livrer</b> un Increment (TD4·14) ; un Increment peut être livré <b>à tout moment</b>, même plusieurs fois par Sprint (TD5·22).",
 "Revue : le <b>SM accueille</b>, présente l'ordre du jour et <b>clôture</b> ; le <b>PO présente l'état</b> (avancement, budget, prochaines étapes) ; les Developers font la <b>démo du produit réel</b> (PR·50-53).",
 "Starfish : on vote pour <b>un Start et un Stop</b> (PR·48) · Planning Poker : consensus, <b>jamais la moyenne</b> (PR·24) · Buy a Feature : budget <b>inférieur</b> au coût total pour forcer les choix (PR·40).",
 "DoD : <b>Now</b> = ce qu'on fait (ou devrait faire) dans un Sprint · <b>Next</b> = faisable avec peu d'effort / d'autorisation (PR·59-60).",
 "Plusieurs équipes, même produit : <b>même PO, même Product Backlog, même Product Goal, même DoD</b> (TD4·4, TD5·23).",
 "« Sprint 0 » : pratique courante, <b>absente du Guide</b>, doit rester court (TD5·5). Planification agile : détaillée 1 semaine, rigoureuse 3 mois, vague au-delà (TD2·34).",
 "Complexe = « on ignore <b>plus</b> qu'on ne connaît » ; chaotique = « on ne sait presque rien » (TD3·25)."])}
""")

for _i, _items in enumerate(QTD_PAGES, 1):
    _a, _b = _items[0][1], _items[-1][1]
    add(f"T{_i}", "T · QCM des TD — corrigés du prof",
        f"QCM {QTD_SRC[_a['src']]}·{_a['n']} → {QTD_SRC[_b['src']]}·{_b['n']}", QTD_TABLE(_items))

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
 ("Définitions / lexique", "L1 L2"), ("Glossaire", "L1 L2"),
 ("1-2-4-All", "N7 D2"), ("Adaptation", "B3"), ("Agile vs classique", "B1"), ("Annulation du Sprint", "D1 C2"), ("Artefacts", "E1"),
 ("Buy a Feature", "F3"), ("Burndown", "F2"), ("Cascade", "B1"), ("Complexité (Stacey)", "B3"), ("Critères d'acceptation", "F1 E2"),
 ("CFD (flux cumulés)", "F2"), ("Daily Scrum", "D2"), ("Definition of Done", "N8 E2"), ("Developers", "C1"), ("Elevator Pitch", "N11 C2"),
 ("Empirisme", "N9 B3"), ("Estimation", "F2"), ("Événements", "N1 D1"), ("Fibonacci", "F2"), ("Guide vs cours", "A2"),
 ("Increment", "E2"), ("INVEST", "N3 F1"), ("Itératif / incrémental", "B1"), ("Kanban", "F3"), ("Lean", "N9 B3"),
 ("Manifeste agile", "B2"), ("Matrice qui fait quoi", "C3"), ("Modèle en V", "B1"), ("MoSCoW", "N4 F3"), ("Objectif de Produit", "E1"),
 ("Objectif de Sprint", "E1 D2"), ("Planning Poker", "N5 F2"), ("Product Backlog", "E1"), ("Product Manager", "C2"), ("Product Owner", "C2"),
 ("QCM banque", "H1-H7"), ("Refinement", "E1"), ("Release", "F3 A2"), ("Rétrospective", "D3"), ("Scénarios", "G1-G3"),
 ("Scrum Master", "C3"), ("Scrum Team", "C1"), ("Sprint", "D1"), ("Sprint 0", "F3 A2"), ("Sprint Backlog", "E1"),
 ("Sprint Planning", "D2"), ("Sprint Review", "D3"), ("Starfish", "N7 D3"), ("Stratégie", "A1"), ("Taille de l'équipe", "C1"),
 ("Thermostat (exercice)", "B3"), ("Timeboxes", "D1"), ("Transparence", "N9 B3"), ("User Story", "N2 F1"), ("Valeurs (5)", "N9 B3"),
 ("Vélocité", "N6 F2"), ("Vision produit", "N11 C2"), ("Vrai / faux", "I1"), ("DS1 2025-26 corrigé", "S1-S5"), ("DS2 probable", "P1-P5"), ("4 valeurs expliquées", "S2"), ("12 principes expliqués", "S3"), ("11 éléments Scrum", "S4 S5"), ("Anticiper le changement", "S1"), ("Elevator Pitch rédigé", "P4"),
 ("Examen S1 2026-27", "X1-X7"), ("Vrai / faux justifié (examen)", "X1"), ("Product Goal (rédiger)", "X2 K1"), ("Product Backlog (tableau)", "X3 K2"),
 ("Non fonctionnel (story)", "X3 K1"), ("Ordonnancement (justifier)", "X4 K3"), ("DoD (rédiger)", "X4 K1"), ("Objectif de Sprint (rédiger)", "X4 K1"),
 ("Capacité", "X4 K4"), ("Fourchette de livraison", "X5 K4"), ("Prévision (calcul)", "X5 K4"), ("Burn-up", "K4"),
 ("Dette technique", "X1 X7"), ("Undone work", "X1"), ("Sprint de stabilisation", "X1"), ("Experts externes", "X1 X7"),
 ("Suppression de la Rétro", "X6"), ("Prolonger le Sprint", "X6"), ("Héros / refactoring", "X7"), ("Compétence rare / goulot", "X7"),
 ("Plusieurs équipes", "X7 T0"), ("Mises en situation SM", "X6 X7 K5"), ("Méthode étude de cas", "K1"), ("FoodExpress", "K2 K3"),
 ("Rendez-vous médicaux", "X2-X4 N4"), ("Schéma des événements", "N1"), ("User Story (schéma)", "N2"), ("Carte user story", "N2"),
 ("Gherkin", "N2 F1"), ("Epic", "N2 N3"), ("Must / Should / Could / Won't", "N4"), ("Vélocité (calcul)", "N6 X5 K4"),
 ("Capacité (calcul)", "N6"), ("DoD Now / Next / Future", "N8"), ("Benchmark DoD", "N8"), ("Flux de Sprint Planning", "N1"),
 ("Piliers (3)", "N9 B3"), ("Équipe Lean", "N9"), ("XP", "N10"), ("Crystal", "N10"), ("FDD", "N10"), ("Effet tunnel", "N10"),
 ("Growth / Fixed mindset", "N10"), ("Mindset agile", "N10"), ("Product Vision Board", "N11 C2"), ("Elevator Pitch (6 éléments)", "N11"), ("OmniDrive", "N11"), ("Consignes du prof", "A3"), ("QCM des TD", f"T0-T{len(QTD_PAGES)}"), ("Vision Board", "N11 C2 T0"),
]

DOC.extra_css = EXTRA + NOTES_CSS
DOC.index = INDEX
