# -*- coding: utf-8 -*-
"""Aide-mémoire de révision — Audit des SI / ITIL (examen sans documents). Build: py make_pdf.py itil"""
from pdfgen import BOX, CALC, CHAIN, COVER, Doc, GLOSS, H, KEY, METHODE, OL, PIEGES, PR, REF, RESUME, T, UL
from pdfgen import SUJET as _SUJET
from pdfgen import FLOW as FL  # « FLOW » est déjà utilisé plus bas (schéma B1)

DOC = Doc(
    title="Audit des SI — ITIL · aide-mémoire",
    footer="Audit des SI — ITIL · aide-mémoire examen",
    notes_footer="Audit des SI — ITIL · aide-mémoire",
    pdf="ITIL_Audit_SI_Aide_Examen.pdf",
    toc_panels=3,
    flow=True,
    extra_css=".idx{column-count:3;column-gap:3mm;font-size:7.1pt;line-height:1.2}.idx .L{font-size:7.4pt;margin-top:.5mm}"
              "svg.dg{display:block;width:100%;height:auto;margin:.4mm 0 1.6mm}svg.dg text{font-family:'Segoe UI',Tahoma,Arial,sans-serif}"
              ".c2{column-count:2;column-gap:4mm}.c2 li{break-inside:avoid}.blank{color:#888}"
              # lisibilité : aucun texte courant sous 7 pt
              ".xs{font-size:7.1pt}table.gl td{font-size:7.7pt;line-height:1.28;padding:.7mm 1.3mm}"
              ".flow .st{font-size:7.1pt}.chain div{font-size:7pt}.prac th{font-size:7pt}.clc th,.clc td{font-size:7.2pt}"
              ".ans .ra{margin:0 0 .5mm;font-size:8pt}.ans ul{margin-bottom:.4mm}",
    cover=COVER(
        kicker="Révision · examen final sans documents", year="2026 – 2027",
        title="AUDIT<br>DES SI", badge="ITIL",
        subtitle="Résumés par partie · sujets sans réponse · examen final 2026-27 corrigé · moule de la prof · sujet probable v2 · calculs pas à pas · mémo",
        boxes=("<b>5e année SDDI</b><br>Pr. Soukaïna MERZOUK", "<b>2 h · documents NON autorisés</b><br>Ex.1 : 4 · Ex.2 : 6 · Ex.3 : 10"),
        howto_title="MODE D'EMPLOI (RÉVISION)",
        howto="Chaque partie commence par une page <b>x0</b> = <b>résumé</b> (schéma + points essentiels + pièges). Les pages <b>xS</b> = <b>sujet sans réponse</b>, comme la vraie copie, + méthode : <b>fais-le seul avant le corrigé</b>. (1) Lis <b>A0</b> et le moule <b>A2-A3</b> → (2) fais chaque sujet <b>XS</b>, puis lis le corrigé <b>X</b> qui le suit → (3) apprends <b>M1-M2</b> et les fiches <b>C</b> → (4) fais <b>V1-V2</b> en 2 h avec <b>VS1</b>, puis corrige-toi avec <b>V3-V5</b>. Calculs pas à pas : <b>D0, M0, C0</b>. Index : page 5.",
        legend="<b>x0</b> résumé de la partie · <b>xS</b> sujet sans réponse (à faire avant le corrigé) · <b>A</b> Stratégie · <b>X</b> Examen final 2026-27 corrigé · <b>M</b> Mémo par cœur · <b>L</b> Lexique (définitions) · <b>B</b> Examen TravelNow corrigé · <b>C</b> Méthode & fiches pratiques · <b>D</b> Cours condensé · <b>E</b> Corrigés des TD · <b>F</b> Études de cas probables · <b>G</b> Questions probables · <b>V</b> Sujet probable v2",
    ),
)
add = DOC.add

# ------------------------------------------------------------------ schémas SVG (repris de itil_facile.py)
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


def _row(steps, y=30, h=46, dark=(), fs=8, w=94, gap=104, x0=52):
    b = ""
    for i, s in enumerate(steps):
        cx = x0 + i * gap
        dk = i in dark
        b += _rect(cx, y, w, h, s, "#000" if dk else "#fff", "#fff" if dk else "#000", fs=fs, rx=4)
        if i < len(steps) - 1:
            b += _ar(f"M{cx + w / 2},{y} L{cx + gap - w / 2},{y}")
    return b


def _obs_constat():
    b = _rect(70, 30, 120, 40, ["OBSERVATION", "un fait dans", "les données"], fs=8, rx=4)
    b += _t(140, 34, "+", 16, "800", "middle")
    b += _rect(205, 30, 110, 40, ["CRITÈRE", "la règle", "(SLA, procédure)"], fs=8, rx=4)
    b += _t(270, 34, "+", 16, "800", "middle")
    b += _rect(335, 30, 110, 40, ["PREUVE", "suffisante", "et fiable"], fs=8, rx=4)
    b += _ar("M392,30 L416,30")
    b += _rect(466, 30, 96, 40, ["= CONSTAT", "écart prouvé"], "#000", "#fff", fs=8.4, rx=4)
    b += _rect(260, 82, 470, 28, ["Il manque le critère ou la preuve ? → ce n'est PAS un constat : « point à vérifier / à investiguer »"], "#e6e6e6", fs=8, rx=4)
    return _svg(520, 100, b)


def _uw():
    b = _rect(100, 34, 170, 52, ["UTILITY", "« fit for purpose »", "CE QUE le service fait", "(les fonctions)"], fs=8.2, rx=4)
    b += _t(200, 40, "+", 18, "800", "middle")
    b += _rect(300, 34, 170, 52, ["WARRANTY", "« fit for use »", "COMMENT il fonctionne", "dispo · capacité · continuité · sécurité"], fs=7.8, rx=4)
    b += _ar("M386,34 L414,34")
    b += _rect(468, 34, 96, 52, ["= VALEUR", "il faut", "LES DEUX"], "#000", "#fff", fs=8.4, rx=4)
    return _svg(520, 70, b)


def _ipc():
    b = _row([["INCIDENT", "ça ne marche plus :", "RÉTABLIR vite"], ["PROBLEM", "ça revient souvent :", "trouver la CAUSE"], ["CHANGE", "il faut modifier :", "autoriser, TESTER"], ["CMDB", "mettre à jour", "les CI"]],
             dark=(0,), w=112, gap=128, x0=66)
    b += _t(66, 70, "workaround = redémarrer", 8.4, "400", "middle") + _t(194, 70, "known error = cause connue", 8.4, "400", "middle")
    b += _t(322, 70, "+ rollback + PIR", 8.4, "400", "middle") + _t(450, 70, "trace à jour", 8.4, "400", "middle")
    return _svg(520, 78, b)


def _rto():
    b = '<line x1="20" y1="54" x2="500" y2="54" stroke="#000" stroke-width="1.6" marker-end="url(#ah)"/>'
    b += _t(500, 72, "temps", 8.4, "700", "end")
    for x, t1, t2 in [(90, "dernière", "sauvegarde"), (250, "PANNE", ""), (430, "service", "repris")]:
        b += f'<line x1="{x}" y1="44" x2="{x}" y2="64" stroke="#000" stroke-width="2"/>' + _t(x, 80, t1, 8, "700", "middle") + _t(x, 91, t2, 8, "400", "middle")
    b += '<path d="M90,30 L250,30" stroke="#000" stroke-width="1.4" marker-start="url(#ah)" marker-end="url(#ah)"/>'
    b += _t(170, 24, "RPO = données perdues (max)", 8.2, "800", "middle")
    b += '<path d="M250,30 L430,30" stroke="#000" stroke-width="1.4" marker-start="url(#ah)" marker-end="url(#ah)" stroke-dasharray="4 3"/>'
    b += _t(340, 24, "RTO = durée de la coupure (max)", 8.2, "800", "middle")
    b += _t(260, 108, "Règle : écart réel ≤ objectif → OK ; écart réel > objectif → constat confirmé", 8, "700", "middle")
    return _svg(520, 114, b)


def _dispo_bar():
    b = '<rect x="20" y="14" width="480" height="22" fill="#000"/><rect x="470" y="14" width="30" height="22" fill="#fff" stroke="#000"/>'
    b += '<text x="245" y="29" font-size="8.4" font-weight="700" text-anchor="middle" fill="#fff">le service marche : 43 200 − arrêt</text>'
    b += _t(485, 50, "arrêt", 8, "700", "middle")
    b += _t(20, 52, "1 mois de 30 jours = 30 × 24 × 60 = 43 200 minutes", 8, "700")
    return _svg(520, 58, b)


def _pdc():
    b = '<line x1="20" y1="60" x2="500" y2="60" stroke="#000" stroke-width="1.6"/>'
    b += _rect(260, 60, 110, 30, ["LE PROBLÈME", "arrive"], "#000", "#fff", fs=8.4, rx=4)
    b += _rect(90, 22, 150, 36, ["PRÉVENTIF", "AVANT : empêcher"], fs=8.4, rx=4) + _t(90, 52, "ex. MFA, validation", 8.4, "400", "middle")
    b += _rect(260, 112, 150, 36, ["DÉTECTIF", "PENDANT : voir vite"], fs=8.4, rx=4) + _t(260, 140, "ex. supervision, alerte, logs", 8.4, "400", "middle")
    b += _rect(430, 22, 150, 36, ["CORRECTIF", "APRÈS : réparer"], fs=8.4, rx=4) + _t(430, 52, "ex. rollback, restauration", 8.4, "400", "middle")
    b += _ar("M150,40 L200,56") + _ar("M260,96 L260,78") + _ar("M318,56 L370,40")
    return _svg(520, 148, b)


def SUJET(head, body):
    """En-tête de copie dans un <div> : sinon chaque <b> devient une colonne du bandeau flex."""
    return _SUJET(f"<div>{head}</div>", body)


B_ = "<span class='blank'>……</span>"  # case vide à remplir au brouillon


def ANS(answer, why):
    """Corrigé, même gabarit partout : la réponse d'abord (1 ligne en gras), puis la justification courte."""
    body = UL(why) if isinstance(why, list) else f"<p>{why}</p>"
    return f'<div class="ans"><p class="ra">▶ {answer}</p>{body}</div>'

# ------------------------------------------------------------------ A0 résumé
add("A0", "A · Stratégie", "Résumé A — la stratégie de l'examen", f"""
{FL([("1 Lire", "consigne + points de chaque question"), ("2 Repérer", "les objectifs chiffrés = critères"), ("3 Comparer", "chaque chiffre à son objectif"), ("4 Classer", "confirmé ou à vérifier ?"), ("5 Rédiger", "critère → preuve → constat → risque → reco")], dark=(2,))}
{RESUME([
 "L'examen a <b>3 exercices</b> : Ex.1 concepts ITIL (4 pts) · Ex.2 données + CMDB (6 pts) · Ex.3 étude de cas + rapport (10 pts).",
 "La prof garde <b>toujours le même moule</b>. Elle change le décor et les chiffres, pas la structure (A2-A3).",
 "Ton travail : <b>comparer chaque chiffre à son objectif</b> et écrire l'écart (ex. « +14 min », « +1 h 15 »).",
 "<b>Une observation n'est pas un constat.</b> Un constat a besoin d'un critère + d'une preuve suffisante.",
 "Il y a toujours un <b>élément conforme</b> : cite-le comme point fort (objectivité = points).",
 "Le <b>rapport</b> (Ex.3) vaut le plus : mission · périmètre · 2 constats complets · actions · conclusion.",
 "Réutilise ses <b>phrases-clés</b> (A1 §3) : « une anomalie apparente n'est pas encore un constat »."])}
{H("Temps conseillé (2 h)")}
{FL([("Ex.1 · 4 pts", "20 min · concepts"), ("Ex.2 · 6 pts", "35 min · données"), ("Ex.3 · 10 pts", "55 min · cas + rapport"), ("Relire", "10 min · checklist G3")], dark=(2,), per_row=4)}
{PIEGES([
 "Priorité « Haute » sans objectif écrit → « point à vérifier », jamais « non conforme ».",
 "Autorisation présente → ne pas écrire « non autorisé ».",
 "Un événement « la veille » ou « ensuite » → lien de cause <b>non prouvé</b> : « à investiguer ».",
 "Disponibilité annoncée ≥ objectif → refais le calcul avec 43 200 min (D0).",
 "Ne juge pas les personnes ; n'invente pas une preuve absente de l'énoncé."])}
<p>{REF("A2", "voir")} {REF("A3", "moule")} {REF("M1", "décodeur")} {REF("G3", "checklist")}</p>
{KEY("Pour chaque donnée, écris dans la marge : « critère ? preuve ? confirmé ou à vérifier ? »")}
""")

# ------------------------------------------------------------------ A1 stratégie
add("A1", "A · Stratégie", "Comment la prof pense — et comment répondre", f"""
{H("1. Ce que l'examen recycle (vu dans les documents)")}
{T(["Examen", "Source quasi identique", "Aller à"], [
 ["Ex.2 Incident → Problem → Change (paiement / commandes, 4 pannes, redémarrage, admin modifie la config)", "Cours slide 149-152 (ERP) + Série 2 Ex.3B", "<b>B1-B2</b>"],
 ["Ex.3 TravelNow : objectifs 99,9 % / 15 min / 2 h / RTO 2 h / RPO 30 min + 4 blocs", "AssurPlus (énoncé+corrigé) + Série 2 Ex.4 + Ex.5", "<b>B3-B7</b>"],
 ["Ex.1 (probable) : questions de cours, classification, ticket, CMDB, type de change", "TD1, Série 2 Ex.1-2, slides", "<b>G1-G3, E1-E2</b>"],
 ["<b>Examen final 2026-27</b> : Ex.1 situations → concept · Ex.2 tickets + CMDB · Ex.3 NeoMarket (même moule que TravelNow)", "Annoncé par F1-F3 (MediRDV, PayFast, CampusLearn)", "<b>A2-A3, X1-X7</b>"]], [44, 38, 18])}
{H("2. Sa structure fixe d'étude de cas")}
<p><b>Objectifs chiffrés</b> (dispo, prise en charge, résolution, RTO, RPO) → <b>4 blocs de preuves</b> :</p>
{OL(["<b>Incidents</b> : tableau de tickets (+ escalade absente).",
 "<b>Monitoring / capacité</b> : alertes acquittées, pas de Problem, interruption.",
 "<b>Changement</b> : test / rollback (retour arrière) / autorisation.",
 "<b>Continuité</b> : test de reprise vs RTO / RPO (durée / perte de données max)."])}
<p><b>Ton travail = comparer chaque chiffre à son objectif.</b></p>
{H("3. Ses phrases-clés (à réutiliser telles quelles)")}
{UL(["« Une anomalie apparente n'est pas encore un constat d'audit » → confirmer par des preuves.",
 "« Un constat ne doit être formulé que lorsque les éléments disponibles permettent de confirmer un écart. »",
 "« SLA non respecté ≠ automatiquement non-conformité » (vérifier SLA applicable, exclusions, horodatages).",
 "« SLA respecté ≠ service maîtrisé » (moment de la panne, impact métier).",
 "« CMDB déclarée ≠ CMDB fiable » · « Ne pas automatiser un mauvais processus ».",
 "Constat factuel et chiffré : <i>« Sur l'échantillon examiné, 2 incidents critiques sur 3… »</i> — jamais « le service travaille mal »."])}
{H("4. Pièges qu'elle pose")}
{UL(["<b>Incident « Haute »</b> sans objectif défini → pas d'écart démontrable : « point à vérifier ».",
 "<b>Autorisation présente</b> dans TravelNow (≠ AssurPlus) → ne pas écrire « non autorisé ».",
 "<b>Change la veille d'un incident</b> → lien de cause <u>non prouvé</u> : « à investiguer ».",
 "<b>Disponibilité 99,91 % ≥ 99,9 %</b> → objectif respecté, mais impact métier + calcul à vérifier (D6).",
 "Ne pas juger les personnes ; ne pas inventer de preuve absente de l'énoncé."])}
{H("5. Gestion du temps (2 h, barème 2026-27)")}
<p>Ex.1 (4 pts) : <b>20 min</b> · Ex.2 (6 pts) : <b>35 min</b> · Ex.3 (10 pts) : <b>55 min</b> (dont 35 min pour le rapport) · relecture : <b>10 min</b>.</p>
""")

add("A2", "A · Stratégie", "Examen final 2026-27 — comment la prof construit son sujet", f"""
<p class="xs muted">Examen final « Audit des SI – ITIL » · 5e année SDDI · Pr. Soukaïna MERZOUK · 2 h · <b>documents NON autorisés</b> → ce document sert à <b>réviser et mémoriser</b> (M1-M2).</p>
{PR("EX.1 · 4 pts · 20 min", [
 ("Format", "4 mini-situations × 1 pt : « identifier [Utility/Warranty · principe directeur · dimension · activité SVC] et justifier / citer une preuve »"),
 ("Évalue", "Reconnaître le <b>concept ITIL</b> derrière un symptôme + 1 phrase de justification")])}
{PR("EX.2 · 6 pts · 35 min", [
 ("Format", "Extrait de données (5 tickets + CMDB = base des composants) + information d'entretien → 4 observations · 2 × (risque, contrôle, preuve) · 1 constat <b>seulement si confirmé</b> · 1 test d'audit"),
 ("Évalue", "Lire des données comme un auditeur ; séparer <b>observation / constat</b> ; concevoir un <b>test</b>")])}
{PR("EX.3 · 10 pts · 55 min", [
 ("Format", "Étude de cas : objectifs chiffrés + incidents + 1 bloc de contrôle + monitoring/dispo → ≥ 6 pratiques · 5 observations · <b>rapport structuré (6 pts)</b>"),
 ("Évalue", "Raisonnement complet critère → preuve → constat → risque → recommandation")])}
{H("Comparaison des deux sujets connus (même moule)")}
{T(["Élément du moule", "TravelNow (B3-B7)", "NeoMarket (X4-X7)"], [
 ["Service critique", "Réservation + paiement de billets", "E-commerce (consulter, commander, payer)"],
 ["Exigences", "Dispo 99,9 % · PEC 15 min · résol. 2 h · RTO 2 h / RPO 30 min", "Dispo 99,95 % · PEC 10 min · résol. 1 h 30 · <b>accès privilégié = 2 validations</b>"],
 ["Incidents (5)", "3 critiques dont <b>2 hors délais</b> · 2 « Haute » sans objectif", "<b>Identique</b> : 3 critiques dont 2 hors délais · 2 « Haute »"],
 ["Bloc de contrôle", "Change (autorisé, sans test ni rollback) + continuité (RTO/RPO KO)", "Accès : REQ051 accordé sans validation du propriétaire ; REQ052 conforme"],
 ["Monitoring", "CPU > 90 % acquittées sans action", "Connexions BDD > 95 %, 2 alertes clôturées sans action"],
 ["Dispo « piège »", "65 min · annoncé 99,91 % ≥ 99,9 % (calcul ≈ 99,85 %)", "40 min · annoncé 99,96 % ≥ 99,95 % (calcul ≈ 99,91 %)"],
 ["Questions", "≥ 5 pratiques · 4 observations · rapport", "≥ 6 pratiques · 5 observations (« une observation ≠ un constat ») · rapport 6 pts"]], [20, 40, 40])}
{KEY("Elle change les décors et les chiffres, pas la structure ni les pièges. Apprends le MOULE (A3), pas le cas.")}
""")

add("A3", "A · Stratégie", "Le moule de la prof — lire dans sa tête pour la version suivante", f"""
{H("Ses 7 règles de fabrication (constantes)")}
{OL(["<b>Toujours un élément conforme</b> à côté des écarts (INC701, REQ052, CHG087 autorisé) → tester ton <b>objectivité</b> : le citer comme point fort.",
 "<b>Toujours une ligne sans objectif</b> (priorité « Haute ») → piège : « pas d'objectif défini → point à vérifier », jamais « non conforme ».",
 "<b>Toujours un chiffre qui semble conforme</b> mais incohérent (dispo annoncée ≥ objectif alors que la durée d'arrêt dépasse le maximum) → « mode de calcul à vérifier ».",
 "<b>Toujours un « ensuite »</b> (alertes → panne ; change la veille → incident) → lien causal <b>plausible mais non prouvé</b> : « à investiguer ».",
 "<b>Toujours une absence de preuve</b> (« Non disponible », « ? », pas de trace) → absence de preuve ≠ preuve d'absence ; mais si la règle exige une trace, c'est un écart de <b>traçabilité</b>.",
 "<b>Toujours 2 incidents critiques sur 3 hors délais</b> + réouvertures / réaffectations élevées sur ces mêmes tickets.",
 "<b>La question finale vaut le plus</b> (rapport, 6 pts) et a un plan imposé : mission + objectif · périmètre · 2 × (critère, preuve, constat, risque, reco) · actions prioritaires · conclusion."])}
{H("Ce qui peut changer à la prochaine version (estimation qualitative)")}
{T(["Partie du sujet", "Reviendra presque sûrement", "Variantes probables (à réviser)"], [
 ["<b>Ex.1</b> concepts", "Situation → concept + justification", "Autres <b>principes</b> (Start where you are, Focus on value, Keep it simple, Collaborate, Holistic, Iteratively)<br>· autres <b>dimensions</b> (O&P, I&T)<br>· <b>activités SVC</b> (Plan, Improve, Design & Transition…)<br>· Output/Outcome · types de change · types d'event · contrôles P/D/C → <b>M1</b>"],
 ["<b>Ex.2</b> données", "Tableau + info d'entretien, 4 verbes : observer · risque/contrôle/preuve · constat confirmé · test", "Tableau de <b>changements</b> (test, rollback, PIR = revue après mise en prod, CI lié)<br>· demandes d'<b>accès</b> · <b>événements</b> de supervision · <b>sauvegardes</b><br>· tickets + matrice de priorité → <b>C10, V3</b>"],
 ["<b>Ex.3</b> bloc de contrôle", "Incidents + monitoring + dispo piège", "<b>Change</b> (test / rollback / emergency)<br>· <b>continuité</b> (RTO/RPO, une valeur OK et une KO)<br>· <b>Problem</b> (incidents récurrents sans Problem)<br>· <b>fournisseur</b> (SLA mal défini) · comptes orphelins → <b>C9, V4-V5</b>"],
 ["Règle interne ajoutée", "1 règle de contrôle en plus des délais", "Double validation · test + rollback obligatoires · escalade après x min · revue trimestrielle des accès · sauvegarde toutes les x min"]], [17, 30, 53])}
{KEY("Méthode : pour chaque nouvelle donnée, écris dans la marge « critère ? preuve ? confirmé ou à vérifier ? » — c'est exactement la grille de correction.")}
""")

# =================================================================== X examen final 2026-27 corrigé
X_ = "X · Examen final 2026-27 corrigé"
SUJ_X = "<b>Examen final 2026-27</b> · Audit des SI – ITIL · 2 h · documents non autorisés · Ex.1 : 4 pts · Ex.2 : 6 pts · Ex.3 : 10 pts"

add("X0", X_, "Résumé X — l'examen 2026-27 en 1 page", f"""
{FL([("Sujet XS1-XS3", "lis l'énoncé comme le jour J"), ("Brouillon XS4", "compare chiffre ↔ objectif"), ("Rédige seul", "chrono : 20 / 35 / 55 min"), ("Corrigé X1-X7", "compare ta copie")], dark=(2,), per_row=4)}
{T(["Ex.", "Ce qu'on te donne", "Ce qu'on te demande", "Sujet", "Corrigé"], [
 ["<b>1</b> · 4 pts", "4 mini-situations", "nommer le concept ITIL + justifier", "XS1", "X1"],
 ["<b>2</b> · 6 pts", "5 tickets + extrait CMDB + entretien", "4 observations · 2 × (risque, contrôle, preuve) · 1 constat confirmé · 1 test", "XS2", "X2-X3"],
 ["<b>3</b> · 10 pts", "Cas NeoMarket : exigences, incidents, accès, monitoring, dispo", "≥ 6 pratiques · 5 observations · rapport (6 pts)", "XS3-XS4", "X4-X7"]], [12, 30, 36, 11, 11])}
{RESUME([
 "Ex.1 : souligne le <b>mot-signal</b> de la situation, puis cherche le concept dans le décodeur M1.",
 "Ex.2 : lis les tickets <b>ligne par ligne</b> (réouvertures, réaffectations, SLA) puis compare CMDB ↔ entretien.",
 "Ex.2 : un constat <b>seulement</b> si critère clair + preuves concordantes ; sinon « observation à vérifier ».",
 "Ex.2 : un test d'audit = objectif · population/échantillon · procédure · critère · preuve (C10).",
 "Ex.3 : chaque bloc de données = au moins une pratique ITIL (incidents, accès, monitoring, dispo).",
 "Ex.3 : recalcule la disponibilité annoncée (43 200 min par mois).",
 "Ex.3 : pour le rapport, choisis les 2 observations les plus <b>confirmables</b>."])}
{PIEGES([
 "Un ticket sans objectif défini pour sa priorité n'est pas « non conforme ».",
 "Une chronologie (« ensuite ») ne prouve pas une cause.",
 "Ne parle pas d'une chose que l'énoncé ne dit pas (ex. escalade absente).",
 "Une demande qui respecte la règle est un <b>point fort</b>, pas un écart."])}
<p>{REF("XS1", "sujet Ex.1")} {REF("XS2", "sujet Ex.2")} {REF("XS3", "sujet Ex.3")} {REF("X1")} {REF("X6", "rapport")}</p>
{KEY("Chaque sujet XS est suivi de son corrigé X : cache-le tant que tu n'as pas fini. Ensuite, corrige-toi en rouge : ce qui manque = ce que tu dois revoir.")}
""")

add("XS1", X_, "Sujet 2026-27 — Ex.1 · 4 situations (sans réponse)", f"""
{SUJET(SUJ_X, f'''<p><b>Exercice 1 (4 points).</b> Pour chaque situation, répondre et justifier.</p>
{OL(["Une plateforme de réservation offre toutes les fonctionnalités attendues, mais elle connaît de nombreuses interruptions en période de forte activité. S'agit-il d'un problème d'<b>Utility</b> ou de <b>Warranty</b> ? Justifier. <b>(1 pt)</b>",
 "Une équipe veut automatiser immédiatement son processus de support, qui contient beaucoup d'étapes inutiles et de transferts entre équipes. Quel <b>principe directeur</b> doit être appliqué en priorité ? Justifier. <b>(1 pt)</b>",
 "Une nouvelle version d'une application a été conçue sans consulter les utilisateurs ; leurs besoins ont été recueillis tardivement. Identifier une <b>dimension</b> ITIL et une <b>activité de la chaîne de valeur</b> concernées. Justifier. <b>(1 pt)</b>",
 "L'organisation dépend fortement d'un fournisseur Cloud ; les responsabilités et les niveaux de service attendus sont mal définis. Identifier la <b>dimension</b> concernée et citer une <b>preuve</b> à examiner. <b>(1 pt)</b>"])}''')}
{METHODE([
 "Lis la situation et <b>souligne le mot-signal</b> : « mais… », « immédiatement », « sans consulter », « fournisseur ».",
 "Cherche ce mot-signal dans la colonne de gauche du décodeur <b>M1</b>.",
 "Q1 : pose 2 questions. « Le service <i>fait-il</i> ce qu'on attend ? » puis « <i>Fonctionne-t-il</i> bien (dispo, capacité, continuité, sécurité) ? ». Laquelle a la réponse « non » ?",
 "Q2 : relis les 7 principes (M2). Lequel parle de l'<b>ordre</b> à respecter avant d'automatiser ?",
 "Q3 : il faut <b>2 réponses</b> : une des 4 dimensions (qui a été oublié ?) + une des 6 activités SVC (laquelle gère la relation avec les parties prenantes ?).",
 "Q4 : quelle dimension parle des tiers et des contrats ? Une <b>preuve</b> = un document que l'auditeur peut demander, pas une opinion.",
 "Écris toujours : « <b>[Concept]</b>. Justification : [définition en 1 phrase] + [mot de l'énoncé]. »"])}
{T(["Barème probable par situation", "0,5 pt", "0,5 pt"], [["Ce qui rapporte", "le bon concept (nom ITIL exact)", "la justification liée aux mots de la situation"]], [34, 30, 36])}
<p>{REF("X1")} {REF("M1", "décodeur")} {REF("D4", "cours")}</p>
""")

add("XS2", X_, "Sujet 2026-27 — Ex.2 · tickets + CMDB (sans réponse)", f"""
{SUJET(SUJ_X, f'''<p><b>Exercice 2 (6 points).</b> L'auditeur examine l'application <b>critique</b> de gestion commerciale APP-COM. Extrait de l'outil de tickets :</p>
{T(["Ticket", "Impact", "Urgence", "Priorité", "Réouvertures", "Réaffectations", "SLA respecté"], [
 ["INC501", "Élevé", "Élevée", "Élevée", "0", "1", "Oui"],
 ["INC502", "Élevé", "Élevée", "Élevée", "1", "5", "Non"],
 ["INC503", "Moyen", "Élevée", "Élevée", "0", "2", "Oui"],
 ["INC504", "Moyen", "Moyenne", "Modérée", "1", "4", "Non"],
 ["INC505", "Élevé", "Moyenne", "Élevée", "0", "1", "Oui"]], [13, 12, 13, 13, 16, 17, 16])}
<p><b>Extrait de la CMDB :</b></p>
{T(["CI", "Type", "Version", "Responsable", "Statut"], [["APP-COM", "Application", "5.2", "Équipe Applications", "Actif"]], [18, 20, 14, 30, 18])}
<p><b>Information recueillie en entretien :</b> l'administrateur démontre que la version réellement installée en production est la <b>5.4</b>. La mise à niveau a été faite par le changement <b>CHG087</b> ; le Change Record existe et a été autorisé.</p>
<p>Le CI n'a pas été mis à jour et aucun lien entre CHG087 et APP-COM n'est enregistré dans l'outil.</p>
{OL(["Identifier <b>quatre observations</b> ou points d'attention. <b>(2 pts)</b>",
 "Choisir deux observations et préciser pour chacune : le <b>risque</b>, le <b>contrôle attendu</b>, une <b>preuve complémentaire</b>. <b>(2 pts)</b>",
 "Formuler un <b>constat d'audit</b> uniquement pour un élément dont les preuves permettent de confirmer un écart. <b>(1 pt)</b>",
 "Proposer un <b>test d'audit</b> pour vérifier la fiabilité de la CMDB et la traçabilité des changements sur les CI. <b>(1 pt)</b>"])}''')}
<p>Méthode et brouillon : {REF("XS2B", "méthode")} · {REF("X2")}</p>
""")

add("XS2B", X_, "Sujet 2026-27 — Ex.2 méthode + brouillon (suite)", f"""
<p class="sm muted">Mots du sujet : <b>CMDB</b> = base des composants (CI) · <b>CI</b> = composant géré · <b>SLA</b> = délai promis · <b>Change Record</b> = fiche du changement.</p>
{METHODE([
 "Q1 : entoure les valeurs anormales (réouverture ≥ 1, réaffectations ≥ 3, SLA « Non ») ; vérifie chaque priorité avec la matrice M2.",
 "Q1 : compare <b>CMDB ↔ entretien</b> : version ? lien change ↔ CI ? Note aussi ce qui est correct.",
 "Q2 : 3 colonnes par observation : risque (que peut-il arriver ?) · contrôle (quelle règle l'empêche ?) · preuve (quel document demander ?).",
 "Q3 : choisis l'élément qui a un <b>critère clair</b> + <b>plusieurs preuves concordantes</b>. Pour les tickets : connais-tu le SLA applicable et les horodatages ?",
 "Q4 : test en 5 lignes (C10) ; pense à vérifier dans les <b>deux sens</b>."])}
{CALC([("Compter", f"tickets avec SLA « Non » = {B_} sur 5 → {B_} ÷ 5 × 100 = {B_} %"), ("Conclure", "les mêmes tickets ont-ils le plus de réaffectations ? observation ou constat ?")], "Brouillon de calcul — à remplir")}
{T(["Q1 · observation", "Q2 · risque", "Q2 · contrôle", "Q2 · preuve", "Q3 · confirmé ?"], [
 ["1. " + B_, B_, B_, B_, B_], ["2. " + B_, B_, B_, B_, B_], ["3. " + B_, B_, B_, B_, B_], ["4. " + B_, B_, B_, B_, B_]], [28, 18, 18, 18, 18])}
<p>{REF("X2")} {REF("X3")} {REF("C10", "test")}</p>
""")

add("XS3", X_, "Sujet 2026-27 — Ex.3 NeoMarket (sans réponse)", f"""
{SUJET(SUJ_X, f'''<p><b>Exercice 3 (10 points) — Étude de cas.</b> NeoMarket exploite une plateforme de commerce électronique : les clients consultent les produits, commandent et paient. Elle est considérée comme un <b>service critique</b>.</p>
<p><b>Exigences internes :</b> prise en charge d'un incident critique : <b>10 min</b> maximum · résolution d'un incident critique : <b>1 h 30</b> maximum · disponibilité mensuelle : <b>99,95 %</b> · tout accès privilégié doit être validé par le <b>responsable hiérarchique et</b> par le <b>propriétaire de l'application</b>.</p>
<p><b>Incidents examinés :</b></p>
{T(["Ticket", "Priorité", "Prise en charge", "Résolution", "Réouvertures", "Réaffectations"], [
 ["INC701", "Critique", "8 min", "1 h 10", "0", "1"], ["INC702", "Critique", "24 min", "2 h 30", "1", "4"], ["INC703", "Haute", "15 min", "1 h 40", "0", "2"],
 ["INC704", "Critique", "18 min", "1 h 55", "0", "3"], ["INC705", "Haute", "12 min", "1 h 25", "0", "1"]], [14, 14, 19, 17, 17, 19])}
<p><b>Demandes d'accès :</b></p>
{T(["Demande", "Accès demandé", "Validation hiérarchique", "Validation propriétaire", "Statut"], [
 ["REQ051", "Administrateur de la base de données de production", "Oui", "Non disponible", "Accordé"],
 ["REQ052", "Module de reporting", "Oui", "Oui", "Accordé"]], [13, 39, 17, 17, 14])}
<p><b>Supervision et disponibilité :</b> plusieurs alertes indiquent que les connexions à la base de données dépassent <b>95 %</b> de la capacité prévue ;</p>
<p><b>2 alertes</b> ont été clôturées sans action documentée. Une interruption de <b>40 min</b> est ensuite survenue en période de forte activité. Le rapport mensuel annonce une disponibilité de <b>99,96 %</b>.</p>
<p><b>Travail demandé :</b></p>
{OL(["Identifier au moins <b>six pratiques ITIL</b> concernées par cette situation. <b>(1,5 pt)</b>",
 "Identifier <b>cinq observations</b> ou points d'attention pertinents. <i>Attention : une observation ne constitue pas automatiquement un constat d'audit.</i> <b>(2,5 pts)</b>",
 "Choisir deux observations et rédiger un <b>extrait structuré de rapport d'audit</b> : mission et objectif · périmètre · pour chaque observation : critère, preuve, constat pouvant être confirmé, risque, recommandation · actions prioritaires · conclusion générale. <b>(6 pts)</b>"])}''')}
<p>Méthode et brouillon : {REF("XS4", "méthode")} · {REF("X4")}</p>
""")

add("XS4", X_, "Sujet 2026-27 — Ex.3 méthode + brouillon à remplir", f"""
{METHODE([
 "<b>Brouillon d'abord (10 min)</b> : remplis le tableau ci-dessous. Pour chaque incident critique : valeur − objectif.",
 "Incidents « Haute » : un objectif est-il écrit pour cette priorité ? Si non, que peux-tu conclure ?",
 "Accès : relis la règle (combien de validations ?). Compare ligne par ligne. « Non disponible » = la trace existe-t-elle ?",
 "Supervision : chaque alerte a-t-elle une action tracée ? Alertes puis panne : la chronologie <b>prouve-t-elle</b> la cause ?",
 "Disponibilité : ne crois pas le chiffre annoncé. <b>Recalcule</b> avec 43 200 min (calcul ci-dessous).",
 "Q1 : associe chaque bloc de données à 1 ou 2 pratiques (fiches C3-C9). Il en faut au moins 6.",
 "Q2 : 5 observations = fait chiffré + critère + <b>statut</b> (confirmé / à vérifier). Ajoute un point conforme.",
 "Q3 : choisis les 2 observations les plus <b>confirmables</b> ; suis le squelette C2 : mission · périmètre · 2 × (critère, preuve, constat, risque, reco) · actions · conclusion."])}
{T(["Incident critique", "PEC − 10 min", "Résolution − 1 h 30", "Réaffectations", "OK ou écart ?"], [
 ["INC701", B_, B_, B_, B_], ["INC702", B_, B_, B_, B_], ["INC704", B_, B_, B_, B_], ["Ratio", f"{B_} sur 3", f"{B_} sur 3", "", ""]], [22, 18, 22, 18, 20])}
{CALC([("Indispo max", f"43 200 × (100 − 99,95) ÷ 100 = {B_} min"),
 ("Comparer", f"arrêt réel 40 min · maximum {B_} min → dépassé ? oui / non"),
 ("Dispo réelle", f"(43 200 − 40) ÷ 43 200 × 100 = {B_} %"),
 ("Conclure", "annoncé 99,96 % · calculé ? → cohérent ou « mode de calcul à vérifier » ?")], "Calcul disponibilité — à remplir")}
{T(["Bloc", "Critère (règle)", "Fait observé", "Confirmé / à vérifier ?"], [
 ["Accès REQ051", B_, B_, B_], ["Alertes BDD", B_, B_, B_], ["Interruption 40 min", B_, B_, B_]], [20, 27, 27, 26])}
<p>{REF("X4")} {REF("X5")} {REF("X6", "rapport")} {REF("D6", "calculs")}</p>
""")

add("X1", "X · Examen final 2026-27 corrigé", "Ex.1 — 4 situations (4 pts)", f"""
<div class="q">1. Plateforme de réservation : toutes les fonctionnalités attendues, mais de nombreuses interruptions en forte activité. Utility ou Warranty ? <span class="pts">1 pt</span></div>
{ANS("<b>Warranty</b> (« fit for use » = le service fonctionne bien)", [
 "L'<b>utility</b> (ce que fait le service) est assurée : les fonctionnalités sont présentes.",
 "Le problème porte sur la <b>manière</b> dont il fonctionne : <b>disponibilité</b> et <b>capacité</b> insuffisantes en période de charge (la warranty couvre disponibilité, capacité, continuité, sécurité).",
 "Sans warranty, la valeur n'est pas délivrée même si l'utility existe."])}
<div class="q">2. Automatiser immédiatement un support plein d'étapes inutiles et de transferts. Principe directeur prioritaire ? <span class="pts">1 pt</span></div>
{ANS("<b>Optimize and automate</b> (optimiser d'abord, automatiser ensuite)", [
 "On <b>optimise d'abord</b> : cartographier le processus, supprimer les étapes sans valeur, réduire les transferts entre équipes (règles d'affectation claires).",
 "<b>Puis</b> on automatise les étapes stabilisées. Automatiser un mauvais processus ne fait qu'accélérer ses défauts.",
 "<span class='muted'>Lien acceptable : Keep it simple and practical.</span>"])}
<div class="q">3. Nouvelle version : utilisateurs non consultés, besoins recueillis tardivement. Une dimension + une activité SVC ? <span class="pts">1 pt</span></div>
{ANS("Dimension <b>Organizations and People</b> + activité SVC <b>Engage</b>", [
 "<b>Dimension Organizations and People</b> : rôles, communication, implication des parties prenantes. <i>Accepté aussi :</i> <b>Value Streams and Processes</b>, si l'on justifie que le processus de conception ne prévoit pas de recueil des besoins en amont.",
 "<b>Engage</b> (relation avec les utilisateurs) : comprendre les besoins des parties prenantes, maintenir la relation et la communication avec les utilisateurs dès le début ; Design and Transition en complément.",
 "Conséquence : risque de livrer une version qui ne répond pas au besoin (utility).",
 "<span class='muted'>Principes associés : Focus on value, Collaborate and promote visibility.</span>"])}
<div class="q">4. Forte dépendance à un fournisseur Cloud, responsabilités et niveaux de service mal définis. Dimension + une preuve ? <span class="pts">1 pt</span></div>
{ANS("Dimension <b>Partners and Suppliers</b> · preuve = <b>contrat / SLA du fournisseur Cloud</b>", [
 "<b>Partners and Suppliers</b> : relations avec les fournisseurs, contrats, répartition des responsabilités, niveaux de service attendus, dépendance aux tiers.",
 "<b>Preuve à examiner :</b> le contrat / SLA (niveau de service promis) avec le fournisseur Cloud : engagements de disponibilité, support, pénalités, réversibilité.",
 "<i>Autres preuves :</i> matrice des responsabilités (RACI), rapports de performance du fournisseur, comptes rendus de revues de service.",
 "<span class='muted'>Pratique liée : Supplier Management (C9).</span>"])}
{KEY("Gabarit Ex.1 : « [Concept]. Justification : [définition en 1 phrase] + [élément de la situation qui le prouve]. » Toujours citer le mot de l'énoncé qui déclenche le concept (M1).")}
""")

add("X2", "X · Examen final 2026-27 corrigé", "Ex.2 — lire les données · Q1 quatre observations (2 pts)", f"""
{T(["Ticket", "Impact", "Urgence", "Priorité", "Réouv.", "Réaff.", "SLA", "Lecture d'auditeur"], [
 ["INC501", "Élevé", "Élevée", "Élevée", "0", "1", "Oui", "RAS"],
 ["<b>INC502</b>", "Élevé", "Élevée", "Élevée", "<b>1</b>", "<b>5</b>", "<b>Non</b>", "Routage + résolution instable"],
 ["INC503", "Moyen", "Élevée", "Élevée", "0", "2", "Oui", "Priorité à vérifier (matrice)"],
 ["<b>INC504</b>", "Moyen", "Moyenne", "Modérée", "<b>1</b>", "<b>4</b>", "<b>Non</b>", "Routage + résolution instable"],
 ["INC505", "Élevé", "Moyenne", "Élevée", "0", "1", "Oui", "RAS"]], [10, 9, 10, 10, 8, 8, 7, 38])}
<p class="sm"><b>CMDB :</b> APP-COM · Application · <b>5.2</b> · Équipe Applications · Actif. <b>Entretien :</b> version réelle en production <b>5.4</b> (démontrée par l'administrateur) ; mise à niveau via <b>CHG087</b>, Change Record existant et <b>autorisé</b> ; CI non mis à jour ; <b>aucun lien</b> CHG087 ↔ APP-COM.</p>
<div class="q">Q1. Quatre observations / points d'attention</div>
{OL(["<b>CMDB (base des composants) inexacte</b> : la version enregistrée pour APP-COM (5.2) ne correspond pas à la version réellement installée (5.4) ; le CI (composant) n'a pas été mis à jour après CHG087.",
 "<b>Traçabilité change ↔ CI absente</b> : CHG087 n'est lié à aucun CI dans l'outil ; on ne peut pas retrouver quels changements ont affecté APP-COM. <i>Point positif : le changement est enregistré et autorisé.</i>",
 "<b>Tickets hors SLA (délai promis) = tickets les plus réaffectés et rouverts</b> : INC502 (5 réaffectations, 1 réouverture) et INC504 (4, 1) sont les seuls hors SLA.<br>→ routage et qualité de résolution à analyser ; 2 tickets sur 5 hors SLA sur une application critique.",
 "<b>Cohérence de la priorisation à vérifier</b> : Élevé × Élevée donne « Élevée » (INC501-502), comme Moyen × Élevée (INC503).<br>→ sans la <b>matrice de priorisation</b> officielle, on ne peut pas conclure ; mais pour une application critique, un niveau « Critique » pourrait être attendu pour INC501-502."])}
<p class="xs"><b>Prudence (montre la maturité) :</b> « SLA non respecté » ne prouve pas à lui seul une non-conformité : vérifier le SLA applicable, les horodatages, les suspensions (Pending) et exclusions. Ne pas relier les incidents à la version 5.4 : aucune date ne le permet.</p>
""")

add("X3", "X · Examen final 2026-27 corrigé", "Ex.2 — Q2 risques / contrôles / preuves", f"""
<div class="q">Q2. Deux observations : risque · contrôle attendu · preuve complémentaire <span class="pts">2 pts</span></div>
{PR("Obs. 1 — CMDB non mise à jour / change non lié au CI", [
 ("Risque", "Analyse d'impact et diagnostic faussés (le support travaille sur la 5.2)<br>· mauvaise évaluation du risque des prochains changements<br>· perte de traçabilité · vulnérabilités ou licences non suivies"),
 ("Contrôle attendu", "Mise à jour du CI et <b>lien change ↔ CI obligatoires avant la clôture</b> du Change Record (fiche du changement) : checklist / blocage dans l'outil<br>· vérification post-implémentation<br>· rapprochement périodique CMDB ↔ production"),
 ("Preuve compl.", "Change Record CHG087 complet (CI prévus, date de mise en production, PIR = revue après mise en prod)<br>· historique du CI (date de dernière modification)<br>· procédure de changement / configuration · résultat d'un outil de découverte")])}
{PR("Obs. 2 — INC502 / INC504 réaffectés, rouverts, hors SLA", [
 ("Risque", "Résolution allongée et indisponibilité prolongée d'une application <b>critique</b> de gestion commerciale<br>· perte de ventes · résolutions instables · non-respect des engagements"),
 ("Contrôle attendu", "Règles de <b>catégorisation et d'affectation</b> (routage)<br>· escalade au-delà de n réaffectations ou d'un délai<br>· <b>validation de la résolution</b> par l'utilisateur avant clôture · revue des tickets rouverts"),
 ("Preuve compl.", "Historique horodaté des affectations · motif de réouverture<br>· SLA applicable et horodatages (suspensions)<br>· procédure d'escalade · matrice de priorisation")])}
{KEY("Gabarit Q2 : pour chaque observation, 3 lignes — RISQUE (que peut-il arriver ?) · CONTRÔLE (quelle règle l'empêche ?) · PREUVE (quel document demander ?).")}
<p>Suite : {REF("X3B", "Q3 constat + Q4 test")}</p>
""")

add("X3B", "X · Examen final 2026-27 corrigé", "Ex.2 — Q3 constat · Q4 test d'audit (suite)", f"""
<div class="q">Q3. Constat — uniquement là où l'écart est confirmé <span class="pts">1 pt</span></div>
{ANS("Constat retenu : <b>CMDB non à jour pour APP-COM après le changement CHG087</b>", "<u>La version de l'application APP-COM enregistrée dans la CMDB (5.2) ne correspond pas à la version réellement installée en production (5.4), démontrée par l'administrateur. La mise à niveau a été réalisée dans le cadre du changement autorisé CHG087, mais le CI n'a pas été mis à jour et aucun lien entre CHG087 et APP-COM n'est enregistré dans l'outil.</u>")}
{PR("Pourquoi celui-là", [
 ("Critère clair", "CMDB exacte, CI mis à jour après changement"),
 ("3 preuves concordantes", "Extrait CMDB · démonstration en production · Change Record"),
 ("Pas les tickets", "Ils exigent encore la vérification du SLA et de la matrice → observations, pas constats")])}
<div class="q">Q4. Test d'audit : fiabilité de la CMDB et traçabilité des changements sur les CI <span class="pts">1 pt</span></div>
{PR("Test d'audit — CMDB et changements", [
 ("Objectif", "Vérifier que les CI reflètent la production et que chaque changement est lié aux CI qu'il modifie."),
 ("Population / échantillon", "Changements <b>clôturés</b> sur les 3 derniers mois (dont CHG087) → échantillon de 20-25, en priorité sur les CI critiques."),
 ("Procédure sens 1", "<b>Change → CI</b> : pour chaque changement, vérifier le lien vers le(s) CI et que les attributs (version, statut) ont été mis à jour <b>après</b> la date de mise en production."),
 ("Procédure sens 2", "<b>CMDB → production</b> : pour un échantillon de CI critiques, comparer version / statut / localisation avec la console d'administration ou un outil de découverte.<br>Et l'inverse : composants en production absents de la CMDB."),
 ("Critère / résultat", "0 écart attendu sur les CI critiques ; calcul d'un <b>taux d'écart</b> (ex. 6 changements sur 25 sans lien CI) ; chaque écart documenté par capture / export.")])}
""")

add("X4", "X · Examen final 2026-27 corrigé", "Ex.3 NeoMarket — lire les données (brouillon) · Q1 pratiques", f"""
<p class="sm"><b>Exigences :</b> PEC (prise en charge) critique ≤ <b>10 min</b> · résolution critique ≤ <b>1 h 30</b> · dispo mensuelle <b>99,95 %</b> · accès privilégié = validation <b>hiérarchique + propriétaire</b> de l'application.</p>
{T(["Ticket", "Prio.", "PEC", "Résolution", "Réouv.", "Réaff.", "Verdict"], [
 ["INC701", "Critique", "8 min OK", "1 h 10 OK", "0", "1", "<b>Conforme</b> (point fort)"],
 ["INC702", "Critique", "<span class='ko'>24 min</span> (+14)", "<span class='ko'>2 h 30</span> (+1 h)", "<b>1</b>", "<b>4</b>", "<b>Écart</b> double"],
 ["INC703", "Haute", "15 min", "1 h 40", "0", "2", "Pas d'objectif « Haute » → à vérifier"],
 ["INC704", "Critique", "<span class='ko'>18 min</span> (+8)", "<span class='ko'>1 h 55</span> (+25 min)", "0", "<b>3</b>", "<b>Écart</b> double"],
 ["INC705", "Haute", "12 min", "1 h 25", "0", "1", "RAS"]], [11, 11, 16, 19, 8, 8, 27])}
{T(["Bloc", "Fait", "Critère", "Nature"], [
 ["Accès REQ051", "Accès <b>administrateur BDD de production</b> accordé ; validation hiérarchique Oui ; validation propriétaire « Non disponible »", "Double validation obligatoire", "<b>Écart confirmé</b> (aucune trace de la 2e validation)"],
 ["Accès REQ052", "Reporting : 2 validations, accordé", "Idem", "<b>Conforme</b>"],
 ["Monitoring", "Plusieurs alertes connexions BDD &gt; 95 % de la capacité ; 2 clôturées sans action documentée", "Alerte significative = action tracée", "<b>Constat</b> (traçabilité) ; capacité"],
 ["Interruption", "40 min <b>ensuite</b>, en forte activité", "Impact métier", "Lien avec les alertes <b>à investiguer</b>"],
 ["Disponibilité", "Annoncée 99,96 % ≥ 99,95 %", "99,95 % → max <b>21,6 min</b> / mois (30 j)", "40 min ⇒ ≈ <b>99,91 %</b> en 24/7 : calcul <b>à vérifier</b>"]], [15, 40, 22, 23])}
<p class="xs">Calcul : 40 ÷ 43 200 = 0,093 % → 100 − 0,093 = <b>99,907 %</b> (31 j : 99,910 %). Pour afficher 99,96 % avec 40 min d'arrêt, il faudrait mesurer sur ≈ 100 000 min ou exclure des plages : demander la méthode.</p>
<div class="q">Q1. Au moins six pratiques ITIL concernées <span class="pts">1,5 pt</span></div>
{T(["Pratique", "Élément du cas"], [
 ["<b>Incident Management</b>", "INC701-705 : délais, réouvertures, réaffectations"],
 ["<b>Service Desk</b>", "Prise en charge et routage (3-4 réaffectations)"],
 ["<b>Service Level Management</b>", "Objectifs 10 min / 1 h 30 / 99,95 % vs résultats"],
 ["<b>Service Request Management</b>", "Demandes d'accès REQ051-052 et leurs validations"],
 ["<b>Information Security Management</b>", "Accès administrateur BDD de production sans 2e validation"],
 ["<b>Monitoring and Event Management</b>", "Alertes &gt; 95 % clôturées sans action"],
 ["<b>Capacity and Performance Mgmt</b>", "Connexions BDD proches de la capacité prévue"],
 ["<b>Availability Management</b>", "Interruption de 40 min, calcul de 99,96 %"],
 ["<b>Problem Management</b>", "Alertes répétées + interruption sans analyse de cause"]], [38, 62])}
""")

add("X5", "X · Examen final 2026-27 corrigé", "Ex.3 — Q2 cinq observations (« une observation ≠ un constat »)", f"""
<p class="xs muted">2,5 pts = 0,5 par observation : fait chiffré + critère + statut (confirmé / à vérifier). Le statut est ce que la consigne « Attention » vérifie.</p>
{T(["#", "Observation", "Statut"], [
 ["1", "<b>Incidents critiques hors délais</b> — sur 3 incidents critiques, 2 (INC702 : PEC 24 min, résolution 2 h 30 ; INC704 : 18 min, 1 h 55) dépassent à la fois les 10 min et 1 h 30 ; INC702 rouvert, réaffectations 4 et 3.", "<b>Écart confirmable</b> (chiffres vs exigences)"],
 ["2", "<b>Accès privilégié sans double validation</b> — REQ051 (administrateur de la BDD de production) accordé alors que la validation du propriétaire est « non disponible » ; la règle exige les deux.", "<b>Écart confirmable</b> (règle explicite, trace absente)"],
 ["3", "<b>Alertes de capacité non traitées</b> — plusieurs alertes de connexions BDD &gt; 95 %, dont 2 clôturées sans action documentée.", "Écart de <b>traçabilité</b> ; risque de capacité"],
 ["4", "<b>Interruption de 40 min en forte activité</b> survenue après ces alertes — impact métier élevé pour un service critique ; aucune analyse de cause (Problem) mentionnée.", "Lien causal <b>à investiguer</b>"],
 ["5", "<b>Disponibilité annoncée incohérente</b> — 99,96 % ≥ 99,95 % mais 40 min d'arrêt dépassent les 21,6 min tolérées sur un mois en 24/7 (≈ 99,91 %).", "Mode de calcul <b>à vérifier</b> ; si confirmé : objectif non atteint"]], [4, 72, 24])}
{H("Ce qu'il ne faut PAS écrire")}
{UL(["« INC703 est non conforme » → aucun objectif « Haute » n'est fixé : point à vérifier.",
 "« Les alertes ont causé la panne » → chronologie seulement : à investiguer.",
 "« La disponibilité est respectée » sans réserve → c'est le piège du calcul.",
 "« Pas d'escalade » → l'énoncé ne dit rien de l'escalade cette fois : ne pas inventer de preuve.",
 "« REQ052 non conforme » → il respecte la règle : c'est un <b>point fort</b> à citer."])}
{BOX("Points forts à mentionner (objectivité, bonus)", "Exigences formalisées et mesurables · INC701 et INC705 traités rapidement · REQ052 conforme (double validation) · supervision en place qui détecte la saturation.", "g")}
{KEY("Pour le rapport (Q3), choisis les 2 observations CONFIRMABLES : (1) incidents critiques hors délais, (2) accès privilégié REQ051.")}
""")

add("X6", "X · Examen final 2026-27 corrigé", "Ex.3 Q3 — rapport (1/3) : mission · périmètre", f"""
{FL([("Mission", "objectif"), ("Périmètre", "pratiques + données"), ("Obs. 1 + 2", "critère · preuve · constat · risque · reco"), ("Actions", "priorité · resp. · échéance"), ("Conclusion", "niveau de maîtrise")], dark=(2,))}
<div class="box"><div class="bt">Rapport d'audit — Gestion opérationnelle de la plateforme NeoMarket (extrait)</div>
<p><b>1. Mission et objectif.</b></p>
{UL(["À la demande de la direction, une mission d'audit ciblée a été menée sur la plateforme de commerce électronique de NeoMarket, qui permet aux clients de consulter les produits, de commander et de payer, et qui est considérée comme un <b>service critique</b>.",
 "L'objectif est d'<b>évaluer si la gestion des incidents, des accès privilégiés, de la supervision et de la disponibilité permet de respecter les exigences internes</b> :<br>PEC (prise en charge) des incidents critiques ≤ 10 min · résolution ≤ 1 h 30 · disponibilité mensuelle 99,95 % · double validation des accès privilégiés.",
 "… et de maîtriser les risques d'interruption et d'accès non autorisé."])}
<p><b>2. Périmètre.</b></p>
{UL(["<b>Incident Management / Service Desk</b> (échantillon INC701 à INC705) ;",
 "<b>Service Request et Information Security Management</b> (demandes d'accès REQ051 et REQ052) ;",
 "<b>Monitoring, Capacity &amp; Performance et Availability</b> (alertes, interruption de 40 min, calcul de disponibilité) ;",
 "<b>Service Level Management</b>."])}
<p><b>Méthodologie :</b> analyse des tickets et de leurs horodatages, des demandes d'accès et de leurs validations, des journaux de supervision et du rapport de disponibilité.</p>
<p><b>Référentiel :</b> exigences internes ; ITIL comme bonnes pratiques.</p></div>
<p>Suite : {REF("X6B", "observations 1 et 2")}</p>
""")

add("X6B", "X · Examen final 2026-27 corrigé", "Ex.3 Q3 — rapport (2/3) : observations 1 et 2 (suite)", f"""
{PR("Observation retenue n°1 — Traitement des incidents critiques", [
 ("Critère", "Un incident critique doit être pris en charge en 10 minutes maximum et résolu en 1 h 30 maximum."),
 ("Preuves", "INC702 : PEC 24 min, résolution 2 h 30, 1 réouverture, 4 réaffectations.<br>INC704 : PEC 18 min, résolution 1 h 55, 3 réaffectations.<br>INC701 : 8 min / 1 h 10 (conforme)."),
 ("Constat", "<u>Sur les trois incidents critiques de l'échantillon, deux (INC702 et INC704) ont dépassé à la fois le délai de prise en charge de 10 minutes (+14 et +8 min) et le délai de résolution de 1 h 30 (+1 h et +25 min) ; ces deux incidents présentent aussi un nombre élevé de réaffectations (4 et 3).</u> <i>(Non-conformité majeure : service critique.)</i>"),
 ("Risques", "Indisponibilité prolongée des commandes et des paiements · perte de chiffre d'affaires et de clients · mobilisation tardive des équipes compétentes · résolutions instables (réouverture)."),
 ("Reco R1", "Mettre en place une <b>alerte et une escalade automatiques</b> lorsque la prise en charge d'un incident critique dépasse 10 minutes<br>· revoir les <b>règles de catégorisation et d'affectation</b> pour limiter les réaffectations<br>· analyser mensuellement les incidents critiques hors délai et rouverts.")])}
{PR("Observation retenue n°2 — Validation des accès privilégiés", [
 ("Critère", "Toute demande d'accès privilégié doit être approuvée par le responsable hiérarchique <b>et</b> par le propriétaire de l'application avant d'être accordée."),
 ("Preuves", "REQ051 (accès administrateur à la base de données de production) : validation hiérarchique « Oui », validation propriétaire « Non disponible », accès accordé.<br>REQ052 (module de reporting) : deux validations, accès accordé."),
 ("Constat", "<u>L'accès administrateur à la base de données de production (REQ051) a été accordé sans qu'une validation du propriétaire de l'application ne soit disponible, contrairement à la règle interne de double validation des accès privilégiés.</u> <i>(Non-conformité majeure : accès à privilèges élevés sur des données de production.)</i>"),
 ("Risques", "Accès non autorisé ou excessif aux données clients et de paiement · modification ou suppression de données de production · fraude · non-conformité à la protection des données."),
 ("Reco R2", "<b>Bloquer dans l'outil</b> l'octroi d'un accès privilégié tant que les deux validations ne sont pas enregistrées<br>· <b>revoir immédiatement</b> l'accès REQ051 (régulariser ou retirer)<br>· réaliser une <b>revue périodique</b> des comptes à privilèges.")])}
""")

add("X7", "X · Examen final 2026-27 corrigé", "Ex.3 Q3 — rapport (3/3) : actions · conclusion", f"""
{H("Actions prioritaires")}
{T(["Action", "Priorité", "Responsable", "Échéance"], [
 ["Régulariser ou retirer l'accès REQ051 ; revue de tous les accès administrateur", "Critique", "Propriétaire application / RSSI", "Immédiat"],
 ["Blocage de l'octroi sans double validation", "Haute", "Responsable outil ITSM / RSSI", "≤ 1 mois"],
 ["Escalade automatique des incidents critiques &gt; 10 min ; règles d'affectation", "Haute", "Incident Manager / Service Desk Manager", "≤ 1 mois"],
 ["Action et commentaire obligatoires à la clôture d'une alerte ; Problem pour les alertes récurrentes ; plan de capacité BDD", "Haute", "Équipe supervision / Problem Manager", "Court terme"],
 ["Vérifier la méthode de calcul de la disponibilité (40 min vs 99,96 %)", "Moyenne", "Service Level Manager", "Prochain rapport"]], [46, 11, 26, 17])}
{PR("Conclusion générale (à recopier en 4 phrases)", [
 ("Cadre existant", "NeoMarket dispose d'un cadre de gestion du service (exigences formalisées, outil de tickets, circuit de validation des accès, supervision)."),
 ("Niveau de maîtrise", "Toutefois, <b>le niveau de maîtrise reste insuffisant</b> pour un service critique : deux incidents critiques sur trois dépassent les délais de prise en charge et de résolution, et un accès administrateur à la base de production a été accordé sans la validation du propriétaire."),
 ("Priorités", "La mise en œuvre <b>prioritaire</b> des recommandations R1 et R2, complétée par un traitement tracé des alertes de capacité, permettra de réduire les risques d'interruption et d'accès non autorisé ; un <b>suivi formalisé</b> du plan d'action est recommandé."),
 ("Réserve", "<i>Le lien entre les alertes et l'interruption de 40 minutes ainsi que le calcul de la disponibilité nécessitent des vérifications complémentaires avant d'être qualifiés de constats.</i>")])}
{KEY("Plan du rapport = 5 titres visibles : Mission · Périmètre · Observations (critère, preuve, constat, risque, reco) · Actions prioritaires · Conclusion. Un titre oublié = des points perdus.")}
""")

# =================================================================== M mémo (documents non autorisés)
add("M0", "M · Mémo à apprendre (sans documents)", "Résumé M — quoi apprendre par cœur", f"""
{_uw()}
{RESUME([
 "<b>7 principes</b> → VSPCHSO : Value · Start · Progress · Collaborate · Holistic · Simple · Optimize.",
 "<b>4 dimensions</b> → les gens (O&P) · la techno (I&T) · les tiers (P&S) · les flux (VS&P).",
 "<b>6 activités SVC</b> → PIE-DOD : Plan · Improve · Engage · Design & Transition · Obtain/Build · Deliver & Support.",
 "<b>Warranty</b> = DCCS : disponibilité · capacité · continuité · sécurité. <b>Gouvernance</b> = EDM.",
 "<b>Chaîne d'audit</b> = critère → preuve → observation → constat → risque → recommandation → plan.",
 "<b>Changes</b> : standard (préautorisé) · normal (évalué, autorisé) · emergency (accéléré, tracé). <b>Events</b> : I · W · E.",
 "<b>Priorité</b> = impact × urgence. <b>Seuils dispo</b> : 99,9 % → 43,2 min · 99,95 % → 21,6 min par mois."])}
{CALC([("Formule", "indispo max = 43 200 × (100 − objectif) ÷ 100"),
 ("Remplacer", "43 200 × (100 − 99,95) ÷ 100 = 43 200 × 0,05 ÷ 100"),
 ("Calculer", "= 2 160 ÷ 100 = <b>21,6 min</b> par mois (30 j)"),
 ("Conclure", "plus de 21,6 min d'arrêt sur le mois → objectif 99,95 % non atteint (si mesure 24/7)")], "Calcul 1 — arrêt maximum toléré")}
{CALC([("Lire le ticket", "impact Élevé · urgence Élevée"),
 ("Matrice M2", "ligne « Élevé » × colonne « Élevée » → Critique (P1) (repère usuel)"),
 ("Comparer", "priorité notée dans le ticket = « Élevée » → différent du repère"),
 ("Conclure", "« cohérence à vérifier avec la matrice de priorisation de l'organisation »")], "Calcul 2 — vérifier une priorité (impact × urgence)")}
<p>{REF("M1", "décodeur")} {REF("M2", "listes")} {REF("L2", "définitions")}</p>
{KEY("Récite M2 à voix haute 3 fois, puis cache la page et réécris les listes : c'est ce que tu auras sans documents.")}
""")

add("M1", "M · Mémo à apprendre (sans documents)", "Décodeur Ex.1 : mot de l'énoncé → concept ITIL", f"""
<p class="xs muted">Ex.1 = reconnaître le concept caché dans la situation. Apprends la colonne « signal ».</p>
{T(["Signal dans la situation", "Concept à répondre"], [
 ["« toutes les fonctionnalités… mais » lenteurs, pannes, failles, pas de reprise", "<b>Warranty</b> (dispo, capacité, continuité, sécurité)"],
 ["« fonctionne parfaitement… mais » ne fait pas ce dont l'utilisateur a besoin", "<b>Utility</b> (fit for purpose)"],
 ["Automatiser tout de suite un processus lourd / avec étapes inutiles", "<b>Optimize and automate</b> (optimiser d'abord)"],
 ["Tout remplacer / repartir de zéro alors que des éléments fonctionnent", "<b>Start where you are</b>"],
 ["Grand projet livré en une fois, sans retour intermédiaire", "<b>Progress iteratively with feedback</b>"],
 ["Silos, équipes qui ne partagent pas l'information, décisions opaques", "<b>Collaborate and promote visibility</b>"],
 ["Optimiser une équipe sans voir l'impact sur les autres / l'ensemble", "<b>Think and work holistically</b>"],
 ["Procédures, validations, rapports qui n'apportent rien", "<b>Keep it simple and practical</b>"],
 ["Activité/indicateur sans lien avec le besoin du client", "<b>Focus on value</b>"],
 ["Rôles flous, compétences, culture, communication, utilisateurs non consultés", "Dimension <b>Organizations and People</b>"],
 ["Outils, données, infrastructure, obsolescence, supervision absente, Cloud technique", "Dimension <b>Information and Technology</b>"],
 ["Fournisseur, contrat, SLA externe, responsabilités avec un tiers, externalisation", "Dimension <b>Partners and Suppliers</b>"],
 ["Processus, workflow, transferts entre équipes, étapes, coordination", "Dimension <b>Value Streams and Processes</b>"],
 ["Besoins recueillis tard, relation avec les utilisateurs, communication", "SVC <b>Engage</b>"],
 ["Vision, priorités, feuille de route absentes", "SVC <b>Plan</b>"],
 ["Pas de retour d'expérience, mêmes erreurs répétées", "SVC <b>Improve</b>"],
 ["Nouvelle version mal préparée, mise en service mal conçue", "SVC <b>Design and Transition</b>"],
 ["Composants, licences, achats ou développements en retard", "SVC <b>Obtain/Build</b>"],
 ["Incidents, demandes, exploitation au quotidien", "SVC <b>Deliver and Support</b>"],
 ["« incident résolu » vs « l'utilisateur a pu reprendre son travail »", "<b>Output</b> vs <b>Outcome</b>"],
 ["Celui qui définit les exigences / utilise / finance", "<b>Customer</b> / <b>User</b> / <b>Sponsor</b>"]], [60, 40])}
""")

add("M2", "M · Mémo à apprendre (sans documents)", "Listes par cœur · moyens mnémotechniques · priorité", f"""
{T(["À réciter", "Liste", "Astuce"], [
 ["<b>7 principes</b>", "Focus on value · Start where you are · Progress iteratively with feedback · Collaborate and promote visibility · Think and work holistically · Keep it simple and practical · Optimize and automate", "« <b>V</b>alue <b>S</b>tart <b>P</b>rogress <b>C</b>ollaborate <b>H</b>olistic <b>S</b>imple <b>O</b>ptimize » → <b>VSPCHSO</b>"],
 ["<b>4 dimensions</b>", "Organizations and People · Information and Technology · Partners and Suppliers · Value Streams and Processes", "« <b>OPIT PSVS</b> » : les gens, la techno, les tiers, les flux"],
 ["<b>6 activités SVC</b>", "Plan · Improve · Engage · Design and Transition · Obtain/Build · Deliver and Support", "« <b>PIE-DOD</b> »"],
 ["<b>5 composantes SVS</b>", "Guiding Principles · Governance · Service Value Chain · Practices · Continual Improvement", "« <b>G G S P C</b> » ; entrée = demande/opportunité, sortie = valeur"],
 ["<b>Warranty</b>", "Disponibilité · capacité · continuité · sécurité", "« <b>DCCS</b> »"],
 ["<b>Gouvernance</b>", "Evaluate · Direct · Monitor", "<b>EDM</b>"],
 ["<b>Chaîne d'audit</b>", "Critère → preuve → observation → constat → risque → recommandation → plan d'action", "« <b>C P O C R R P</b> »"],
 ["<b>Types de change</b>", "Standard (préautorisé) · Normal (évalué, autorisé) · Emergency (accéléré, tracé)", ""],
 ["<b>Types d'event</b>", "Informational · Warning · Exception", "« <b>I W E</b> » = normal · seuil approché · seuil dépassé"],
 ["<b>Contrôles</b>", "Préventif · Détectif · Correctif", "P / D / C"]], [17, 55, 28])}
{H("Matrice de priorité impact × urgence (repère usuel)")}
{T(["Impact ↓ / Urgence →", "Élevée", "Moyenne", "Faible"], [["<b>Élevé</b>", "Critique (P1)", "Élevée (P2)", "Modérée (P3)"], ["<b>Moyen</b>", "Élevée (P2)", "Modérée (P3)", "Basse (P4)"], ["<b>Faible</b>", "Modérée (P3)", "Basse (P4)", "Planifiée (P5)"]], [28, 24, 24, 24])}
<p class="xs">À l'examen, la matrice de l'entreprise n'est pas donnée : <b>compare</b> à ce repère mais écris « cohérence à vérifier avec la matrice de priorisation de l'organisation ».</p>
{H("Seuils de disponibilité à connaître (mois de 30 j = 43 200 min)")}
<p class="sm">99 % → 432 min · 99,5 % → 216 min · <b>99,9 % → 43,2 min</b> · <b>99,95 % → 21,6 min</b> · 99,99 % → 4,3 min. Formule : dispo = (temps convenu − arrêt) ÷ temps convenu.</p>
""")


# ------------------------------------------------------------------ B correction
FLOW = """<div class="flow">
<div class="st"><b>(1) Incident</b>Enregistrer · catégoriser · prioriser (impact × urgence) · diagnostiquer · rétablir (redémarrage = workaround) · clôturer après validation</div>
<div class="ar">→<div class="dec"></div></div>
<div class="st"><b>(2) Problem</b>Déclencheur : incidents <u>récurrents</u> → Problem Record · analyse cause racine · workaround / Known Error · solution permanente</div>
<div class="ar">→</div>
<div class="st"><b>(3) Change</b>Si modification nécessaire → RFC / Change Record · évaluer risque & impact · <u>autoriser</u> · <u>tester</u> · planifier + rollback · mettre en œuvre · vérifier (PIR)</div>
</div>
<p class="sm"><b>Retour :</b> Change réussi → mise à jour CMDB → clôture du Problem / Known Error → suivi : les incidents ne se reproduisent plus.</p>"""

# =================================================================== L lexique — définitions clés (A → Z)
L = "L · Lexique — définitions clés"
add("L1", L, "Audit des SI — définitions clés (A → I)", GLOSS([
 ("Assurance raisonnable", "Finalité de l'audit : donner une confiance <b>élevée mais non absolue</b> que les risques sont maîtrisés, plus des axes d'amélioration."),
 ("Audit des SI", "Démarche <b>structurée, indépendante et objective</b> d'évaluation du SI : maîtrise des risques, existence et efficacité des contrôles, conformité, fiabilité et performance des processus et services IT."),
 ("Audit (4 types)", "<b>Organisationnel</b> (gouvernance, rôles, procédures) · <b>technique</b> (infrastructures) · <b>applicatif</b> (applications, données) · <b>de conformité</b> (lois, normes, règles internes)."),
 ("Constat", "Situation observée <b>appuyée par des preuves</b> qui met en évidence un <b>écart attendu ↔ observé</b> ; factuel, précis, vérifiable, pertinent. Une observation ≠ un constat."),
 ("Conformité", "Respect des exigences (normes, réglementation, politiques internes, contrats / SLA) ; on compare observé ↔ attendu pour relever les écarts."),
 ("Contrôle", "Mesure qui réduit ou maîtrise un risque : <b>préventif</b> (empêcher), <b>détectif</b> (identifier vite), <b>correctif</b> (corriger). L'auditeur vérifie existence, pertinence, efficacité."),
 ("COBIT", "Référentiel de <b>gouvernance et de contrôle</b> du SI."),
 ("Criticité", "Niveau d'importance d'un écart ou d'un risque (probabilité × impact) servant à <b>prioriser</b> les recommandations."),
 ("Échantillon", "Sous-ensemble d'éléments testés (ex. 20 tickets) ; on exprime toujours le résultat en <b>ratio</b> : « x sur n »."),
 ("Écart", "Différence entre ce qui est attendu (procédure, SLA, norme) et ce qui est observé."),
 ("ISO/IEC 20000", "Norme de <b>management des services IT</b> (certifiable)."),
 ("ISO/IEC 27001", "Norme de <b>management de la sécurité de l'information</b> (SMSI, certifiable)."),
]))

add("L1B", L, "Audit des SI — définitions clés (O → T) (suite)", GLOSS([
 ("Observation", "Fait relevé dans les données (chiffre, ticket, log) ; devient un <b>constat</b> quand on lui associe l'attendu, la preuve et le risque."),
 ("Périmètre", "Ce qui est audité (services, processus, période, sites) et ce qui ne l'est pas ; fixé à la planification."),
 ("Phases de l'audit", "<b>Planification</b> (objectifs, périmètre, risques, plan) → <b>réalisation</b> (preuves, entretiens, tests) → <b>rapport</b> → suivi des recommandations."),
 ("Plan d'action", "Réponse de la direction : action, <b>responsable</b>, <b>échéance</b>, indicateur de suivi."),
 ("Preuve d'audit", "Élément <b>objectif et vérifiable</b> (document, log, observation, entretien, résultat de test), <b>suffisant et pertinent</b>."),
 ("Rapport d'audit", "Contexte, objectifs et périmètre, méthodologie, constats, risques, recommandations, conclusion et plan d'action ; <b>factuel, objectif, précis, traçable, concis, orienté action</b>."),
 ("Recommandation", "Action proposée pour corriger un écart et réduire le risque ; concrète, priorisée, réalisable."),
 ("Référentiel", "Ensemble de bonnes pratiques ou d'exigences servant d'attendu : COBIT, ISO 27001, ISO 20000, ITIL."),
 ("Risque", "Possibilité qu'un événement affecte l'atteinte des objectifs du SI ou la qualité d'un service ; évalué par <b>probabilité × impact</b>."),
 ("Test d'audit", "Vérification que le contrôle prévu <b>fonctionne réellement</b> : population, échantillon, attendu, méthode, preuve, critère de conclusion (C10)."),
 ("Traçabilité", "Capacité à retrouver qui a fait quoi, quand et pourquoi (tickets, logs, validations) ; sans elle, pas de preuve."),
]))

add("L2", L, "ITIL 4 — concepts clés (4 → P)", GLOSS([
 ("4 dimensions", "<b>Organizations & People</b> · <b>Information & Technology</b> · <b>Partners & Suppliers</b> · <b>Value Streams & Processes</b> : vision holistique d'un service."),
 ("7 principes directeurs", "Focus on value · Start where you are · Progress iteratively with feedback · Collaborate and promote visibility · Think and work holistically · Keep it simple and practical · Optimize and automate."),
 ("Amélioration continue", "Modèle en 7 étapes : vision → où sommes-nous ? → où aller ? → comment ? → agir → avons-nous réussi ? → maintenir la dynamique."),
 ("Co-création de valeur", "La valeur naît de l'<b>interaction</b> fournisseur ↔ consommateur (collaboration, feedback)."),
 ("Customer / User / Sponsor", "<b>Customer</b> définit les exigences et répond des résultats · <b>User</b> utilise le service · <b>Sponsor</b> autorise le budget."),
 ("Gouvernance", "Système par lequel l'organisation est <b>dirigée et contrôlée</b> : <b>Evaluate · Direct · Monitor</b>."),
 ("ITIL", "Cadre de <b>bonnes pratiques</b> de gestion des services IT (ITSM) pour concevoir, fournir et améliorer des services de qualité ; ITIL 4 centré sur la valeur."),
 ("Output", "Résultat <b>produit par une activité</b> (ex. incident résolu, connexion rétablie)."),
 ("Outcome", "Résultat <b>obtenu par la partie prenante</b> (ex. l'utilisateur reprend son travail) ; ITIL privilégie l'outcome."),
 ("PESTLE", "Facteurs externes : Politique, Économique, Social, Technologique, Légal, Environnemental."),
 ("Pratique", "Ensemble de ressources organisationnelles pour réaliser un travail ; ITIL 4 : <b>34 pratiques</b> (14 générales, 17 de service, 3 techniques)."),
]))

add("L2B", L, "ITIL 4 — concepts clés (P → W) (suite)", GLOSS([
 ("Processus", "Ensemble d'activités qui transforment des <b>entrées</b> en <b>sorties</b> (I → P → C, SIPOC)."),
 ("Service", "Moyen de permettre la <b>co-création de valeur</b> en facilitant les résultats voulus par le client, <b>sans qu'il gère certains coûts et risques</b>."),
 ("Service Management", "Capacités organisationnelles spécialisées pour créer de la valeur sous forme de services."),
 ("Service Provider", "Organisation qui fournit le service ; relation = provision + consommation + gestion de la relation."),
 ("Service Value Chain", "6 activités : <b>Plan · Improve · Engage · Design & Transition · Obtain/Build · Deliver & Support</b>."),
 ("Service Value System", "5 composantes : principes directeurs, gouvernance, chaîne de valeur, pratiques, amélioration continue : transforme demande / opportunité en valeur."),
 ("Utility", "« <b>Fit for purpose</b> » : ce que fait le service (répond au besoin)."),
 ("Valeur", "Bénéfices, utilité, importance <b>perçus</b> par les parties prenantes : subjective et évolutive."),
 ("Value stream", "Suite d'étapes qui crée un produit ou un service pour un consommateur (combinaison d'activités de la chaîne de valeur)."),
 ("Warranty", "« <b>Fit for use</b> » : comment fonctionne le service : <b>disponibilité, capacité, continuité, sécurité</b>."),
]))

add("L3", L, "Pratiques ITIL et indicateurs (A → K)", GLOSS([
 ("Availability", "Capacité d'un service à fonctionner <b>quand c'est nécessaire</b> au niveau convenu : Dispo = (temps convenu − indispo) ÷ temps convenu × 100."),
 ("BIA", "Business Impact Analysis : évalue l'impact métier d'une interruption pour fixer RTO / RPO."),
 ("Capacity / Performance", "<b>Capacité</b> = charge supportable · <b>performance</b> = fonctionnement observé (temps de réponse, CPU, débit)."),
 ("Change (changement)", "Ajout, modification ou suppression de <b>tout élément pouvant affecter un service</b> ; types : <b>standard</b> (pré-autorisé), <b>normal</b> (évalué, autorisé), <b>urgent</b>."),
 ("Change authority (CAB)", "Personne ou groupe qui <b>autorise</b> un changement après évaluation des risques."),
 ("CI / CMDB", "<b>CI</b> = composant à gérer pour fournir un service · <b>CMDB</b> = base qui enregistre les CI, leurs versions et relations."),
 ("Continuité", "Maintenir ou rétablir un service à un niveau acceptable après une <b>interruption majeure</b> (plan de continuité testé)."),
 ("Escalade", "<b>Fonctionnelle</b> (vers un niveau plus compétent) ou <b>hiérarchique</b> (vers un responsable) d'un incident."),
 ("Event / Alert", "<b>Événement</b> = changement d'état significatif d'un CI ou service · <b>alerte</b> = événement qui demande une action."),
 ("Incident", "<b>Interruption non planifiée</b> ou réduction de la qualité d'un service ; priorité : <b>restaurer</b> au plus vite."),
 ("Incident majeur", "Incident à impact très élevé : procédure dédiée, communication renforcée, revue post-incident."),
 ("Information Security", "Protéger <b>confidentialité, intégrité, disponibilité</b> (CIA) de l'information : accès, MFA, revue des droits."),
 ("Known error / Workaround", "<b>Erreur connue</b> = problème analysé dont la cause est identifiée · <b>contournement</b> = moyen de réduire l'impact sans corriger la cause."),
 ("KPI", "Indicateur clé mesurable (délai de prise en charge, taux de résolution, disponibilité) comparé à un objectif."),
]))

add("L3B", L, "Pratiques ITIL et indicateurs (M → S) (suite)", GLOSS([
 ("MTBF / MTRS", "<b>MTBF</b> = temps moyen entre pannes (↑ fiable) · <b>MTRS</b> = temps moyen de rétablissement (↓ rapide)."),
 ("OLA / UC", "<b>OLA</b> = accord interne entre équipes · <b>UC</b> (underpinning contract) = contrat avec un fournisseur externe ; ils soutiennent le SLA."),
 ("Priorité", "<b>Impact × urgence</b> ; fixe l'ordre de traitement et les délais cibles."),
 ("Problem", "<b>Cause</b> (ou cause potentielle) d'un ou plusieurs incidents ; on l'analyse pour éviter la récurrence."),
 ("RTO / RPO", "<b>RTO</b> = durée max d'interruption acceptée · <b>RPO</b> = perte de données max acceptée (âge de la dernière sauvegarde)."),
 ("Service Desk", "<b>Point de contact unique</b> entre utilisateurs et IT : enregistre, qualifie, oriente, communique."),
 ("Service Request", "Demande <b>normale et prévue</b> d'un utilisateur (accès, information, matériel) ; ce n'est pas un incident."),
 ("SIPOC", "Suppliers · Inputs · Process · Outputs · Customers : vue d'ensemble d'un processus."),
 ("SLA", "Accord documenté fournisseur ↔ client qui fixe les <b>niveaux de service</b> attendus et leurs indicateurs."),
 ("Supplier Management", "Maîtriser les fournisseurs : contrats, engagements, suivi de performance, dépendances."),
]))


B_G = "B · Examen TravelNow corrigé"
SUJ_B = "<b>Examen TravelNow</b> (session précédente) · Audit des SI – ITIL · 2 h · documents non autorisés"

add("B0", B_G, "Résumé B — l'examen TravelNow en 1 page", f"""
{_ipc()}
{T(["Ex.", "Ce qu'on te donne", "Ce qu'on te demande", "Sujet", "Corrigé"], [
 ["<b>2</b>", "4 pannes identiques, redémarrages, config modifiée en production sans trace", "flux Incident → Problem → Change · étapes · 2 risques · 2 contrôles · 2 preuves", "BS1", "B1-B2"],
 ["<b>3</b>", "Cas TravelNow : objectifs chiffrés, 5 incidents, monitoring, change, test de reprise", "≥ 5 pratiques · 4 observations · rapport (6,5 pts)", "BS2-BS3", "B3-B7"]], [6, 36, 36, 11, 11])}
{RESUME([
 "<b>Incident</b> = rétablir vite. <b>Problem</b> = trouver la cause quand ça revient. <b>Change</b> = modifier avec autorisation, test et rollback.",
 "Un redémarrage n'est pas une solution : c'est un <b>workaround</b>.",
 "Incidents répétés sans Problem Record = écart à la pratique Problem Management.",
 "Ex.3 : 4 blocs de preuves → incidents · monitoring · changement · continuité.",
 "Compare chaque chiffre à son objectif : PEC, résolution, disponibilité, RTO, RPO.",
 "Les constats les plus solides sont ceux qui ont des <b>chiffres incontestables</b>.",
 "Rapport : mission · périmètre · 2 constats complets · actions prioritaires · conclusion."])}
{PIEGES([
 "Ici l'autorisation du change <b>existe</b> : ne pas écrire « non autorisé ».",
 "Change mis en production la veille d'un incident → lien <b>à investiguer</b>, pas prouvé.",
 "Disponibilité annoncée ≥ objectif → impact métier + calcul à vérifier.",
 "Incidents « Haute » : aucun objectif défini → point à vérifier."])}
<p>{REF("BS1", "sujet Ex.2")} {REF("BS2", "sujet Ex.3")} {REF("B1")} {REF("B3")} {REF("B5", "rapport")}</p>
{KEY("TravelNow et NeoMarket ont le MÊME moule : si tu sais refaire l'un, tu sais refaire l'autre.")}
""")

add("BS1", B_G, "Sujet TravelNow — Ex.2 Incident → Problem → Change", f"""
{SUJET(SUJ_B + " · Exercice 2", f'''<p>Une entreprise utilise une <b>application de gestion des commandes</b>. Au cours du mois, la <b>même panne</b> s'est produite <b>4 fois</b>. À chaque fois, le service a été rétabli par un <b>redémarrage</b>. Aucune analyse de la cause n'a été réalisée et aucun <b>Problem Record</b> n'a été créé.</p>
<p>Lors de la dernière panne, un administrateur a <b>modifié directement la configuration du serveur en production</b>. Aucun Change Record, aucune autorisation et aucun test n'ont été enregistrés. Le service fonctionne de nouveau.</p>
{OL(["Représenter le flux attendu <b>Incident → Problem → Change</b>. <b>(1,5 pt)</b>",
 "Indiquer les principales <b>étapes</b> qui auraient dû être réalisées. <b>(1 pt)</b>",
 "Identifier <b>deux risques</b> liés aux insuffisances constatées. <b>(1 pt)</b>",
 "Proposer <b>deux contrôles</b> attendus. <b>(1 pt)</b>",
 "Citer <b>deux preuves</b> que l'auditeur doit rechercher. <b>(0,5 pt)</b>"])}''')}
<p class="sm"><b>Q1 — schéma à compléter au brouillon :</b></p>
{FL([("(1) " + B_, "but : " + B_ + "<br>étapes : " + B_), ("(2) " + B_, "déclencheur : " + B_ + "<br>étapes : " + B_), ("(3) " + B_, "si modification : " + B_ + "<br>étapes : " + B_)])}
{METHODE([
 "Q1 : 3 cases + flèches. Dans chaque case : nom de la pratique + son but en 3 mots + 2-3 étapes. Quel <b>événement</b> fait passer d'une case à l'autre ?",
 "Q2 : suis l'ordre du flux ; 1 verbe par étape (enregistrer, détecter, analyser, définir, évaluer, autoriser, tester, vérifier).",
 "Q3 : un risque = ce qui peut arriver ensuite. Un risque pour « pas de recherche de cause », un risque pour « modification directe ».",
 "Q4 : un contrôle = une règle qui empêche ou détecte. Un contrôle par insuffisance ; dis s'il est préventif ou détectif (C8).",
 "Q5 : une preuve = une trace. Quelle trace montre la <b>répétition</b> ? Laquelle montre la <b>modification</b> ?",
 "Termine par la phrase de prudence : « à confirmer par des preuves suffisantes »."])}
<p>{REF("B1")} {REF("B2")} {REF("C4", "fiche Problem")}</p>
""")

add("BS2", B_G, "Sujet TravelNow — Ex.3 étude de cas (sans réponse)", f"""
{SUJET(SUJ_B + " · Exercice 3", f'''<p>TravelNow exploite une plateforme web qui permet aux clients de <b>rechercher, réserver et payer</b> des billets de transport. Elle est considérée comme un <b>service critique</b>.</p>
<p><b>Objectifs :</b> disponibilité mensuelle <b>99,9 %</b> · prise en charge d'un incident critique ≤ <b>15 min</b> · résolution d'un incident critique ≤ <b>2 h</b> · <b>RTO 2 h</b> · <b>RPO 30 min</b>. En cas de dépassement, un incident critique doit être escaladé vers le responsable d'astreinte.</p>
<p><b>Incidents examinés :</b></p>
{T(["Ticket", "Priorité", "Prise en charge", "Résolution", "Réouvertures", "Réaffectations"], [
 ["INC301", "Critique", "10 min", "1 h 35", "0", "1"], ["INC302", "Critique", "28 min", "3 h 20", "1", "4"], ["INC303", "Haute", "18 min", "2 h 10", "0", "2"],
 ["INC304", "Critique", "32 min", "4 h 00", "1", "5"], ["INC305", "Haute", "14 min", "1 h 45", "0", "1"]], [14, 14, 19, 17, 17, 19])}
<p>L'historique des tickets INC302 et INC304 ne montre aucune escalade vers le responsable d'astreinte.</p>
<p><b>Supervision et disponibilité :</b> dans les 30 min avant une indisponibilité, plusieurs alertes <b>CPU &gt; 90 %</b> ont été émises ; certaines ont été acquittées sans commentaire ni action documentée ; aucune analyse Problem n'a été ouverte.</p>
<p>L'interruption a duré <b>65 min</b>, en période de forte activité. Disponibilité mensuelle calculée : <b>99,91 %</b>.</p>
<p><b>Changement :</b> un changement de configuration a été mis en production <b>la veille d'un incident</b>. Le Change Record existe et l'autorisation est tracée dans l'outil, mais il n'y a <b>ni résultats de tests ni plan de retour arrière</b>.</p>
<p><b>Continuité :</b> lors du dernier test de reprise, le service a été rétabli en <b>3 h 15</b> ; la dernière sauvegarde exploitable datait de <b>1 h 10</b> avant l'arrêt.</p>
<p><b>Travail demandé :</b></p>
{OL(["Identifier au moins <b>cinq pratiques ITIL</b> concernées. <b>(1,5 pt)</b>",
 "Identifier <b>quatre observations</b> ou points d'attention. <b>(2 pts)</b>",
 "Choisir deux observations et rédiger un <b>extrait de rapport d'audit</b> : mission et objectif · périmètre · critère, preuve, constat, risque, recommandation · actions prioritaires · conclusion. <b>(6,5 pts)</b>"])}''')}
<p>Méthode et brouillon : {REF("BS3", "méthode")} · {REF("B3")}</p>
""")

add("BS3", B_G, "Sujet TravelNow — Ex.3 méthode + brouillon à remplir", f"""
{METHODE([
 "Lis les <b>objectifs</b> en premier et recopie-les en haut du brouillon : ce sont tes critères.",
 "Incidents critiques : calcule valeur − objectif pour la PEC et la résolution. Regarde aussi réouvertures, réaffectations, escalade.",
 "Incidents « Haute » : un objectif est-il fixé pour cette priorité ?",
 "Supervision : alerte → action tracée ? Un Problem a-t-il été ouvert ?",
 "Disponibilité : 99,91 % ≥ 99,9 % ? Puis recalcule avec 43 200 min et pense à l'<b>impact métier</b> (forte activité).",
 "Changement : coche ce qui existe (record, autorisation) et ce qui manque (test, rollback). « La veille » prouve-t-il la cause ?",
 "Continuité : compare la reprise au RTO, l'âge de la sauvegarde au RPO.",
 "Q3 : prends les 2 observations aux <b>chiffres incontestables</b> ; cite aussi les points forts."])}
{T(["Incident critique", "PEC − 15 min", "Résolution − 2 h", "Escalade ?", "OK ou écart ?"], [
 ["INC301", B_, B_, B_, B_], ["INC302", B_, B_, B_, B_], ["INC304", B_, B_, B_, B_], ["Ratio", f"{B_} sur 3", f"{B_} sur 3", "", ""]], [22, 18, 22, 18, 20])}
{CALC([("RTO", f"reprise 3 h 15 − RTO 2 h = {B_} → dépassé ? oui / non"),
 ("RPO", f"sauvegarde 1 h 10 − RPO 30 min = {B_} → dépassé ? oui / non"),
 ("Indispo max", f"43 200 × (100 − 99,9) ÷ 100 = {B_} min"),
 ("Dispo réelle", f"(43 200 − 65) ÷ 43 200 × 100 = {B_} %"),
 ("Conclure", "annoncé 99,91 % · calculé ? → cohérent ou « à vérifier » ?")], "Calculs — à remplir")}
{T(["Bloc", "Critère", "Fait", "Confirmé / à vérifier ?"], [
 ["Monitoring", B_, B_, B_], ["Changement", B_, B_, B_], ["Continuité", B_, B_, B_]], [20, 27, 27, 26])}
<p>{REF("B3")} {REF("B4")} {REF("B5", "rapport")} {REF("D6", "calculs")}</p>
""")

add("B1", "B · Examen TravelNow corrigé", "Ex.2 — Q1 flux + Q2 étapes attendues", f"""
<p class="sm muted">Énoncé : application de gestion des commandes · même panne 4 fois dans le mois · rétablie par redémarrage · aucune analyse de cause · aucun Problem Record · un administrateur modifie la config serveur en production · aucun Change Record, autorisation ni test · le service refonctionne.</p>
<div class="q">Q1. Représenter le flux attendu Incident → Problem → Change <span class="pts">1,5 pt</span></div>
{FLOW}
<p class="sm"><b>Phrase-résumé :</b> « Incident Management <b>restaure</b> le service ; Problem Management <b>recherche la cause</b> ; Change Enablement <b>maîtrise la modification</b> nécessaire. »</p>
<div class="q">Q2. Principales étapes qui auraient dû être réalisées <span class="pts">1 pt</span></div>
{OL(["<b>Enregistrer et traiter chaque incident</b> (Incident Management) : ticket, catégorie, priorité, rétablissement, clôture justifiée.",
 "<b>Détecter la récurrence</b> (4 pannes similaires) et <b>créer un Problem Record</b> (Problem Management).",
 "<b>Analyser la cause racine</b>, documenter le workaround (redémarrage) et, si besoin, enregistrer une <b>Known Error</b>.",
 "<b>Définir une solution permanente</b> ; si elle exige une modification → <b>créer une RFC / Change Record</b>.",
 "<b>Évaluer le risque et l'impact</b> du changement, puis <b>obtenir l'autorisation</b> de l'autorité de changement.",
 "<b>Tester</b> la modification (hors production) et <b>préparer un plan de retour arrière</b> ; planifier et informer.",
 "<b>Mettre en œuvre, vérifier</b> après mise en production (revue post-implémentation), <b>mettre à jour la CMDB</b>, clôturer Problem et Change."])}
{H("Écarts observés dans la situation (à citer)")}
{T(["Attendu", "Observé"], [
 ["Problem Record pour incidents récurrents", "Aucun Problem Record malgré 4 pannes similaires"],
 ["Analyse de cause formelle", "Aucune analyse ; seul le redémarrage (workaround) est appliqué"],
 ["Change enregistré, évalué, autorisé, testé", "Modification directe en production sans Change Record, autorisation ni test"],
 ["Vérification après changement", "Seulement « le service fonctionne de nouveau » — non documenté"]], [48, 52])}
""")

add("B2", "B · Examen TravelNow corrigé", "Ex.2 — Q3 risques · Q4 contrôles · Q5 preuves", f"""
<div class="q">Q3. Deux risques liés aux insuffisances <span class="pts">1 pt</span></div>
<div class="ans">{OL(["<b>Réapparition des incidents</b> : sans analyse de cause, la panne peut se reproduire (5e, 6e fois…) avec interruption du service de commandes et impact client.",
 "<b>Changement non maîtrisé en production</b> : modification non autorisée et non testée → nouvelle panne, effets de bord, <b>impossibilité de revenir en arrière</b>, et cause réelle toujours inconnue (on ne sait pas si la modification a corrigé la cause)."])}
<p class="sm"><b>Autres risques acceptés :</b> perte de traçabilité (configuration réelle ≠ CMDB) · non-conformité aux procédures · vulnérabilité de sécurité introduite · dépendance à une personne (administrateur seul).</p></div>
<div class="q">Q4. Deux contrôles attendus <span class="pts">1 pt</span></div>
<div class="ans">{OL(["<b>Création obligatoire d'un Problem Record</b> au-delà d'un seuil de récurrence (ex. ≥ 2-3 incidents similaires), avec <b>analyse de cause documentée</b> et suivi jusqu'à la solution permanente. <i>(contrôle détectif / correctif)</i>",
 "<b>Toute modification de production passe par Change Enablement</b> : Change Record, évaluation du risque, <b>autorisation</b> par l'autorité compétente, <b>tests</b>, plan de rollback, vérification post-implémentation. <i>(contrôle préventif)</i>"])}
<p class="sm"><b>Bonus :</b> restriction des droits d'administration en production (moindre privilège) + journalisation / revue périodique des modifications de configuration ; rapprochement CMDB ↔ configuration réelle.</p></div>
<div class="q">Q5. Deux preuves que l'auditeur doit rechercher <span class="pts">0,5 pt</span></div>
<div class="ans">{UL(["<b>Tickets des 4 incidents</b> (historique, horodatages, solution « redémarrage ») → démontrent la récurrence.",
 "<b>Logs / historique des modifications du serveur</b> (qui, quand, quoi) → démontrent le changement direct sans Change Record.",
 "<i>Autres :</i> Problem Record et rapport d'analyse de cause (ou leur absence) · Change Record / RFC · autorisation · résultats de tests · plan de rollback · preuve de vérification après mise en œuvre · fiche CI dans la CMDB."])}</div>
{BOX("Constat possible (si confirmé)", "Les incidents récurrents affectant l'application de gestion des commandes ont été traités par des redémarrages successifs sans analyse formelle de leur cause, et une modification de configuration a été réalisée en production sans trace de processus de changement (ni Change Record, ni autorisation, ni test).", "g")}
{KEY("Ajoute toujours : « Ce constat ne peut être retenu qu'après confirmation par des preuves suffisantes (logs, historique des tickets). »")}
""")

add("B3", "B · Examen TravelNow corrigé", "Ex.3 TravelNow — lire les données (brouillon)", f"""
<p class="sm"><b>Objectifs :</b> dispo mensuelle 99,9 % · prise en charge (PEC) critique ≤ 15 min · résolution critique ≤ 2 h · RTO 2 h · RPO 30 min.</p>
{H("Tableau d'analyse des incidents")}
{T(["Ticket", "Prio.", "PEC", "Résol.", "Réouv.", "Réaff.", "Verdict"], [
 ["INC301", "Critique", "10 min OK", "1 h 35 OK", "0", "1", "<b>Conforme</b>"],
 ["INC302", "Critique", "<span class='ko'>28 min KO</span> (+13)", "<span class='ko'>3 h 20 KO</span> (+1 h 20)", "<b>1</b>", "<b>4</b>", "<b>Écart</b> + pas d'escalade"],
 ["INC303", "Haute", "18 min", "2 h 10", "0", "2", "Pas d'objectif « Haute » → à vérifier"],
 ["INC304", "Critique", "<span class='ko'>32 min KO</span> (+17)", "<span class='ko'>4 h 00 KO</span> (+2 h)", "<b>1</b>", "<b>5</b>", "<b>Écart</b> + pas d'escalade"],
 ["INC305", "Haute", "14 min", "1 h 45", "0", "1", "RAS"]], [13, 12, 18, 21, 9, 9, 18])}
<p class="sm"><b>Ratio à écrire :</b> <b>2 incidents critiques sur 3</b> (INC302, INC304) dépassent <u>à la fois</u> la PEC et la résolution ; ce sont aussi les 2 seuls rouverts et les plus réaffectés (4 et 5) ; <b>aucune trace d'escalade</b> vers l'astreinte.</p>
{H("Les autres blocs")}
{T(["Bloc", "Fait", "Comparaison", "Nature"], [
 ["Monitoring", "Plusieurs alertes CPU > 90 % dans les 30 min avant l'arrêt ; certaines acquittées sans commentaire ni action ; aucun Problem", "Alerte significative = action tracée attendue", "<b>Constat</b> (traçabilité)"],
 ["Disponibilité", "Interruption 65 min en forte activité ; dispo 99,91 %", "99,91 ≥ 99,9 → objectif <b>respecté</b>", "Point d'attention (impact métier)"],
 ["Calcul (bonus)", "99,9 % → max 43,2 min/mois (30 j) ou 44,6 min (31 j)", "65 min → ≈ <b>99,85 %</b> si mesure 24/7", "Cohérence du calcul <b>à vérifier</b>"],
 ["Changement", "Change Record OK · autorisation OK · <b>pas de test</b> · <b>pas de rollback</b> · mis en prod la veille d'un incident", "Test + rollback attendus (service critique)", "<b>Constat</b> partiel ; lien causal <u>à investiguer</u>"],
 ["Continuité", "Reprise <b>3 h 15</b> · sauvegarde exploitable <b>1 h 10</b> avant l'arrêt", "RTO 2 h KO (+1 h 15) · RPO 30 min KO (+40 min)", "<b>Constat confirmé</b>"]], [15, 37, 28, 20])}
{KEY("Les 2 constats les plus solides pour Q3 : (1) incidents critiques / escalade (2) continuité RTO-RPO (chiffres incontestables).")}
""")

add("B4", "B · Examen TravelNow corrigé", "Ex.3 — Q1 pratiques ITIL · Q2 observations", f"""
<div class="q">Q1. Au moins cinq pratiques ITIL concernées <span class="pts">1,5 pt</span> <span class="sm muted">— cite la pratique + l'élément du cas</span></div>
{T(["Pratique ITIL", "Élément du cas qui la justifie"], [
 ["<b>Incident Management</b>", "INC301-305 : délais de PEC et de résolution, réouvertures, réaffectations"],
 ["<b>Service Desk</b>", "Prise en charge, routage (4-5 réaffectations), escalade vers l'astreinte absente"],
 ["<b>Service Level Management</b>", "Objectifs 99,9 % / 15 min / 2 h à comparer aux résultats"],
 ["<b>Monitoring and Event Management</b>", "Alertes CPU > 90 % acquittées sans commentaire ni action"],
 ["<b>Capacity and Performance Mgmt</b>", "Saturation CPU en période de forte activité"],
 ["<b>Problem Management</b>", "Aucune analyse Problem après alertes répétées et interruption"],
 ["<b>Availability Management</b>", "Interruption de 65 min, disponibilité 99,91 %"],
 ["<b>Change Enablement</b>", "Change sans résultats de test ni plan de retour arrière"],
 ["<b>Service Continuity Management</b>", "Test de reprise : 3 h 15 / 1 h 10 vs RTO 2 h / RPO 30 min"]], [40, 60])}
<div class="q">Q2. Quatre observations / points d'attention <span class="pts">2 pts</span></div>
{OL(["<b>Incidents critiques hors délais sans escalade</b> — INC302 (PEC 28 min, résolution 3 h 20) et INC304 (32 min, 4 h 00) dépassent les objectifs de 15 min et 2 h ; aucune trace d'escalade vers le responsable d'astreinte ; tous deux rouverts et réaffectés 4 et 5 fois.",
 "<b>Alertes de capacité non traitées</b> — plusieurs alertes CPU > 90 % dans les 30 min précédant l'indisponibilité, certaines acquittées sans commentaire ni action documentée, aucune analyse Problem ouverte.",
 "<b>Disponibilité conforme mais impact métier élevé</b> — 99,91 % ≥ 99,9 %, mais l'interruption de 65 min est survenue en période de forte activité ; un SLA respecté ne suffit pas à conclure que le service est maîtrisé (et le mode de calcul est à vérifier : 65 min ≈ 99,85 % sur un mois 24/7).",
 "<b>Changement insuffisamment maîtrisé</b> — Change Record et autorisation présents, mais aucun résultat de test ni plan de retour arrière ; mis en production la veille d'un autre incident (lien à investiguer).",
 "<b>Objectifs de continuité non atteints</b> — test de reprise : 3 h 15 > RTO 2 h ; dernière sauvegarde exploitable 1 h 10 > RPO 30 min."])}
<p class="xs muted">Il en faut 4 : donne les 5 (la 5e couvre une éventuelle erreur). Point secondaire possible : INC303 (Haute) sans objectif défini → vérifier le SLA des incidents « Haute ».</p>
""")

add("B5", "B · Examen TravelNow corrigé", "Ex.3 Q3 — extrait de rapport (1/3) cadrage", f"""
<p class="sm muted">Q3 <span class="pts">6,5 pts</span> — Choisir 2 observations : <b>(1) Incidents critiques / escalade</b> et <b>(2) Continuité RTO/RPO</b> (preuves chiffrées, aucun lien causal à supposer).</p>
<div class="box"><div class="bt">Rapport d'audit — Gestion opérationnelle de la plateforme TravelNow (extrait)</div>
<p><b>1. Mission et objectif.</b></p>
{UL(["À la demande de la direction, une mission d'audit ciblée a été réalisée sur la plateforme web de TravelNow, qui permet aux clients de rechercher, réserver et payer des billets de transport et qui est considérée comme un <b>service critique</b>.",
 "L'objectif est d'<b>évaluer si la gestion opérationnelle du service — incidents, supervision et capacité, changements et continuité — permet de respecter les objectifs de service définis</b> :<br>disponibilité 99,9 % · prise en charge des incidents critiques en 15 min · résolution en 2 h · RTO 2 h · RPO 30 min.",
 "… et de maîtriser les risques d'interruption."])}
<p><b>2. Périmètre.</b></p>
{UL(["<b>Incident Management / Service Desk</b> : échantillon de 5 incidents (INC301 à INC305), délais, réouvertures, réaffectations, escalade ;",
 "<b>Monitoring, Capacity & Performance, Availability</b> : alertes et interruption de 65 min ;",
 "<b>Change Enablement</b> (gestion des changements) : changement de configuration mis en production la veille d'un incident ;",
 "<b>Service Continuity Management</b> : dernier test de reprise ;",
 "<b>Service Level Management</b> : respect des objectifs mensuels."])}
<p><b>Critères :</b> objectifs de service ci-dessus · procédure d'escalade des incidents critiques vers le responsable d'astreinte · procédure de gestion des changements · plan de continuité ; ITIL comme référentiel de bonnes pratiques.</p>
<p><b>Méthodologie :</b> analyse des tickets et de leurs historiques (horodatages, escalades), des journaux de supervision, du Change Record et du rapport du dernier test de reprise ; rapprochement des preuves avec les critères.</p></div>
{H("Points forts relevés (montre l'objectivité — bonus)")}
{UL(["Objectifs de service et de continuité <b>formalisés et mesurables</b> ;",
 "Incidents <b>enregistrés et horodatés</b> dans un outil (INC301 et INC305 traités dans les délais) ;",
 "Change Record <b>existant</b> avec <b>autorisation tracée</b> dans l'outil ; test de reprise <b>effectivement réalisé</b>."])}
""")

add("B6", "B · Examen TravelNow corrigé", "Ex.3 Q3 — extrait de rapport (2/3) constats", f"""
{PR("Observation retenue n°1 — Prise en charge et escalade des incidents critiques", [
 ("Critère", "Un incident critique doit être pris en charge en 15 min maximum et résolu en 2 h maximum ; en cas de dépassement, il doit être escaladé vers le responsable d'astreinte."),
 ("Preuves", "INC302 : PEC 28 min, résolution 3 h 20, 1 réouverture, 4 réaffectations.<br>INC304 : PEC 32 min, résolution 4 h 00, 1 réouverture, 5 réaffectations.<br>Aucune trace d'escalade dans leur historique.<br>INC301 (10 min / 1 h 35) respecte les objectifs."),
 ("Constat d'audit", "<u>Sur les trois incidents critiques de l'échantillon, deux (INC302 et INC304) ont dépassé à la fois le délai de prise en charge de 15 minutes et le délai de résolution de 2 heures, sans qu'aucune trace d'escalade vers le responsable d'astreinte n'apparaisse dans leur historique.</u> <i>(Non-conformité majeure : service critique.)</i>"),
 ("Risques", "Mobilisation tardive des équipes compétentes<br>· prolongation de l'indisponibilité de la réservation et du paiement<br>· perte de chiffre d'affaires et insatisfaction client<br>· non-respect des engagements de service · résolutions instables (réouvertures)."),
 ("Reco R1", "Mettre en place un <b>contrôle automatique du délai de prise en charge</b> des incidents critiques avec <b>escalade automatique</b> vers l'astreinte au-delà de 15 min<br>· revoir les règles de routage pour réduire les réaffectations<br>· réaliser une <b>revue mensuelle</b> des incidents critiques hors objectifs et des réouvertures.")])}
{PR("Observation retenue n°2 — Respect des objectifs de continuité", [
 ("Critère", "Le plan de continuité fixe un RTO (durée max de coupure) de 2 h et un RPO (perte de données max) de 30 min pour la plateforme."),
 ("Preuves", "Rapport du dernier test de reprise : service rétabli en 3 h 15 ; dernière sauvegarde exploitable datant de 1 h 10 avant l'arrêt."),
 ("Constat d'audit", "<u>Le dernier test de reprise n'a permis de respecter ni le RTO (3 h 15 au lieu de 2 h, soit 1 h 15 de dépassement) ni le RPO (1 h 10 de données potentiellement perdues au lieu de 30 min maximum).</u> <i>(Non-conformité majeure.)</i>"),
 ("Risques", "Indisponibilité prolongée après un sinistre<br>· perte de réservations et de paiements supérieure au niveau accepté<br>· impact financier, juridique et d'image."),
 ("Reco R2", "Analyser les causes des écarts (durée de restauration, fréquence des sauvegardes)<br>· <b>augmenter la fréquence des sauvegardes</b> (≤ 30 min) ou mettre en place une réplication<br>· mettre à jour les procédures de reprise<br>· <b>retester</b> selon une périodicité définie et suivre les résultats jusqu'à conformité.")])}
""")

add("B7", "B · Examen TravelNow corrigé", "Ex.3 Q3 — extrait de rapport (3/3) actions + conclusion", f"""
{H("Actions prioritaires")}
{T(["Action", "Priorité", "Responsable", "Échéance"], [
 ["Escalade automatique des incidents critiques au-delà de 15 min", "Haute", "Incident Manager / Service Desk Manager", "Court terme (1 mois)"],
 ["Revue mensuelle des incidents critiques hors SLA, réouverts et réaffectés", "Haute", "Service Manager", "Mensuel"],
 ["Analyse des écarts RTO/RPO, ajustement sauvegardes / réplication", "Critique", "Responsable continuité / DSI", "Court terme"],
 ["Nouveau test de reprise, puis tests périodiques", "Haute", "Responsable continuité", "≤ 3 mois puis périodique"],
 ["Règles de traitement des alertes (commentaire + action obligatoires) et ouverture d'un Problem pour les alertes récurrentes", "Haute", "Équipe monitoring / Problem Manager", "Court terme"],
 ["Tests et plan de retour arrière obligatoires pour tout changement du service critique ; analyse du lien avec l'incident du lendemain", "Haute", "Change Manager", "Court terme"]], [48, 11, 24, 17])}
{PR("Conclusion générale (à recopier en 4 phrases)", [
 ("Cadre existant", "Les éléments examinés montrent que TravelNow dispose d'un cadre de gestion du service (objectifs formalisés, outil de tickets, Change Record, test de reprise réalisé)."),
 ("Niveau de maîtrise", "Toutefois, <b>le niveau de maîtrise du service reste insuffisant</b> au regard de sa criticité : deux incidents critiques sur trois ont dépassé les objectifs de prise en charge et de résolution sans escalade tracée, et le dernier test de reprise n'a respecté ni le RTO ni le RPO."),
 ("Conséquence", "Ces écarts exposent la plateforme à des interruptions prolongées et à des pertes de données supérieures au niveau accepté."),
 ("Priorités", "<b>La mise en œuvre prioritaire</b> des recommandations relatives à l'escalade des incidents critiques et à la continuité, complétée par un traitement tracé des alertes et un renforcement des tests de changement, permettra d'améliorer la maîtrise du service. <b>Un suivi formalisé du plan d'action</b> est recommandé."),
 ("Réserve", "<i>Certains éléments — notamment le lien entre le changement et l'incident du lendemain, et le mode de calcul de la disponibilité — nécessitent des vérifications complémentaires avant d'être qualifiés de constats.</i>")])}
{KEY("Barème probable Q3 : mission+objectif · périmètre · 2 × (constat factuel + risque + recommandation) · actions prioritaires · conclusion. N'oublie aucun titre.")}
""")

# ------------------------------------------------------------------ C méthode + fiches
add("C0", "C · Méthode & fiches pratiques", "Résumé C — la méthode d'auditeur en 1 page", f"""
{_obs_constat()}
{RESUME([
 "Un constat répond à 3 questions : qu'est-ce qui était <b>attendu</b> ? qu'est-ce qui a été <b>observé</b> ? quel est l'<b>écart</b> ?",
 "Un bon constat est <b>factuel, précis, vérifiable, pertinent</b> ; il donne un ratio « x sur n ».",
 "4 classements : NC majeure · NC mineure · observation (non confirmée) · opportunité d'amélioration.",
 "Une recommandation répond au <b>risque</b>, agit sur la <b>cause</b>, est réaliste et priorisée.",
 "Chaque fiche pratique (C3-C9) a les mêmes lignes : rôle · auditer · preuves · risques · contrôle · reco.",
 "Un test d'audit = objectif · population/échantillon · procédure · critère · preuve (C10).",
 "Croise toujours <b>au moins 2 sources</b> de preuves avant de conclure."])}
{CALC([("Formule", "taux d'écart = éléments en écart ÷ éléments testés × 100"),
 ("Remplacer", "exemple X3 : 6 changements sans lien CI sur 25 testés → 6 ÷ 25 × 100"),
 ("Calculer", "= 0,24 × 100 = <b>24 %</b>"),
 ("Conclure", "« Sur l'échantillon de 25 changements examinés, 6 (24 %) ne sont liés à aucun CI. »")], "Calcul — ratio « x sur n » et taux d'un échantillon")}
{CALC([("Formule", "écart = valeur observée − objectif"),
 ("Remplacer", "TravelNow INC302 : PEC 28 min − 15 min · résolution 3 h 20 − 2 h"),
 ("Calculer", "= <b>+13 min</b> · = <b>+1 h 20</b> (28 ÷ 15 ≈ 1,9 fois l'objectif)"),
 ("Conclure", "écart positif → objectif dépassé → à écrire dans le constat avec le chiffre")], "Calcul — écart d'un délai par rapport au SLA")}
<p>{REF("C1", "chaîne")} {REF("C2", "squelette")} {REF("C10", "test")} {REF("C8", "banques")}</p>
{KEY("Phrase type : « Sur l'échantillon de n [objets] examinés, x [écart], contrairement à [critère]. »")}
""")

add("C1", "C · Méthode & fiches pratiques", "La chaîne de raisonnement d'audit + phrases modèles", f"""
{CHAIN([("Critère", "ce qui est attendu"), ("Preuve", "élément objectif examiné"), ("Observation", "fait identifié"), ("Constat", "écart confirmé"), ("Risque", "conséquence possible"), ("Recomm.", "action proposée"), ("Plan", "qui · priorité · quand")])}
{H("Un constat répond à 3 questions")}
<p>(1) Qu'est-ce qui était <b>attendu</b> ? (SLA, procédure, bonne pratique) (2) Qu'est-ce qui a été <b>observé</b> ? (faits, preuves) (3) Quel est l'<b>écart</b> ?<br>Qualités : <b>factuel · précis · vérifiable · pertinent</b>. Jamais de jugement sur les personnes.</p>
{H("Phrases modèles (copier-adapter)")}
{T(["Élément", "Formule"], [
 ["Constat", "« Sur l'échantillon de <b>n</b> [tickets/changements] examinés, <b>x</b> ne comportent aucune trace de [contrôle], contrairement à [critère]. »"],
 ["Constat chiffré", "« Le [test/indicateur] montre [valeur] pour un objectif de [valeur], soit un dépassement de [écart]. »"],
 ["Prudence", "« Les éléments disponibles ne permettent pas, à ce stade, de confirmer… ; une vérification de [preuve] est nécessaire. »"],
 ["Risque", "« Cette situation expose l'organisation à [retard / interruption / perte de données / perte de traçabilité / non-conformité]. »"],
 ["Recommandation", "« Formaliser et appliquer [règle/contrôle] … et mettre en place un suivi périodique de son respect. »"],
 ["Conclusion", "« L'audit met en évidence… Ces insuffisances… La mise en œuvre prioritaire de… permettra… Un suivi formalisé du plan d'action devra être réalisé. »"]], [18, 82])}
{H("Classer un résultat")}
{T(["Type", "Quand"], [
 ["Non-conformité majeure", "Écart important, service critique, action prioritaire (ex. RTO/RPO non atteints)"],
 ["Non-conformité mineure", "Écart limité mais à corriger (ex. 1 ticket sans catégorie)"],
 ["Observation", "Point d'attention / risque potentiel <b>non encore confirmé</b>"],
 ["Opportunité d'amélioration", "Pratique correcte mais améliorable (ex. automatiser l'escalade)"]], [30, 70])}
{H("Recommandation valable = ")}
<p>répond au <b>risque</b> · agit sur la <b>cause / le contrôle</b> manquant · <b>réaliste</b> · <b>priorisée</b>. <b>À éviter :</b> « Il faut mieux gérer les incidents. » <b>Correct :</b> « Formaliser des règles d'escalade pour les incidents critiques et suivre leur respect mensuellement. »</p>
""")

add("C2", "C · Méthode & fiches pratiques", "Squelette de rapport d'audit complet (à remplir)", f"""
{T(["#", "Rubrique", "Contenu attendu (1-3 phrases)"], [
 ["0", "<b>Synthèse exécutive</b>", "Mission + périmètre en 1 phrase · n constats principaux · risques · actions prioritaires"],
 ["1", "<b>Contexte</b>", "Organisation, service, criticité, pourquoi l'audit (incidents, plaintes, alertes)"],
 ["2", "<b>Objectif</b>", "« Évaluer si [pratiques] permettent de [respecter objectifs / maîtriser risques]. »"],
 ["3", "<b>Périmètre</b>", "Pratiques ITIL + service + période + échantillon (n tickets, n changes, test de reprise)"],
 ["4", "<b>Critères / références</b>", "SLA, procédures internes (escalade, changements), PCA/PRA, ITIL (bonnes pratiques), ISO 20000"],
 ["5", "<b>Méthodologie</b>", "Analyse documentaire, échantillonnage de tickets, analyse des logs/alertes, entretiens, tests de contrôle"],
 ["6", "<b>Constats</b>", "Pour chacun : Critère · Preuves · Constat · Classification"],
 ["7", "<b>Risques</b>", "2-4 par constat (interruption, retard, perte de données, traçabilité, conformité, image)"],
 ["8", "<b>Recommandations</b>", "R1…Rn, une par constat minimum, liée au risque"],
 ["9", "<b>Plan d'action</b>", "Action · Priorité · Responsable · Échéance"],
 ["10", "<b>Conclusion</b>", "Niveau de maîtrise (satisfaisant / partiel / insuffisant) + priorités + suivi"]], [5, 22, 73])}
{H("Responsables types pour le plan d'action")}
<p class="sm">Service Desk Manager · Incident Manager · Problem Manager · Change Manager (CAB) · Service Level Manager / Service Manager · Équipe Infrastructure / Monitoring · Responsable Continuité (PCA/PRA) · Configuration Manager (CMDB) · RSSI · DSI.</p>
{H("Échéances types")}
<p class="sm"><b>Immédiat / court terme</b> (≤ 1-3 mois) : critique / haute · <b>Moyen terme</b> (3-6 mois) : moyenne · <b>Périodique / mensuel</b> : revues, tests.</p>
{H("Méthodes de collecte des preuves (techniques d'audit)")}
{T(["Technique", "Exemple"], [
 ["Observation", "Regarder le Service Desk traiter un appel"],
 ["Entretien", "Interroger l'Incident Manager sur l'escalade"],
 ["Analyse documentaire", "Procédures, SLA, PCA, Change Records, tickets"],
 ["Analyse des traces", "Logs, historiques de tickets, alertes de supervision"],
 ["Test de contrôle", "Échantillon de 20 tickets : priorité cohérente ? escalade faite ?"]], [28, 72])}
{KEY("Toujours croiser au moins 2 sources de preuves avant de conclure.")}
""")

add("C3", "C · Méthode & fiches pratiques", "Fiches : Service Desk · Incident Management", f"""
{PR("SERVICE DESK — point de contact unique utilisateurs ↔ IT", [
 ("Rôle", "Capter incidents et demandes, enregistrer, classer, prioriser, diagnostic initial, résolution niveau 1, escalade, communication, suivi jusqu'à clôture. Canaux : téléphone, portail, chat, e-mail, physique. Organisation : locale, centralisée, virtuelle, Follow-the-Sun."),
 ("Auditer", "Traçabilité des tickets · respect des procédures d'escalade · qualité des infos · délais et priorités · communication · fiabilité des indicateurs · contrôle de la clôture"),
 ("Preuves", "Tickets, historiques, procédures, tableaux de bord, rapports de performance, journaux d'escalade"),
 ("Risques", "Incidents non enregistrés (ex. signalés par e-mail) · mauvais routage · perte de traçabilité"),
 ("Contrôle", "Enregistrement obligatoire de tout signalement dans l'outil ; règles de routage ; contrôle de clôture"),
 ("Reco type", "Centraliser l'enregistrement de tous les incidents dans l'outil de tickets")])}
{PR("INCIDENT MANAGEMENT — restaurer le service au plus vite", [
 ("Définition", "Incident = interruption non planifiée ou réduction de la qualité d'un service. Priorité = <b>restaurer</b>, pas trouver la cause."),
 ("Étapes", "Détection/enregistrement → catégorisation → priorisation (<b>impact × urgence</b>) → diagnostic → escalade (fonctionnelle/hiérarchique) → résolution → clôture (après validation). Incident majeur : mobilisation, coordination, escalade, communication fréquente, revue après incident."),
 ("Auditer", "Enregistrement systématique · qualité des infos · cohérence catégorie/priorité · escalade · délais PEC/résolution · traçabilité des actions · communication · justification de la clôture · réouvertures / réaffectations"),
 ("Preuves", "Tickets, horodatages, historiques d'escalade, procédures, rapports d'incidents majeurs, tableaux de bord"),
 ("Risques", "Priorité sous-estimée → escalade tardive · prolongation de l'indisponibilité · non-respect SLA · mauvaise allocation des ressources · clôture prématurée"),
 ("Contrôle", "Matrice de priorisation impact × urgence · seuils d'escalade · contrôle des délais · validation utilisateur avant clôture · revue des tickets rouverts"),
 ("Reco type", "Formaliser et appliquer des règles de priorisation et d'escalade basées sur l'impact et l'urgence ; automatiser l'escalade au-delà du seuil")])}
""")

add("C4", "C · Méthode & fiches pratiques", "Fiches : Problem Management · Service Request", f"""
{PR("PROBLEM MANAGEMENT — comprendre et traiter les causes", [
 ("Définitions", "<b>Problem</b> = cause (ou cause potentielle) d'un ou plusieurs incidents. <b>Known Error</b> = problème analysé mais pas encore résolu. <b>Workaround</b> = solution temporaire qui réduit/supprime l'impact."),
 ("3 phases", "<b>Identification</b> (enregistrer) → <b>Problem Control</b> (analyser, causes, workarounds) → <b>Error Control</b> (known errors, solutions permanentes). Sources : incidents récurrents, tendances, incident majeur, Service Desk, équipes techniques, fournisseurs. Priorisé selon le <b>risque</b> (impact × probabilité)."),
 ("Auditer", "Identification des incidents répétitifs · enregistrement formel · qualité de l'analyse des causes · priorisation · workarounds documentés · known errors · suivi des solutions · <b>lien avec Change Enablement</b> · réévaluation des problèmes non résolus"),
 ("Preuves", "Historique des incidents, Problem Records, rapports d'analyse de cause (RCA), workarounds, liste des Known Errors, RFC, comptes rendus de revue"),
 ("Risques", "Récurrence des incidents · coûts répétés · cause jamais corrigée · workaround permanent fragile"),
 ("Contrôle", "Seuil de récurrence déclenchant un Problem · RCA documentée · revue périodique des problèmes ouverts"),
 ("Reco type", "S'assurer que les incidents récurrents font l'objet d'une analyse Problem et que la solution passe par Change Enablement")])}
{PR("SERVICE REQUEST MANAGEMENT — demandes normales et prévues", [
 ("Définition", "Demande initiée par un utilisateur pour déclencher une action <b>prévue</b> (accès, info, matériel, logiciel approuvé, rapport, réclamation). ≠ Incident (interruption non planifiée)."),
 ("Exemple", "Incident : « Je n'arrive plus à accéder à ma messagerie. » · Request : « Je souhaite un accès à une nouvelle application. »"),
 ("Traitement", "Workflows connus et standardisés · <b>autorisation</b> pour certaines demandes · délais définis · automatisation des demandes répétitives"),
 ("Auditer", "Enregistrement · distinction demande/incident · respect des workflows · <b>autorisations</b> · délais · traçabilité · justification de la clôture · usage de l'automatisation"),
 ("Preuves", "Tickets de demande, historique des validations, catalogue de services, workflows, horodatages, rapports"),
 ("Risques", "Accès accordé sans validation (droits excessifs, fraude) · demande traitée comme incident (mauvaise priorisation)"),
 ("Contrôle", "Approbation du responsable/propriétaire avant octroi · moindre privilège · revue périodique des accès"),
 ("Reco type", "Imposer une validation tracée avant tout octroi d'accès et réaliser une revue périodique des droits")])}
""")

add("C5", "C · Méthode & fiches pratiques", "Fiches : Change Enablement · Configuration", f"""
{PR("CHANGE ENABLEMENT — changer, oui, mais de manière maîtrisée", [
 ("Définition", "Changement = ajout, modification ou suppression de tout élément pouvant affecter un service. Objectif : maximiser les changements réussis, évaluer les risques, autoriser, planifier, limiter les perturbations."),
 ("3 types", "<b>Standard</b> : faible risque, connu, documenté, <b>préautorisé</b>, répétitif. <b>Normal</b> : doit être évalué, autorisé, planifié (contrôle adapté au risque). <b>Emergency</b> : urgent (incident majeur, faille sécurité), processus accéléré, mais évaluation/test/autorisation <b>autant que possible</b> + traçabilité a posteriori."),
 ("Traitement", "RFC → évaluation risque/impact → autorisation (autorité selon risque, CAB) → planification/coordination → tests → plan de retour arrière → mise en œuvre → vérification / revue post-implémentation (PIR) → MAJ CMDB"),
 ("Auditer", "Enregistrement · évaluation du risque · classification · autorisation · planification · <b>tests</b> · communication · <b>rollback</b> · traçabilité des urgences · vérification après mise en œuvre"),
 ("Preuves", "RFC / Change Records, évaluations des risques, validations, calendrier des changements, plans et résultats de tests, plan de rollback, journaux d'exécution, PIR"),
 ("Risques", "Défaillance introduite en production · indisponibilité · impossibilité de revenir en arrière · faille de sécurité · changements non tracés"),
 ("Contrôle", "Aucun changement de production sans Change Record autorisé, testé, avec rollback ; contrôle des droits d'administration"),
 ("Piège", "Changement un vendredi 18 h / urgent sans test → risque accru · « accord par e-mail » = preuve partielle, insuffisante seule")])}
{PR("SERVICE CONFIGURATION MANAGEMENT — savoir ce qui compose le service", [
 ("Définitions", "<b>CI</b> = tout composant à gérer pour fournir un service (serveur, application, réseau, doc, fournisseur, service). <b>CMDB</b> = base des enregistrements de CI et de leurs relations. <b>CMS</b> = système global (outils, données, informations)."),
 ("Infos d'un CI", "Identifiant, type, version, statut, localisation, responsable, <b>relations</b> (hébergé sur, dépend de, connecté via)"),
 ("Utilité", "Analyser l'impact d'un incident · évaluer le risque d'un changement · identifier les composants affectés · analyse des causes"),
 ("Auditer", "Existence des CI · exactitude · <b>mise à jour après changement</b> · cohérence des relations · traçabilité · droits de modification · concordance CMDB ↔ réel · vérification périodique"),
 ("Preuves", "Export CMDB, fiches CI, inventaire, historique, RFC liées, outil de découverte, comparaison avec la config réelle"),
 ("Clé", "<b>CMDB déclarée ≠ CMDB fiable</b> (ex. CMDB : Ubuntu 22.04 / réel : 24.04 ; change non lié au CI)")])}
""")

add("C6", "C · Méthode & fiches pratiques", "Fiches : Monitoring & Event · Service Level", f"""
{PR("MONITORING AND EVENT MANAGEMENT — détecter les changements d'état significatifs", [
 ("Distinction", "<b>Monitoring</b> = observation continue. <b>Event</b> = changement d'état significatif (CPU 95 %). <b>Incident</b> = dégradation/interruption réelle (Moodle lent ou indisponible)."),
 ("3 types d'events", "<b>Informational</b> (normal, enregistré ; disque 60 %) · <b>Warning</b> (seuil approché, action préventive ; 85 %) · <b>Exception</b> (seuil dépassé, action requise, peut ouvrir un incident ; 98 %)"),
 ("Suite possible", "Poursuivre la surveillance · alerte · <b>Incident</b> · <b>Problem</b> potentiel (alertes répétées) · <b>Change</b>"),
 ("Auditer", "CI critiques supervisés · seuils définis et pertinents · classification · alertes significatives <b>réellement prises en compte</b> · traçabilité des actions · lien event→incident/problem/change · revue des événements récurrents"),
 ("Preuves", "Logs, historique des alertes, tableaux de bord de supervision, tickets associés"),
 ("Écart typique", "« Alertes acquittées sans commentaire ni action documentée » → gestion réactive, interruption non anticipée"),
 ("Reco type", "Définir des règles de traitement et d'escalade des alertes (commentaire et action obligatoires) ; ouvrir un Problem pour les alertes récurrentes")])}
{PR("SERVICE LEVEL MANAGEMENT — des attentes aux objectifs mesurables", [
 ("Définition", "Définir et gérer des niveaux de service adaptés ; transformer les attentes en objectifs mesurables ; suivre les écarts. Indicateurs : disponibilité, temps de réponse, délai de PEC, délai de résolution."),
 ("Suivi", "Comparer régulièrement objectif ↔ résultat ; si écart → rechercher les causes → action d'amélioration. Ex. SLA résolution ≤ 2 h, moyenne observée 3 h 15 → analyser avant de corriger."),
 ("Auditer", "Objectifs définis et mesurables · indicateurs cohérents avec les besoins · <b>données de mesure fiables</b> · écarts analysés · actions suivies"),
 ("Preuves", "SLA, tableaux de bord, rapports de performance, tickets, comptes rendus de revue de service, enquêtes de satisfaction"),
 ("Clés", "<b>SLA respecté ≠ service satisfaisant</b> (99,95 % mais lenteurs signalées) · <b>SLA non respecté ≠ non-conformité automatique</b> (vérifier SLA applicable, exclusions, horodatages, contexte)")])}
""")

add("C7", "C · Méthode & fiches pratiques", "Fiches : Availability · Capacity & Performance", f"""
{PR("AVAILABILITY MANAGEMENT — disponible au niveau convenu, quand c'est nécessaire", [
 ("Définition", "Garantir la disponibilité convenue ; tient compte de la <b>fréquence</b>, de la <b>durée</b> des interruptions et de la <b>rapidité de rétablissement</b>."),
 ("Indicateurs", "<b>MTBF</b> (Mean Time Between Failures) : temps moyen entre deux pannes — plus élevé = plus fiable. <b>MTRS</b> (Mean Time to Restore Service) : temps moyen de rétablissement — plus faible = mieux. Calculs : voir D6."),
 ("Impact réel", "Analyser : moment de l'interruption, durée, fonctions affectées, nb d'utilisateurs, impact métier. Ex. 99,8 % mensuel mais panne de 45 min le dernier jour des inscriptions = impact très fort."),
 ("Auditer", "Objectifs définis · mesure fiable des indisponibilités · analyse des interruptions significatives · suivi MTBF/MTRS · actions contre les interruptions récurrentes"),
 ("Preuves", "Rapports de disponibilité, logs, outils de monitoring, tickets d'incident, rapports de panne"),
 ("Reco type", "Mesurer la disponibilité sur les plages critiques (pics d'activité) et analyser chaque interruption significative")])}
{PR("CAPACITY AND PERFORMANCE MANAGEMENT — assez de ressources, maintenant et demain", [
 ("Définitions", "<b>Capacity</b> = ressources disponibles / charge supportable. <b>Performance</b> = fonctionnement observé (temps de réponse, débit, CPU, mémoire, réseau)."),
 ("Objectifs", "Performances adaptées · anticiper la demande · éviter la saturation · adapter les ressources"),
 ("Suivi", "CPU, mémoire, stockage, réseau, temps de réponse, nb d'utilisateurs/transactions ; <b>tendances historiques</b> → prévision et plan de capacité"),
 ("Exemple", "Moodle : 45 % mémoire en temps normal, 95 % pendant les examens + lenteurs + plaintes → capacité insuffisante / pic non anticipé"),
 ("Auditer", "Suivi des indicateurs · seuils et détection de saturation · analyse des tendances, <b>anticipation des pics</b> · actions engagées en cas de dégradation"),
 ("Preuves", "Tableaux de bord, historiques CPU/mémoire/réseau, rapports de capacité, alertes, tickets, plans d'évolution"),
 ("Reco type", "Établir un plan de capacité intégrant les périodes de pointe, avec seuils d'alerte et actions préventives tracées")])}
""")

add("C8", "C · Méthode & fiches pratiques", "Fiche : Continuité · Banque risques / contrôles / preuves", f"""
{PR("SERVICE CONTINUITY MANAGEMENT — reprendre après une interruption majeure", [
 ("Définition", "Maintenir ou rétablir un service à un niveau acceptable après une interruption majeure ou une crise (pas les incidents courants)."),
 ("Notions", "<b>BIA</b> = analyse d'impact (activités critiques, dépendances, conséquences). <b>RTO</b> = durée max acceptable avant reprise. <b>RPO</b> = perte de données max acceptable, exprimée en temps. PCA / PRA."),
 ("Vérifier", "<b>Reprise réelle ≤ RTO ?</b> · <b>Âge de la dernière sauvegarde exploitable ≤ RPO ?</b> · test récent ? (test datant de 18 mois / 3 ans = non maîtrisé)"),
 ("Auditer", "Services critiques identifiés · BIA + RTO/RPO · procédures documentées · sauvegardes et secours · <b>tests réguliers</b> · mise à jour après changements importants"),
 ("Preuves", "BIA, PCA/PRA, résultats des tests de reprise, journaux de sauvegarde, comptes rendus d'exercices, procédures d'urgence"),
 ("Clé", "« L'existence du plan ne suffit pas : il doit être réaliste, testé et actualisé. »")])}
{H("Banque générique — Risques")}
<div class="c2">{UL(["Retard de rétablissement", "Prolongation de l'indisponibilité", "Impact métier / clients / chiffre d'affaires", "Non-respect des SLA", "Récurrence des incidents", "Perte de traçabilité", "Perte / corruption de données", "Changement échoué sans retour arrière", "Faille de sécurité", "Accès non autorisés", "Décisions fondées sur des données fausses (CMDB)", "Atteinte à l'image", "Non-conformité réglementaire"])}</div>
<p>Suite : {REF("C8B", "banques contrôles + preuves")}</p>
""")

add("C8B", "C · Méthode & fiches pratiques", "Banques contrôles / preuves (suite)", f"""
{H("Banque générique — Contrôles")}
{PR("CONTRÔLES — P = préventif · D = détectif · C = correctif", [
 ("P · avant", "Matrice de priorisation · approbation avant changement/accès · tests · rollback · seuils d'alerte · moindre privilège · MFA"),
 ("D · pendant", "Supervision · alertes de délai SLA · revue des tickets rouverts/réaffectés · rapprochement CMDB ↔ réel · revue des accès · logs"),
 ("C · après", "Escalade · workaround · restauration de sauvegarde · rollback · blocage de compte · plan d'action")])}
{H("Banque générique — Preuves")}
{T(["Domaine", "Preuves à demander"], [
 ["Incidents", "Tickets + horodatages + historiques"],
 ["Règles", "Procédures / politiques · SLA"],
 ["Problem", "Problem Records + RCA (analyse de cause racine)"],
 ["Change", "Change Records / RFC + autorisations + tests + rollback + PIR (revue après mise en prod)"],
 ["Configuration", "CMDB / fiches CI"],
 ["Supervision", "Logs / alertes / tableaux de bord · rapports de disponibilité / capacité"],
 ["Continuité", "BIA, PCA/PRA, résultats de tests de reprise, journaux de sauvegarde"],
 ["Autres", "Comptes rendus de revue · entretiens · enquêtes de satisfaction"]], [22, 78])}
{KEY("Gabarit : 1 risque → 1 contrôle (P, D ou C) → 1 preuve qui montre que le contrôle fonctionne.")}
""")

# =================================================================== C9-C10 nouvelles fiches
add("C9", "C · Méthode & fiches pratiques", "Fiches : Information Security · Supplier Management", f"""
{PR("INFORMATION SECURITY MANAGEMENT — protéger l'information (confidentialité, intégrité, disponibilité)", [
 ("Rôle", "Politiques de sécurité, gestion des accès et des identités, <b>moindre privilège</b>, <b>séparation des tâches</b>, journalisation, gestion des vulnérabilités, réponse aux incidents de sécurité."),
 ("Accès privilégiés", "Comptes administrateur, accès aux bases de production : <b>double validation</b> (manager + propriétaire), durée limitée, comptes nominatifs, traçabilité des actions, <b>revue périodique</b> (ex. trimestrielle)."),
 ("Auditer", "Validations avant octroi · droits accordés = droits approuvés · comptes orphelins (départs) · comptes génériques · revues d'accès réalisées · journaux des actions privilégiées"),
 ("Preuves", "Tickets de demande d'accès et leurs approbations · extraction des comptes et droits de l'annuaire / BDD · liste RH des départs · rapports de revue d'accès · journaux"),
 ("Risques", "Accès non autorisé, fraude, fuite ou altération de données, non-conformité (loi 09-08)"),
 ("Reco type", "Bloquer l'octroi sans approbations tracées ; revue trimestrielle des privilèges ; processus de départ RH → IT")])}
{PR("SUPPLIER MANAGEMENT — maîtriser les fournisseurs et leurs engagements", [
 ("Rôle", "Sélectionner, contractualiser, suivre la performance et la relation avec les fournisseurs ; aligner leurs engagements (contrats de sous-traitance, UC) sur les SLA promis aux clients. Dimension <b>Partners and Suppliers</b>."),
 ("Auditer", "Contrat existant et à jour · <b>responsabilités définies</b> (RACI) · niveaux de service mesurables (dispo, support, délais) · pénalités · revues de performance · plan de sortie / réversibilité · dépendance à un seul fournisseur"),
 ("Preuves", "Contrat et SLA fournisseur · rapports de performance · comptes rendus de revues de service · registre des fournisseurs critiques · incidents liés au fournisseur"),
 ("Risques", "Engagements client non tenus à cause d'un tiers · responsabilités floues lors d'un incident · dépendance (lock-in) · coûts non maîtrisés"),
 ("Reco type", "Formaliser un SLA fournisseur cohérent avec le SLA client ; revues de service trimestrielles ; plan de réversibilité")])}
{KEY("Ex.1 Cloud (examen 2026-27) : dimension Partners and Suppliers · preuve = contrat / SLA fournisseur.")}
""")

add("C10", "C · Méthode & fiches pratiques", "Concevoir un test d'audit (question « proposer un test »)", f"""
<p class="sm"><b>Structure attendue (5 lignes) :</b> <b>objectif</b> · <b>population</b> et <b>échantillon</b> · <b>procédure</b> (quoi comparer à quoi) · <b>critère</b> de réussite · <b>preuve</b> conservée. Un bon test compare deux sources indépendantes.</p>
{T(["Objet du test", "Population · échantillon", "Procédure (comparer…)", "Critère"], [
 ["<b>CMDB / changes</b>", "Changes clôturés 3 mois · 20-25", "Change → CI lié et attributs mis à jour après la date de mise en prod ; CI → production (console, outil de découverte)", "0 écart sur CI critiques ; taux d'écart"],
 ["<b>Changes</b>", "Changes en production sur la période · 20", "Change Record ↔ autorisation, test, rollback, PIR ; journaux de déploiement ↔ Change Records (changes non enregistrés ?)", "100 % autorisés ; tests et rollback pour les normaux"],
 ["<b>Accès privilégiés</b>", "Comptes admin actifs · 100 % (souvent peu nombreux)", "Compte ↔ demande approuvée (2 validations) ; comptes ↔ liste RH des départs", "Aucun compte sans approbation ni compte orphelin"],
 ["<b>Incidents</b>", "Incidents critiques du trimestre · 20", "Horodatages ↔ SLA (PEC, résolution) ; priorité ↔ matrice impact × urgence ; escalade tracée si dépassement", "Taux de respect ; priorités cohérentes"],
 ["<b>Alertes</b>", "Alertes Warning/Exception du mois · 30", "Alerte ↔ commentaire / action / ticket ; alertes répétées ↔ Problem", "Toute alerte significative a une action tracée"],
 ["<b>Sauvegardes / PRA</b>", "Journaux de sauvegarde · 1 mois ; dernier test de reprise", "Fréquence ↔ RPO ; durée de restauration testée ↔ RTO ; date du dernier test", "RPO/RTO atteints ; test &lt; 12 mois"],
 ["<b>Disponibilité</b>", "Rapport mensuel + tickets d'interruption", "Recalculer la dispo à partir des interruptions ; vérifier plages et exclusions", "Écart de calcul expliqué"]], [16, 22, 42, 20])}
{H("Techniques à nommer")}
<p class="sm"><b>Inspection</b> de documents · <b>observation</b> · <b>entretien</b> · <b>rapprochement</b> (deux sources) · <b>réexécution</b> (refaire le calcul ou le contrôle) · <b>échantillonnage</b> (aléatoire ou ciblé sur le critique).</p>
{KEY("Phrase type : « Sélectionner un échantillon de [n] [objets] sur [période] et vérifier, pour chacun, que [attribut] correspond à [source indépendante] ; tout écart sera documenté et quantifié. »")}
""")

# ------------------------------------------------------------------ D cours
add("D0", "D · Cours condensé", "Résumé D — le cours + les calculs clés", f"""
{FL([("Audit D1-D2", "risque · contrôle · preuve · constat · rapport"), ("ITIL D3-D5", "valeur · 4 dimensions · 7 principes · SVS · SVC"), ("Calculs D6", "dispo · MTBF/MTRS · RTO/RPO · délais"), ("Outils D7", "SIPOC · BPMN · GLPI")], dark=(2,), per_row=4)}
{RESUME([
 "Audit = démarche <b>structurée, indépendante, objective</b> → assurance raisonnable + améliorations.",
 "3 phases : planifier → réaliser (preuves, tests) → rapporter (+ suivre les recommandations).",
 "ITIL = bonnes pratiques ; valeur <b>co-créée</b> ; output ≠ outcome ; utility + warranty.",
 "Dispo = (temps convenu − arrêt) ÷ temps convenu × 100 ; un mois de 30 j = <b>43 200 min</b>."])}
{_dispo_bar()}
{CALC([("Formule", "dispo = (43 200 − arrêt) ÷ 43 200 × 100"),
 ("Remplacer", "TravelNow : arrêt 65 min → (43 200 − 65) ÷ 43 200 × 100"),
 ("Calculer", "65 ÷ 43 200 = 0,150 % → 100 − 0,150 = <b>99,85 %</b>"),
 ("Conclure", "annoncé 99,91 % ≠ 99,85 % calculé → « mode de calcul à vérifier » ; et 65 min &gt; 43,2 min tolérées")], "Calcul 1 — disponibilité réelle")}
<p>Suite : {REF("D0B", "RTO / RPO · MTRS / MTBF")}</p>
""")

add("D0B", "D · Cours condensé", "Résumé D — calculs RTO / RPO · MTRS (suite)", f"""
<p class="sm"><b>RTO</b> = durée max de coupure acceptée · <b>RPO</b> = perte de données max acceptée (âge de la dernière sauvegarde) · <b>MTRS</b> = temps moyen pour rétablir · <b>MTBF</b> = temps moyen entre pannes.</p>
{_rto()}
{CALC([("Règle", "réel ≤ objectif → OK · réel &gt; objectif → écart"),
 ("RTO", "reprise 3 h 15 − RTO 2 h = <b>+1 h 15</b> → RTO non atteint"),
 ("RPO", "sauvegarde 1 h 10 − RPO 30 min = <b>+40 min</b> → RPO non atteint"),
 ("Conclure", "constat confirmé : ni le RTO ni le RPO (chiffres du test de reprise)")], "Calcul 2 — RTO / RPO (TravelNow)")}
{CALC([("MTRS", "temps total d'indisponibilité ÷ nombre d'interruptions (↓ = mieux)"),
 ("Exemple", "résolutions critiques TravelNow : 1 h 35 + 3 h 20 + 4 h 00 = 535 min ÷ 3"),
 ("Résultat", "≈ 178 min ≈ <b>2 h 58</b> en moyenne, pour un objectif de 2 h"),
 ("MTBF", "temps de fonctionnement ÷ nombre de pannes (↑ = mieux) · cours : ≈ 4 semaines")], "Calcul 3 — moyennes MTRS / MTBF")}
<p>{REF("D6", "tous les seuils")} {REF("D1", "audit")} {REF("D3", "ITIL")}</p>
""")

add("D1", "D · Cours condensé", "Audit des SI : définitions et concepts", f"""
{BOX("Définition", "Démarche <b>structurée, indépendante et objective</b> d'évaluation du SI : maîtrise des risques, existence et efficacité des contrôles, conformité aux exigences, fiabilité et performance des processus et services IT. <b>Finalité : assurance raisonnable + axes d'amélioration.</b>")}
<p class="sm"><b>Vision globale :</b> gouvernance et organisation · processus et procédures · infrastructures et applications · services IT · pratiques des utilisateurs · mécanismes de contrôle. Logique de maîtrise des risques et d'amélioration continue.</p>
{H("Objectifs")}
<p class="sm">Identifier et évaluer les risques · évaluer l'efficacité des contrôles · vérifier la conformité · évaluer fiabilité, disponibilité, performance · proposer des recommandations.</p>
{H("Types d'audit")}
{T(["Type", "Porte sur"], [["Organisationnel", "Gouvernance, responsabilités, procédures"], ["Technique", "Infrastructures, composants techniques"], ["Applicatif", "Applications, traitements, données, contrôles associés"], ["Conformité", "Exigences légales, réglementaires, normatives, internes"]], [26, 74])}
{H("4 concepts clés")}
{T(["Concept", "Définition"], [
 ["<b>Risque</b>", "Possibilité qu'un événement affecte l'atteinte des objectifs du SI ou la qualité d'un service ; évalué par <b>probabilité × impact</b>. Gestion des risques = identifier/évaluer ; audit = vérifier que les contrôles les maîtrisent."],
 ["<b>Contrôle</b>", "Mesure qui réduit/maîtrise un risque. <b>Préventif</b> (empêcher), <b>détectif</b> (identifier vite), <b>correctif</b> (corriger). Ex. accès : MFA (P) · surveillance des connexions suspectes (D) · blocage du compte + réinitialisation (C). L'auditeur vérifie <b>existence, pertinence, efficacité</b>."],
 ["<b>Preuve</b>", "Objective et vérifiable : documents, logs, observations, entretiens, résultats de tests. Doit être <b>suffisante et pertinente</b>."],
 ["<b>Conformité</b>", "Respect des exigences : normes/référentiels, réglementations, politiques internes, contrats / niveaux de service. On compare observé ↔ attendu → écarts."]], [17, 83])}
{H("Référentiels")}
<p class="sm"><b>COBIT</b> : gouvernance et contrôle du SI · <b>ISO/IEC 27001</b> : sécurité de l'information · <b>ISO/IEC 20000</b> : management des services IT · <b>ITIL</b> : bonnes pratiques de gestion des services IT.</p>
""")

add("D2", "D · Cours condensé", "Processus d'audit · constats · rapport", f"""
{H("3 phases")}
{T(["Phase", "Contenu"], [
 ["<b>Planification</b>", "Définir objectifs et périmètre · analyser les documents · identifier les risques prioritaires · préparer le plan d'audit"],
 ["<b>Réalisation</b>", "Collecter informations et preuves · observer · entretiens · analyser documents et enregistrements · <b>tester l'efficacité des contrôles</b>"],
 ["<b>Rapport</b>", "Présenter constats, écarts, risques, recommandations, priorités d'action"]], [20, 80])}
{UL(["<b>Techniques :</b> observation · entretien · analyse documentaire · analyse des traces et données · tests de contrôle (combinées pour <b>croiser les preuves</b>).",
 "<b>Tests</b> sur : application des procédures, autorisations, fiabilité des enregistrements, mécanismes de contrôle, traçabilité → comparer contrôle prévu ↔ fonctionnement réel.",
 "<b>Analyse des résultats</b> : identifier écarts, évaluer impact, criticité, prioriser."])}
<p class="sm"><b>Cycle complet :</b> planifier → réaliser → rapporter → <b>suivre les recommandations</b> → réévaluer (amélioration continue).</p>
{H("Constat d'audit")}
<p class="sm">Situation observée appuyée par des preuves ; met en évidence un <b>écart attendu ↔ observé</b>. Qualités : <b>factuel, précis, vérifiable, pertinent</b>.</p>
{BOX("Exemple du cours (audit organisationnel)", "<b>Attendu :</b> tous les incidents enregistrés dans l'outil. <b>Observé / Preuve :</b> plusieurs incidents critiques signalés par e-mail absents de l'historique des tickets. <b>Constat :</b> les incidents critiques ne sont pas systématiquement enregistrés dans l'outil de support. <b>Risque :</b> perte de traçabilité, suivi incomplet, délais non mesurables. <b>Recommandation :</b> centraliser l'enregistrement de tous les incidents dans l'outil.", "g")}
{H("Structure d'un rapport")}
<p class="sm">Introduction et contexte · objectifs et périmètre · méthodologie · constats et résultats · risques associés · recommandations · conclusion et plan d'action. <i>(Rapports réels : + synthèse/résumé, <b>points forts</b>, domaines d'amélioration, opinion, réponse de la direction avec responsable et délai — cf. EXEMPLE RNCan.)</i></p>
{H("Rapport professionnel = ")}
<p class="sm"><b>factuel · objectif · précis · traçable · concis · orienté action</b>. <b>À éviter :</b> « Le service informatique travaille mal. » <b>Correct :</b> « Sur l'échantillon examiné, 4 incidents critiques sur 10 ne comportent aucune trace d'escalade conformément à la procédure X. »</p>
{H("Cour des comptes (exemple réel)")}
<p class="sm">Domaines : gouvernance & organisation · projets & applications · opérations & continuité · sécurité. Recommandations : clarifier rôles et responsabilités, améliorer planification et suivi de la performance, définir les niveaux de service, renforcer continuité, qualité des données et gestion des risques SI.</p>
""")

add("D3", "D · Cours condensé", "ITIL : concepts clés", f"""
{UL(["<b>ITIL</b> = cadre de <b>bonnes pratiques</b> de gestion des services IT (ITSM) : concevoir, fournir, améliorer des services de qualité ; co-création de valeur ; compatible Agile, DevOps, Lean.",
 "<b>ITIL 4</b> : valeur, 4 dimensions, principes, SVS (système de valeur), pratiques, amélioration continue.",
 "<b>ITIL V5</b> = évolution (pas rupture) : produits et services numériques, Product and Service Lifecycle Model, expérience, durabilité, résilience, IA et automatisation."])}
{T(["Concept", "Définition"], [
 ["<b>Service</b>", "Moyen de permettre la co-création de valeur en facilitant les résultats souhaités par le client, <b>sans qu'il gère certains coûts et risques</b>."],
 ["<b>Service Management</b>", "Ensemble de capacités organisationnelles spécialisées pour créer de la valeur sous forme de services (pratiques, processus, personnes, ressources)."],
 ["<b>Valeur</b>", "Bénéfices, utilité, importance <b>perçus</b> par les parties prenantes : subjective, liée aux résultats, évolutive."],
 ["<b>Co-création</b>", "La valeur naît de l'interaction fournisseur ↔ consommateur (collaboration, objectifs partagés, feedback). Ex. plateforme pédagogique améliorée grâce aux retours enseignants/étudiants."],
 ["<b>Service Relationship</b>", "Collaboration fournisseur ↔ consommateur. Rôles : <b>Service Provider</b> ; consommateur = <b>Customer</b> (définit les exigences, responsable des résultats), <b>User</b> (utilise), <b>Sponsor</b> (finance). Composantes : <b>Service Provision</b> + <b>Service Consumption</b> + <b>Service Relationship Management</b>."],
 ["<b>Output / Outcome</b>", "<b>Output</b> = résultat produit par une activité (incident résolu, connexion rétablie). <b>Outcome</b> = résultat obtenu par la partie prenante (l'utilisateur reprend son activité). ITIL privilégie l'<b>outcome</b>."],
 ["<b>Coûts / risques</b>", "Coûts évités ou supportés ; risques réduits/transférés ou introduits. Valeur si effets positifs > coûts + risques."],
 ["<b>Utility / Warranty</b>", "<b>Utility</b> « fit for purpose » = ce que fait le service (répond au besoin). <b>Warranty</b> « fit for use » = comment il fonctionne : <b>disponibilité, capacité, continuité, sécurité</b>. Les deux sont nécessaires."]], [21, 79])}
{BOX("Exercice type (messagerie)", "Service : messagerie professionnelle · Output : service rétabli · Outcome : les employés reprennent leurs échanges · Risque si non enregistré : absence de traçabilité, suivi et analyse impossibles.", "g")}
{BOX("Exemple Maroc Telecom", "Panne Internet + téléphone : signalement → ticket → délai annoncé 48 h → rétabli en 2 jours → rappel de vérification. <b>Si rétabli en 3 jours</b> → écart entre engagement annoncé (48 h) et délai réel : non-respect du niveau de service communiqué.", "d")}
""")

add("D4", "D · Cours condensé", "4 dimensions · PESTLE · 7 principes directeurs", f"""
{H("Les 4 dimensions (vision holistique, interdépendantes)")}
{T(["Dimension", "Contient"], [
 ["<b>Organizations and People</b>", "Structure, rôles et responsabilités, compétences, culture, leadership, communication"],
 ["<b>Information and Technology</b>", "Données, applications, bases, infrastructures, réseaux, outils de supervision/automatisation, sécurité, Cloud/IA/IoT"],
 ["<b>Partners and Suppliers</b>", "Fournisseurs, contrats, répartition des rôles, externalisation, suivi de performance, dépendance aux tiers"],
 ["<b>Value Streams and Processes</b>", "Processus, workflows, procédures, contrôles, chaînes de valeur, coordination"]], [32, 68])}
{H("PESTLE — facteurs externes")}
<p class="sm"><b>P</b>olitical (politiques publiques, hébergement local) · <b>E</b>conomic (budget, tarifs cloud) · <b>S</b>ocial (usages, accès smartphone) · <b>T</b>echnological (IA, cloud, obsolescence) · <b>L</b>egal (protection des données, contrats) · <b>E</b>nvironmental (énergie, durabilité).</p>
{H("7 principes directeurs (à considérer ensemble)")}
{T(["Principe", "Idée clé"], [
 ["1. <b>Focus on value</b>", "Toute activité doit contribuer à la valeur — « en quoi cette activité crée-t-elle de la valeur ? »"],
 ["2. <b>Start where you are</b>", "Analyser l'existant, garder ce qui marche, ne pas repartir de zéro sans justification"],
 ["3. <b>Progress iteratively with feedback</b>", "Petites étapes, résultats rapides, feedback, ajuster"],
 ["4. <b>Collaborate and promote visibility</b>", "Impliquer les bonnes parties prenantes, partager l'info, éviter les silos"],
 ["5. <b>Think and work holistically</b>", "Le système dans son ensemble, dépendances, impacts amont/aval, 4 dimensions"],
 ["6. <b>Keep it simple and practical</b>", "Minimum d'étapes, supprimer ce qui n'apporte rien — « faire moins, mais mieux »"],
 ["7. <b>Optimize and automate</b>", "Simplifier/optimiser <b>avant</b> d'automatiser — « ne pas automatiser un mauvais processus »"]], [37, 63])}
{BOX("Mini-cas université (corrigé du cours)", "<b>Dimensions :</b> O&P (enseignants peu consultés) · I&T (lenteurs mobile) · P&S (proposition du fournisseur) · VS&P (support, organisation des améliorations). <b>Principes :</b> Focus on value, Start where you are (fonctionnalités satisfaisantes → ne pas tout remplacer), Progress iteratively, Collaborate, Optimize <i>avant</i> automate. <b>SVC :</b> Engage, Improve, Design & Transition, Plan. <b>1re étape CI Model :</b> « What is the vision? »", "g")}
""")

add("D5", "D · Cours condensé", "SVS · gouvernance · Service Value Chain · pratiques", f"""
{H("Service Value System (SVS) — 5 composantes")}
<p class="sm"><b>Guiding Principles · Governance · Service Value Chain · Practices · Continual Improvement</b> → coordonnés pour transformer la <b>demande / opportunité</b> en <b>valeur</b>.</p>
{H("Gouvernance = système par lequel l'organisation est dirigée et contrôlée")}
<p class="sm">Alignement avec les objectifs, politiques et responsabilités, supervision de la performance et de la conformité. 3 activités : <b>Evaluate</b> (évaluer) · <b>Direct</b> (orienter, prioriser) · <b>Monitor</b> (surveiller).</p>
{H("Service Value Chain — 6 activités (modèle opérationnel central)")}
{T(["Activité", "Rôle en une ligne"], [
 ["<b>Plan</b>", "Vision commune : où l'on est, où l'on va, priorités"],
 ["<b>Improve</b>", "Amélioration continue des produits, services, pratiques"],
 ["<b>Engage</b>", "Comprendre besoins des parties prenantes, communiquer, relation"],
 ["<b>Design and Transition</b>", "Concevoir et préparer les services nouveaux/modifiés (qualité, coût, délai)"],
 ["<b>Obtain / Build</b>", "Obtenir ou construire les composants au bon moment, au bon endroit"],
 ["<b>Deliver and Support</b>", "Fournir le service et le supporter au quotidien (incidents, demandes)"]], [28, 72])}
{H("Modèle d'amélioration continue (7 étapes)")}
{OL(["What is the vision? — Quelle est la vision ?", "Where are we now? — Où en sommes-nous ?", "Where do we want to be? — Où voulons-nous aller ?", "How do we get there? — Comment y parvenir ?", "Take action — Agir", "Did we get there? — Avons-nous atteint l'objectif ?", "How do we keep the momentum going? — Maintenir la dynamique"])}
{H("34 pratiques ITIL 4")}
<p class="sm"><b>14 General Management</b> · <b>17 Service Management</b> · <b>3 Technical Management</b>. Pratique = ensemble de ressources organisationnelles pour réaliser un travail.</p>
<p class="sm"><b>Les 11 à enjeux d'audit (cours) :</b> Service Desk · Incident · Problem · Service Request · Change Enablement · Service Configuration · Monitoring & Event · Service Level · Availability · Capacity & Performance · Service Continuity → fiches C3-C8.</p>
""")

add("D6", "D · Cours condensé", "Calculs et seuils (à vérifier dans l'énoncé)", f"""
{H("Disponibilité")}
<div class="box"><b>Disponibilité (%) = (temps de service convenu − temps d'indisponibilité) ÷ temps de service convenu × 100</b></div>
{T(["Objectif", "Indispo. max / mois 30 j (43 200 min)", "Mois 31 j (44 640 min)", "Par semaine"], [
 ["99 %", "432 min = 7 h 12", "446 min = 7 h 26", "1 h 41"],
 ["99,5 %", "216 min = 3 h 36", "223 min = 3 h 43", "50 min"],
 ["<b>99,9 %</b>", "<b>43,2 min</b>", "<b>44,6 min</b>", "10 min"],
 ["99,95 %", "21,6 min", "22,3 min", "5 min"],
 ["99,99 %", "4,3 min", "4,5 min", "1 min"]], [16, 34, 26, 24])}
{T(["Cas", "Indispo.", "Dispo. calculée 24/7 (30 j)", "Dispo. annoncée", "Lecture d'auditeur"], [
 ["TravelNow", "65 min", "≈ 99,85 %", "99,91 %", "Écart de calcul <b>à vérifier</b> (plages, exclusions)"],
 ["Série 2 ERP", "55 min", "≈ 99,87 %", "99,93 %", "Idem"],
 ["Cours (inscriptions)", "45 min", "≈ 99,90 %", "99,8 %", "Impact métier fort malgré %"]], [20, 13, 23, 17, 27])}
<p class="xs muted">Formule de vérification : 65 ÷ 43 200 = 0,150 % → 100 − 0,150 = 99,85 %. Ne pas affirmer une erreur : « le mode de calcul (période, plages horaires, exclusions) doit être vérifié ».</p>
{H("MTBF · MTRS")}
<p class="sm"><b>MTBF</b> = temps de fonctionnement total ÷ nombre de pannes (↑ = fiable). <b>MTRS</b> = temps total d'indisponibilité ÷ nombre d'interruptions (↓ = rapide). Ex. du cours : 4 semaines entre pannes, 2 h pour rétablir → MTBF ≈ 4 semaines, MTRS = 2 h.</p>
{H("RTO / RPO — comparer")}
{T(["Cas", "Reprise réelle vs RTO", "Dernière sauvegarde vs RPO", "Conclusion"], [
 ["TravelNow", "3 h 15 vs 2 h → <b>+1 h 15</b>", "1 h 10 vs 30 min → <b>+40 min</b>", "Ni RTO ni RPO"],
 ["AssurPlus", "3 h 40 vs 2 h → +1 h 40", "1 h 10 vs 30 min → +40 min", "Ni RTO ni RPO ; test préc. 18 mois"],
 ["Série 2 ERP", "3 h 10 vs 2 h → +1 h 10", "1 h 20 vs 30 min → +50 min", "Ni RTO ni RPO"]], [17, 30, 32, 21])}
{H("Délais d'incidents")}
<p class="sm">Écart = valeur − objectif. Ex. PEC 28 min vs 15 → +13 min (×1,9) · résolution 4 h vs 2 h → +2 h (×2). Toujours écrire un <b>ratio</b> : « x incidents critiques sur n ».</p>
""")

add("D7", "D · Cours condensé", "SIPOC · BPMN · I→P→C · GLPI", f"""
{H("SIPOC — vision globale d'un processus")}
<p class="sm"><b>S</b>uppliers (fournisseurs des entrées) · <b>I</b>nputs (entrées) · <b>P</b>rocess (étapes) · <b>O</b>utputs (résultats) · <b>C</b>ustomers (destinataires).</p>
{PR("SIPOC — gestion d'un incident (exemple du cours)", [
 ("S · Suppliers", "Utilisateur · Outil de monitoring · Service Desk · Équipe technique"),
 ("I · Inputs", "Signalement · alerte technique · infos complémentaires · données techniques"),
 ("P · Process", "Enregistrer → Classifier → Prioriser → Affecter → Diagnostiquer → Résoudre → Clôturer"),
 ("O · Outputs", "Service rétabli · ticket documenté · historique des actions · infos de résolution"),
 ("C · Customers", "Utilisateur · responsable du service · équipe métier · Service Desk")])}
<p class="xs">Lecture audit : repérer acteurs, entrées à vérifier, résultats attendus, <b>points de contrôle</b>.</p>
{H("BPMN — déroulement détaillé")}
<p class="sm"><b>Événement</b> (début/fin) · <b>Activité/Task</b> · <b>Gateway</b> (décision) · <b>Sequence Flow</b> (ordre) · <b>Pool/Lane</b> (acteurs). <b>SIPOC = comprendre le périmètre ; BPMN = comprendre le fonctionnement.</b></p>
{H("Lire un processus avec le regard de l'auditeur")}
<p class="sm">Activités critiques · responsabilités et <b>séparation des rôles</b> · décisions à valider · contrôles prévus · preuves générées · étapes contournables · ruptures de traçabilité. Ex. <b>Clôture</b> : risque = clôture sans rétablissement réel ; contrôle = validation avant clôture ; preuves = solution, historique, validation utilisateur, horodatage.</p>
{H("Outils ITSM")}
<p class="sm"><b>GLPI</b> (open source : incidents, demandes, problèmes, changements, SLA, actifs, CMDB) · <b>ServiceNow</b> (ITSM complet, workflows, CMDB, automatisation) · <b>Jira Service Management</b> · <b>Freshservice</b>.</p>
{PR("GLPI", [
 ("Modules (1)", "<b>Assets</b> (inventaire) · <b>Assistance</b> (tickets, problèmes, changements, plannings, stats) · <b>Management</b> (fournisseurs, contrats, budgets, documents)"),
 ("Modules (2)", "<b>Tools</b> (projets, base de connaissances, rapports) · <b>Administration/Setup</b> (utilisateurs, profils, règles, notifications, SLA)"),
 ("Statuts d'un ticket", "<b>New</b> → <b>Processing (assigned / planned)</b> → <b>Pending</b> → <b>Solved</b> (solution proposée) → <b>Closed</b> (solution validée). Type : Incident ou Request.")])}
<p class="sm"><b>Traces d'un ticket = preuves :</b> date/heure de création · type · impact/urgence/priorité · demandeur · groupe/technicien affecté · historique des statuts · suivis/tâches · solution · dates de résolution et clôture · CI associé.</p>
<p class="sm"><i>Une trace GLPI doit être analysée et corroborée avant de devenir une conclusion.</i></p>
""")

# ------------------------------------------------------------------ E corrigés TD
E_G = "E · Corrigés des TD"
SUJ_E = "<b>TD</b> · Audit des SI – ITIL · énoncés résumés d'après les TD · sans documents"

add("E0", E_G, "Résumé E — les TD corrigés en 1 page", f"""
{T(["TD", "Thème", "Sujet", "Corrigé"], [
 ["TD1 Ex.1", "Audit du Service Desk d'une université : objectif, périmètre, risques, preuves, tests", "ES1", "E1"],
 ["TD1 Ex.2", "Classer 5 situations : incident, demande ou problème + priorité", "ES1", "E1"],
 ["TD1 Ex.3-4", "Change d'un nouveau serveur · CMDB obsolète", "ES1", "E1"],
 ["Série 2 Ex.1-2", "Rédiger un ticket Incident · un ticket Service Request", "ES2", "E2"],
 ["Série 2 Ex.3", "SIPOC facturation · Incident → Problem → Change", "ES2", "E3 · B1"],
 ["Série 2 Ex.4", "ERP : disponibilité, alertes, RTO / RPO", "ES3", "E3"],
 ["TD2 · Ex.5", "Échantillon de 20 tickets · trame de rapport LogiDistrib", "ES3", "E4"]], [16, 58, 12, 14])}
{FL([("Classer", "incident · demande · problème · change"), ("Prioriser", "impact × urgence"), ("Tracer", "ticket complet, horodaté"), ("Contrôler", "risque → contrôle → preuve")], dark=(1,), per_row=4)}
{RESUME([
 "<b>Incident</b> = interruption non planifiée. <b>Service Request</b> = demande normale et prévue. <b>Problem</b> = cause d'incidents répétés.",
 "Un ticket complet contient : type, titre, description, catégorie, impact/urgence/priorité, affectation, suivi, solution, statuts.",
 "Une demande d'accès demande des <b>validations</b> (manager + propriétaire) et le <b>moindre privilège</b>.",
 "Un change sans résultats de test ni rollback n'est <b>pas maîtrisé</b>, même avec un accord par e-mail.",
 "CMDB déclarée ≠ CMDB fiable : comparer la fiche CI à la réalité.",
 "« SLA non respecté » ne suffit pas : vérifier SLA applicable, horodatages, suspensions."])}
{PIEGES([
 "Un champ « ? » n'est ni une anomalie ni une absence de lien : c'est une <b>limite de la preuve</b>.",
 "Un accord par e-mail = preuve <b>partielle</b>, pas une autorisation complète.",
 "Un taux de disponibilité correct ne dit rien sur le <b>moment</b> de la panne."])}
<p>{REF("ES1", "sujets TD1")} {REF("ES2", "Série 2")} {REF("ES3", "Série 2 + TD2")} {REF("E1")}</p>
""")

add("ES1", E_G, "Sujets TD1 — Ex.1 à Ex.4 (sans réponse)", f"""
{SUJET(SUJ_E + " · TD1", f'''<p><b>Ex.1 — Université.</b> Le Service Desk d'une université traite les tickets liés à <b>Moodle</b>, à la <b>messagerie</b> et au <b>Wi-Fi</b>. La direction demande un audit.</p>
<p>Définir : l'<b>objectif</b> de l'audit, le <b>périmètre</b>, les <b>pratiques ITIL</b> concernées, les <b>risques</b>, les <b>preuves</b> à collecter et <b>4 tests</b> d'audit.</p>
<p><b>Ex.2 — Classification.</b> Pour chaque situation : pratique ITIL, priorité, justification.</p>
{OL(["S1 : un enseignant ne peut plus accéder à Moodle.", "S2 : un utilisateur demande un nouvel accès.", "S3 : le site est indisponible pendant les inscriptions ; des centaines d'utilisateurs sont touchés.", "S4 : la même panne de base de données s'est produite 3 fois en 2 semaines.", "S5 : un utilisateur demande l'installation d'un logiciel déjà approuvé."])}
<p>Pour S3 : donner un risque, un contrôle attendu et des preuves.</p>
<p><b>Ex.3 — Nouveau serveur.</b> Un nouveau serveur de la plateforme est mis en place un <b>week-end</b>.</p>
<p>Des tests sont annoncés mais <b>aucun résultat</b> n'est fourni ; il n'y a <b>pas de plan de retour arrière</b> ; l'accord a été donné <b>par e-mail</b>. Quel type de changement ? Quels risques ? Quels contrôles attendus ? Le changement est-il maîtrisé ?</p>
<p><b>Ex.4 — CMDB.</b> La CMDB indique <b>Ubuntu 22.04</b> pour le serveur Moodle ; la version réelle est <b>24.04</b> ; le changement n'est pas lié au CI.</p>
<p>Quel écart ? Quels risques ? Quel contrôle ? Quelles preuves ? Décrire les relations entre Moodle-APP, SRV-MOODLE-01, DB-MOODLE-01, SW-CORE-01 et FW-CAMPUS-01.</p>''')}
{METHODE([
 "Ex.1 : objectif = « évaluer si [pratiques] permettent [résultat attendu] ». Un test = « vérifier sur un échantillon que… ».",
 "Ex.2 : question 1 → y a-t-il une <b>interruption</b> ? Non = demande. Question 2 → cela <b>se répète</b> ? Oui = problème. Puis impact (combien de personnes ?) × urgence.",
 "Ex.3 : le change est-il routinier et préautorisé ? urgent ? sinon… Coche ce qui manque : résultats de tests, rollback, autorisation formelle.",
 "Ex.4 : compare « déclaré » et « réel ». Pour les relations : hébergé sur · dépend de · connecté via · protégé par."])}
<p>{REF("E1")} {REF("C3", "fiches")} {REF("C5", "change / CMDB")}</p>
""")

add("ES2", E_G, "Sujets Série 2 — Ex.1 à Ex.3 (sans réponse)", f"""
{SUJET(SUJ_E + " · Série 2", f'''<p><b>Ex.1 — Ticket Incident.</b> À <b>8 h 20</b>, à l'entrepôt, environ <b>35 opérateurs</b> ne peuvent plus valider les sorties de stock dans l'ERP.</p>
<p>Message : « Connexion au serveur de gestion des stocks impossible ». Des <b>camions attendent au quai</b> ; les expéditions du matin sont bloquées.</p>
{OL(["Rédiger le ticket : type, titre, description, catégorie, impact / urgence / priorité, affectation, suivi, solution, statuts.", "Citer 5 traces que le ticket doit conserver.", "Donner un risque, un contrôle et une preuve."])}
<p><b>Ex.2 — Service Request.</b> Une nouvelle <b>responsable Achats</b> arrive. Elle a besoin d'un compte ERP, d'un accès au <b>module Achats</b> et au <b>dossier partagé</b> Achats.</p>
{OL(["Quel type de ticket ? Rédiger le ticket.", "Quelles validations avant d'accorder l'accès ?", "Quelles informations enregistrer ? Quel contrôle avant la clôture ?", "Citer 4 traces et 2 contrôles spécifiques (qui n'existent pas pour un incident)."])}
<p><b>Ex.3 A — SIPOC.</b> Un utilisateur de la comptabilité signale : « impossible de générer les factures ». Construire le <b>SIPOC</b> du traitement de cet incident. Identifier un <b>point de contrôle</b> et sa preuve.</p>
<p><b>Ex.3 B.</b> Paiement, interruptions répétées, un administrateur modifie la configuration : <b>même sujet que TravelNow Ex.2 → BS1</b>.</p>''')}
{CALC([("Impact", f"combien d'utilisateurs ? quel effet métier ? → {B_}"), ("Urgence", f"faut-il agir tout de suite ? (camions, date de prise de poste) → {B_}"), ("Matrice M2", f"impact {B_} × urgence {B_} → priorité {B_}")], "Brouillon — priorité de chaque ticket")}
{METHODE([
 "Ex.1 : interruption non planifiée ou demande prévue ? Titre = application + symptôme. Description = qui, quoi, depuis quand, effet.",
 "Ex.1 : une trace = une donnée horodatée que l'auditeur pourra lire plus tard (création, priorité, affectation, statuts, solution).",
 "Ex.2 : qui doit dire « oui » avant l'octroi ? Quel principe limite les droits ? Quel risque si les droits sont trop larges ?",
 "Ex.3 A : S → I → P → O → C dans cet ordre ; P = les étapes du traitement d'un incident (enregistrer → … → clôturer)."])}
<p>{REF("E2")} {REF("E3")} {REF("D7", "SIPOC")}</p>
""")

add("ES3", E_G, "Sujets Série 2 Ex.4 · TD2 · Ex.5 (sans réponse)", f"""
{SUJET(SUJ_E + " · Série 2 / TD2", f'''<p><b>Série 2 Ex.4 — ERP.</b> Objectifs : disponibilité <b>99,9 %</b> · <b>RTO 2 h</b> · <b>RPO 30 min</b>. Disponibilité mesurée du mois : <b>99,93 %</b>. Une panne de <b>55 min</b> est survenue au <b>pic des expéditions</b>.</p>
<p>Des alertes <b>CPU &gt; 90 %</b> avaient été émises avant la panne, sans action tracée. Aucune analyse de cause ni de capacité. Dernier test de reprise : service rétabli en <b>3 h 10</b> ; données restaurées datant de <b>1 h 20</b> avant l'arrêt.</p>
{OL(["Quelles pratiques ITIL sont concernées ?", "Le taux de 99,93 % suffit-il à dire que le service est maîtrisé ? Justifier.", "Tableau : observation · risque · contrôle attendu · preuve.", "RTO et RPO sont-ils respectés ?", "Proposer 3 recommandations."])}
<p><b>TD2 — Échantillon de 20 incidents</b> (fichier Etude_cas2 : numéro, catégorie, technicien, réouvertures, réaffectations, SLA, Problem, Change, dates).</p>
{OL(["Lister les tickets : SLA non respecté · rouverts · 4 réaffectations ou plus · liés à un Problem · liés à un Change · technicien « ? ».", "Quels tickets cumulent plusieurs signaux ?", "Un SLA non respecté est-il automatiquement un constat ? Que conclure d'un champ « ? » ?", "Rédiger la fiche d'analyse de INC0000102 (observation, risque, contrôle, preuves)."])}
<p><b>Ex.5 — LogiDistrib.</b> Rédiger une trame de rapport : objectif, périmètre, critères, méthodes, constats confirmables, points d'attention, recommandations.</p>''')}
{CALC([("Dispo ERP", f"(43 200 − 55) ÷ 43 200 × 100 = {B_} % · annoncé 99,93 %"),
 ("RTO / RPO", f"3 h 10 − 2 h = {B_} · 1 h 20 − 30 min = {B_}"),
 ("Échantillon", f"tickets hors SLA = {B_} sur 20 → {B_} ÷ 20 × 100 = {B_} %")], "Calculs — à remplir")}
{METHODE([
 "Ex.4 : un taux correct ne suffit pas : regarde le <b>moment</b> de la panne et les alertes avant la panne.",
 "TD2 : fais une liste par question, puis cherche les numéros qui reviennent dans plusieurs listes.",
 "TD2 : « ? » = information absente dans l'extrait → que doit faire l'auditeur avant de conclure ?",
 "Ex.5 : sépare bien <b>constats confirmables</b> (chiffres + critère) et <b>points d'attention</b> (à confirmer)."])}
<p>{REF("E3")} {REF("E4")} {REF("D6", "calculs")}</p>
""")

add("E1", "E · Corrigés des TD", "TD1 — Exercices 1 à 4 (corrigé officiel condensé)", f"""
{PR("Ex.1 — Université (Moodle, messagerie, Wi-Fi) : cadrer l'audit", [
 ("Objectif", "Évaluer si les pratiques permettent : un traitement efficace et traçable des incidents et demandes · une gestion des incidents récurrents · une clôture justifiée · des changements maîtrisés."),
 ("Périmètre", "Service Desk, tickets Moodle/messagerie/Wi-Fi, procédures, problèmes récurrents, changements, acteurs."),
 ("Pratiques", "Service Desk, Incident, Problem, Service Request, Change Enablement (+ Configuration)."),
 ("Risques", "Retard · mauvaise priorisation · perte de traçabilité · récurrence · clôture injustifiée · changement → nouvel incident · insatisfaction."),
 ("Preuves", "Tickets, historiques, procédures, Problem Records, RFC (demandes de changement), autorisations, horodatages, tableaux de bord."),
 ("4 tests", "(1) priorité cohérente avec impact × urgence<br>(2) incidents similaires → Problem ?<br>(3) tickets clôturés : solution, traçabilité, justification<br>(4) changements : demande, risque, autorisation, tests, vérification")])}
{H("Ex.2 Classification")}
{T(["Cas", "Pratique", "Priorité", "Pourquoi"], [
 ["S1 enseignant ne peut plus accéder à Moodle", "Incident", "Modérée", "Service interrompu, 1 utilisateur"],
 ["S2 nouvel accès demandé", "Service Request", "Faible-modérée", "Demande normale, pas d'interruption"],
 ["S3 site indisponible, inscriptions, centaines d'utilisateurs", "Incident", "<b>Critique</b>", "Impact large + urgence forte"],
 ["S4 même panne BDD 3 fois en 2 semaines", "<b>Problem</b>", "Élevée", "Récurrence → analyse de cause"],
 ["S5 installer logiciel déjà approuvé", "Service Request", "Faible-modérée", "Demande standard"]], [38, 18, 15, 29])}
<p class="sm"><b>S3 :</b> risque = escalade tardive · contrôle = règles impact × urgence + seuils d'escalade · preuves = ticket, priorité, horodatages, procédure, historique d'escalade.</p>
<p>Suite : {REF("E1B", "Ex.3 serveur · Ex.4 CMDB")}</p>
""")

add("E1B", "E · Corrigés des TD", "TD1 — Ex.3 nouveau serveur · Ex.4 CMDB (suite)", f"""
<div class="q">Ex.3 — Nouveau serveur plateforme (week-end, pas de rollback, tests annoncés sans résultat, accord e-mail)</div>
{ANS("<b>Normal Change</b> — <b>non maîtrisé</b>", [
 "Type : ni routinier préautorisé (standard), ni urgence (emergency) → <b>normal</b>.",
 "<b>Risques :</b> indisponibilité, perte de données, incompatibilité, performance, vulnérabilité, retour arrière impossible.",
 "<b>Contrôles attendus :</b> RFC, risque/impact, autorisation, tests documentés, sauvegarde + rollback, communication, vérification.",
 "<b>Pourquoi non maîtrisé :</b> l'e-mail est une preuve partielle ; absence de rollback et de résultats de tests = lacunes."])}
<div class="q">Ex.4 — CMDB (Ubuntu 22.04 déclaré / 24.04 réel)</div>
{ANS("Écart : <b>CI obsolète + change non lié au CI</b>", [
 "<b>Risques :</b> analyse d'impact erronée, diagnostic moins fiable, décisions sur info obsolète, perte de traçabilité.",
 "<b>Contrôle :</b> MAJ du CI après tout changement + lien Change ↔ CI + rapprochement périodique.",
 "<b>Preuves :</b> fiche CI, historique, Change Record, config réelle, logs, outil de découverte."])}
{T(["Relation (CMDB)", "Lien"], [
 ["Moodle-APP → SRV-MOODLE-01", "<i>hébergée sur</i>"],
 ["Moodle-APP → DB-MOODLE-01", "<i>dépend de</i>"],
 ["SRV-MOODLE-01 → SW-CORE-01", "<i>connecté via</i>"],
 ["Flux → FW-CAMPUS-01", "<i>protégés par</i>"]], [60, 40])}
{KEY("CMDB déclarée ≠ CMDB fiable : toujours comparer la fiche CI à la configuration réelle.")}
""")

add("E2", "E · Corrigés des TD", "Série 2 — Ex.1 ticket Incident · Ex.2 Service Request", f"""
{H("Ex.1 — Ticket Incident (entrepôt, ERP, 8 h 20)")}
{T(["Champ", "Réponse"], [
 ["Type", "<b>Incident</b> (interruption non planifiée)"],
 ["Titre", "ERP — Impossible de valider les sorties de stock à l'entrepôt (connexion serveur stocks)"],
 ["Description", "Depuis 8 h 20, ~35 opérateurs ne peuvent plus valider les sorties de marchandises ; message « Connexion au serveur de gestion des stocks impossible » ; camions en attente au quai ; expéditions du matin bloquées."],
 ["Catégorie", "Application › ERP › Gestion des stocks (connexion serveur)"],
 ["Impact / Urgence / Priorité", "Impact <b>élevé</b> (35 utilisateurs, expéditions arrêtées, clients) · Urgence <b>élevée</b> (camions à quai, début de journée) → Priorité <b>critique / très haute</b> (impact × urgence) ; candidat incident majeur"],
 ["Affectation", "Équipe applicative ERP (N2), avec appui Infrastructure/Réseau si besoin"],
 ["Suivi", "« Analyse de la connectivité entre les postes de l'entrepôt et le serveur ERP en cours ; utilisateurs informés. »"],
 ["Solution", "« Service de connexion à la base ERP redémarré ; validation des sorties de stock testée avec succès avec un opérateur. »"],
 ["Statuts", "New → Processing (assigned) → Solved → Closed (après validation du rétablissement)"],
 ["5 traces", "Horodatage de création · impact/urgence/priorité · groupe/technicien affecté et date · historique des statuts et suivis · solution + dates de résolution/clôture (+ CI associé)"]], [24, 76])}
{PR("Risque · contrôle · preuve", [
 ("Risque", "Priorité sous-estimée / escalade tardive → arrêt prolongé des expéditions ; récurrence sans Problem (redémarrage = workaround, solution provisoire)."),
 ("Contrôle", "Priorisation impact × urgence + escalade incident majeur + validation avant clôture."),
 ("Preuve", "Historique horodaté du ticket + procédure de priorisation.")])}
<p class="sm"><b>Rappel :</b> Incident = interruption non planifiée · <b>Service Request</b> = demande normale et prévue (accès, matériel…).</p>
<p>Suite : {REF("E2B", "Ex.2 Service Request")}</p>
""")

add("E2B", "E · Corrigés des TD", "Série 2 — Ex.2 Service Request (suite)", f"""
<div class="q">Ex.2 — Nouvelle responsable Achats : compte ERP + module Achats + dossier partagé</div>
{ANS("<b>Service Request</b> (demande normale et prévue, aucune interruption de service)", "Ce n'est pas un incident : rien n'est en panne, c'est une demande d'accès prévue.")}
{PR("Ticket — Service Request", [
 ("Titre", "« Création compte ERP + accès module Achats + dossier partagé Achats — nouvelle responsable Achats »"),
 ("Catégorie", "Gestion des accès / comptes"),
 ("Impact / urgence", "Impact faible (1 personne) · urgence moyenne (date de prise de poste)"),
 ("Affectation", "Administration ERP / gestion des identités")])}
{PR("Contrôles et traces", [
 ("Validations avant accès", "Responsable hiérarchique (direction Achats) · <b>propriétaire de l'application / des données</b> · confirmation RH de l'arrivée."),
 ("À enregistrer", "Identité · droits/profil précis · approbateurs + dates · actions réalisées · technicien · horodatages."),
 ("Contrôle avant clôture", "Droits accordés = droits approuvés (<b>moindre privilège</b> = juste les droits nécessaires) + confirmation de l'utilisatrice."),
 ("4 traces", "Demande · approbations · log de création de compte · attribution des droits · horodatages · confirmation."),
 ("2 contrôles spécifiques (absents d'un incident)", "(1) Autorisation préalable du propriétaire/manager<br>(2) Respect du moindre privilège et de la <b>séparation des tâches</b> (Achats) + revue périodique des accès.")])}
""")

add("E3", "E · Corrigés des TD", "Série 2 — Ex.3 SIPOC + I→P→C · Ex.4 ERP performance", f"""
{H("Ex.3 A — SIPOC facturation")}
{PR("SIPOC — incident « impossible de générer les factures »", [
 ("S · Suppliers", "Utilisateur (comptabilité) · Service Desk · Équipe applicative · monitoring"),
 ("I · Inputs", "Signalement « impossible de générer les factures » · message d'erreur · infos poste/heure · logs"),
 ("P · Process", "Enregistrer → qualifier (catégorie, priorité) → affecter à l'équipe applicative → diagnostiquer/résoudre → enregistrer la résolution → valider → clôturer"),
 ("O · Outputs", "Facturation rétablie · ticket documenté · solution enregistrée · historique"),
 ("C · Customers", "Utilisateur / service comptable · responsable facturation · clients facturés · Service Desk")])}
<p class="sm"><b>Point de contrôle :</b> validation de la résolution avant clôture → <b>preuve :</b> confirmation utilisateur + solution + horodatages dans l'historique. (Autre : cohérence de la priorité → procédure + ticket.)</p>
{H("Ex.3 B — paiement, interruptions, admin modifie la config")}
<p class="sm"><b>= Ex.2 de l'examen → voir B1-B2.</b></p>
{H("Ex.4 — ERP : 99,93 % mesuré, panne 55 min au pic, alertes CPU, test RTO 3 h 10 / RPO 1 h 20")}
<p class="sm"><b>Pratiques :</b> Service Level, Availability, Monitoring & Event, Capacity & Performance, Incident, Problem, Service Continuity.</p>
{ANS("Le taux de 99,93 % suffit-il ? <b>Non</b>", [
 "99,93 % ≥ 99,9 %, mais la panne de 55 min tombe au <b>pic des expéditions</b> (impact métier fort).",
 "Elle était <b>annoncée par des alertes non traitées</b> ; la continuité n'est pas assurée.",
 "+ 55 min → ≈ 99,87 % sur 30 j 24/7 : calcul à vérifier."])}
{T(["Observation", "Risque", "Contrôle attendu", "Preuve"], [
 ["Panne 55 min au pic d'activité", "Impact métier, clients", "Mesure de la dispo sur plages critiques, analyse des interruptions", "Rapport de dispo, ticket, logs"],
 ["Alertes CPU > 90 % sans action tracée", "Interruption non anticipée", "Règles de traitement/escalade des alertes", "Historique des alertes, tableaux de bord"],
 ["Pas d'analyse de la cause / capacité", "Récurrence", "Problem + plan de capacité", "Problem Records, rapports de capacité"],
 ["Test : 3 h 10 > RTO 2 h", "Indispo. prolongée après sinistre", "PRA testé et ajusté", "Rapport de test"],
 ["Sauvegarde 1 h 20 > RPO 30 min", "Perte de données", "Fréquence de sauvegarde ≤ RPO", "Journaux de sauvegarde"]], [28, 20, 30, 22])}
<p class="sm"><b>RTO/RPO respectés ? Non</b> (+1 h 10 ; +50 min). <b>3 recommandations :</b> (1) formaliser le traitement et l'escalade des alertes de capacité + Problem pour les récurrentes (2) plan de capacité pour les pics (3) revoir sauvegardes/PRA et retester périodiquement.</p>
""")

add("E4", "E · Corrigés des TD", "Série 2 Ex.5 LogiDistrib · échantillon 20 tickets (TD2)", f"""
{H("Analyse de l'échantillon (Etude_cas2 — 20 incidents)")}
{T(["Question", "Réponse"], [
 ["SLA non respecté (10/20)", "INC0000171, 723, 740, 102, 294, 403, 062, 084, 197, 250"],
 ["Réouverts (3)", "INC0000102, 294, 403"],
 ["≥ 4 réaffectations (5)", "INC0000171 (4), 102 (4), 065 (6), <b>197 (7)</b>, 250 (4)"],
 ["Liés à un Problem", "INC0000057, 073, 083 → tous <b>Problem ID 2</b> (catégories différentes : cohérence à vérifier)"],
 ["Liés à un Change", "INC0000084 → CHG0000647 (résolu le 12/4 : ~6 semaines, SLA non respecté)"],
 ["Technicien « ? »", "INC0000073, 083, 045, 062, 063 → affectation incomplète"],
 ["Cumul de signaux", "<b>INC0000102</b> : 1 réouverture + 4 réaffectations + SLA KO · <b>INC0000197</b> : 7 réaffectations + SLA KO (~1 mois)"],
 ["Bonus", "6 tickets <b>clôturés le 24/3 entre 18 h 40 et 18 h 59</b> → clôture en masse ? vérifier la validation avant clôture"]], [26, 74])}
{ANS("SLA non respecté = constat automatique ? <b>Non</b>", "Vérifier le SLA applicable, les horodatages, le contexte, les exclusions/suspensions (Pending = ticket en attente) avant de conclure.")}
{ANS("Champ « ? » (CI, Problem, RFC) = <b>limite de la preuve</b>", [
 "L'auditeur ne peut <b>ni conclure à une anomalie ni à l'absence de lien</b>.",
 "→ rechercher l'information dans l'outil source / CMDB ; si confirmé, l'absence de lien est un écart de traçabilité."])}
{PR("Fiche type — INC0000102 (corrigé du cours)", [
 ("Observation", "Réaffecté 4 fois, rouvert 1 fois."),
 ("Risque", "Mauvaise orientation, délai allongé, résolution insuffisante."),
 ("Contrôle", "Règles de catégorisation/affectation + validation de la résolution avant clôture."),
 ("Preuves", "Historique des affectations, commentaires, motif de réouverture, solution, procédure."),
 ("Rappel", "Une anomalie apparente n'est pas encore un constat.")])}
<p>Suite : {REF("E4B", "trame LogiDistrib")}</p>
""")

add("E4B", "E · Corrigés des TD", "Série 2 Ex.5 — trame de rapport LogiDistrib (suite)", f"""
{PR("Ex.5 LogiDistrib — trame de rapport", [
 ("Objectif", "Évaluer la maîtrise de la gestion des incidents, de la disponibilité, de la capacité et de la continuité de l'ERP."),
 ("Périmètre", "Incidents ERP, SLA, affectation/résolution, dispo/capacité, liens I-P-C (Incident-Problem-Change), continuité."),
 ("Critères", "ITIL, SLA, procédures incidents/changements, règles de priorisation/escalade, PRA (plan de reprise)."),
 ("Méthodes", "Analyse de l'échantillon, historiques, Problem/Change Records, journaux d'alertes, rapport de test."),
 ("Constats confirmables", "RTO/RPO non atteints (3 h 10 / 1 h 20) · alertes CPU sans action avant la panne."),
 ("Points d'attention (à confirmer)", "10/20 SLA non respectés · réaffectations multiples · réouvertures."),
 ("Reco R1-R5 (+ R6)", "R1 suivi des dépassements SLA<br>R2 routage/escalade<br>R3 revue des réouvertures et validation avant clôture<br>R4 exploitation des alertes de capacité<br>R5 traçabilité Incident-Problem-Change<br>(+ R6 PRA)")])}
{KEY("Ne mets dans « constats » que ce qui a un chiffre ET un critère ; le reste va dans « points d'attention ».")}
""")

# ------------------------------------------------------------------ F nouvelles études de cas
F_G = "F · Études de cas probables"
SUJ_F = "<b>Cas d'entraînement</b> · format de l'Ex.3 · 2 h pour l'examen complet · sans documents"
Q_CAS = OL(["Identifier les <b>pratiques ITIL</b> concernées (au moins 5).",
            "Pour chaque bloc de données : <b>écart confirmé</b>, <b>point d'attention</b> (à vérifier) ou <b>point conforme</b> ? Justifier avec les chiffres.",
            "Rédiger <b>un constat</b> complet (critère, preuve, constat, risque, recommandation) pour l'écart le plus solide."])

add("F0", F_G, "Résumé F — les études de cas probables", f"""
{FL([("1 Objectifs", "recopie les chiffres attendus"), ("2 Bloc par bloc", "incidents · monitoring · change · continuité · accès"), ("3 Comparer", "valeur − objectif"), ("4 Statut", "confirmé · à vérifier · conforme"), ("5 Reco", "1 par écart")], dark=(3,))}
{T(["Cas", "Ce qu'il entraîne", "Sujet", "Corrigé"], [
 ["MediRDV", "Incidents + escalade · alerte disque · correctif urgent · PRA", "FS1", "F1"],
 ["PayFast", "Incidents répétés · CMDB · change CHG88 · demandes d'accès · comptes", "FS2", "F2"],
 ["CampusLearn", "SLA · capacité · priorisation · principes et dimensions", "FS2B", "F3"],
 ["12 situations", "Situation → pratique, risque, contrôle · types de change", "FS3", "F4"]], [16, 60, 12, 12])}
{RESUME([
 "Chaque cas suit le moule de la prof : objectifs chiffrés + blocs de preuves.",
 "Donne toujours un <b>statut</b> : confirmé, à vérifier ou conforme.",
 "Un élément conforme (escalade faite, change complet) se cite comme <b>point fort</b>.",
 "Un emergency change est <b>légitime</b> : l'écart, c'est l'absence de trace.",
 "Un PRA non testé depuis longtemps ne permet pas d'affirmer que RTO / RPO sont atteignables.",
 "SLA respecté ≠ service satisfaisant : regarde lenteurs, plaintes, capacité."])}
{PIEGES(["Ne pas écrire « pas d'escalade » si l'escalade est tracée.", "Ne pas juger un incident sans objectif pour sa priorité.", "Un workaround documenté ne remplace pas la solution permanente."])}
<p>{REF("FS1", "sujet MediRDV")} {REF("FS2", "sujet PayFast")} {REF("FS2B", "sujet CampusLearn")} {REF("FS3", "12 situations")}</p>
""")

add("FS1", F_G, "Sujet MediRDV — rendez-vous hospitaliers (sans réponse)", f"""
{SUJET(SUJ_F, f'''<p>Une plateforme <b>critique</b> de prise de rendez-vous d'un hôpital. <b>Objectifs :</b> disponibilité <b>99,95 %</b> · PEC d'un incident critique ≤ <b>10 min</b> · résolution ≤ <b>1 h 30</b> · <b>RTO 1 h</b> · <b>RPO 15 min</b>.</p>
{T(["Ticket", "Priorité", "Prise en charge", "Résolution", "Réouvertures", "Réaffectations"], [
 ["INC501", "Critique", "8 min", "1 h 10", "0", "1"], ["INC502", "Critique", "22 min", "2 h 40", "0", "3"],
 ["INC503", "Moyenne", "35 min", "6 h", "1", "2"], ["INC504", "Critique", "9 min", "1 h 25", "1", "1"]], [14, 14, 19, 17, 17, 19])}
<p><b>Procédure :</b> escalade au médecin-chef de garde informatique si la PEC dépasse 10 min ; une trace d'escalade existe pour INC502.</p>
<p><b>Monitoring :</b> disque de la base de données à <b>96 %</b> pendant 3 jours (événement Exception) ; un ticket a été ouvert mais il est en statut <b>Pending depuis 10 jours</b>.</p>
<p><b>Changement :</b> correctif urgent sur la base de données un <b>samedi à 23 h</b> ; Change Record créé le lundi ; autorisation <b>verbale</b> ; test non documenté ; rollback documenté.</p>
<p><b>Continuité :</b> PRA existant ; dernier test il y a <b>26 mois</b>.</p>
<p><b>Questions :</b></p>{Q_CAS}''')}
{T(["Incident critique", "PEC − 10 min", "Résolution − 1 h 30", "Escalade ?", "Statut"], [
 ["INC501", B_, B_, B_, B_], ["INC502", B_, B_, B_, B_], ["INC504", B_, B_, B_, B_]], [22, 18, 22, 18, 20])}
{METHODE([
 "Incidents : calcule les écarts ; puis regarde la réouverture : que dit-elle de la qualité de la résolution ?",
 "Escalade : la procédure a-t-elle été appliquée ? Si oui, c'est un point fort même si le délai est dépassé.",
 "Monitoring : un ticket existe, mais combien de temps sans action ?",
 "Change : quel type (C5) ? Ce type permet d'aller vite, mais que faut-il quand même garder ?",
 "Continuité : un test vieux de 26 mois prouve-t-il que RTO / RPO sont atteignables aujourd'hui ?"])}
<p>{REF("F1")}</p>
""")

add("FS2", F_G, "Sujets PayFast et CampusLearn (sans réponse)", f"""
{SUJET(SUJ_F, f'''<p><b>Cas 1 — PayFast (paiement mobile).</b> Sur 2 mois : <b>6 incidents</b> « timeout paiement » sur le même service API ; chaque fois résolus par <b>vidage du cache</b>. Un workaround est documenté dans la base de connaissances. Pas de Problem Record.</p>
<p>La CMDB indique <b>API-PAY v2.3 sur SRV-PAY-01</b> ; l'équipe a migré vers <b>SRV-PAY-02 (v2.5)</b> il y a 3 semaines via <b>CHG88</b> (autorisé, testé, rollback OK), mais CHG88 n'est lié à aucun CI.</p>
<p>Sur <b>10 demandes</b> d'accès au back-office financier, <b>3</b> ont été accordées sans approbation du responsable ; <b>1 compte</b> d'un employé parti il y a 2 mois est toujours actif.</p>
{Q_CAS}''')}
{CALC([("PayFast", f"accès sans approbation = 3 sur 10 → {B_} %")], "Calcul — à remplir")}
{METHODE([
 "PayFast : 6 incidents identiques → quelle pratique manque ? Le changement CHG88 : qu'est-ce qui est conforme, qu'est-ce qui manque ?",
 "PayFast : accès et compte actif après départ → quelle pratique ? quel contrôle périodique ?"])}
<p>{REF("F2")} · Cas 2 CampusLearn : {REF("FS2B", "sujet")}</p>
""")

add("FS2B", F_G, "Sujet CampusLearn — Moodle en examens (suite)", f"""
{SUJET(SUJ_F, f'''<p><b>Cas 2 — CampusLearn (Moodle en période d'examens).</b> SLA de disponibilité <b>99,95 %</b> ; résultat du mois <b>99,97 %</b>. Pendant la semaine d'examens : mémoire à <b>95 %</b>, temps de réponse <b>×4</b>, <b>120 plaintes</b>.</p>
<p>Aucun plan de capacité ; la DSI avait estimé <b>3 000</b> connexions maximum, <b>4 200</b> ont été atteintes. Un incident touchant <b>400 étudiants</b> a été enregistré en priorité « Basse » et escaladé après <b>2 h 30</b>.</p>
<p>Le fournisseur propose d'automatiser immédiatement les tickets par chatbot ; le service veut remplacer entièrement Moodle.</p>
{OL(["Le SLA est-il respecté ? Le service est-il satisfaisant ? Justifier.", "Analyser la capacité et la priorisation de l'incident.", "Quels principes directeurs, dimensions et activités SVC sont concernés ?"])}''')}
{CALC([("CampusLearn", f"4 200 − 3 000 = {B_} connexions de plus → {B_} ÷ 3 000 × 100 = {B_} % au-dessus de la prévision"),
 ("SLA", f"99,97 % ≥ 99,95 % ? oui / non → suffit-il ? {B_}")], "Calculs — à remplir")}
{METHODE([
 "CampusLearn : sépare « disponible » et « rapide ». Priorité « Basse » pour 400 personnes : compare à impact × urgence.",
 "CampusLearn : « automatiser immédiatement » et « remplacer entièrement » → cherche ces signaux dans M1."])}
<p>{REF("F3")}</p>
""")

add("FS3", F_G, "Sujet — 12 mini-situations à compléter", f"""
{SUJET("<b>Mini-situations d'entraînement</b> · format de l'Ex.1 · sans documents", f'''<p>Pour chaque situation : nommer la <b>pratique ITIL</b>, un <b>risque</b> et un <b>contrôle attendu ou une preuve</b>.</p>
{T(["Situation", "Pratique", "Risque", "Contrôle / preuve"], [
 ["1. Incidents signalés par e-mail absents de l'outil", B_, B_, B_],
 ["2. Tickets clôturés sans solution renseignée", B_, B_, B_],
 ["3. Même incident 3 fois / mois, pas d'analyse", B_, B_, B_],
 ["4. Accès accordé sur simple e-mail de l'utilisateur", B_, B_, B_],
 ["5. Mise à jour en prod un vendredi 18 h sans test", B_, B_, B_],
 ["6. Patch de sécurité appliqué en urgence sans trace", B_, B_, B_],
 ["7. CMDB : serveur décommissionné encore « Actif »", B_, B_, B_],
 ["8. Alertes disque 98 % acquittées sans action", B_, B_, B_],
 ["9. SLA 99,9 % respecté, plaintes de lenteur", B_, B_, B_],
 ["10. Panne 40 min le jour des inscriptions", B_, B_, B_],
 ["11. CPU 95 % chaque fin de mois", B_, B_, B_],
 ["12. PRA jamais testé depuis 3 ans", B_, B_, B_]], [46, 18, 18, 18])}
<p><b>Donner le type (incident, demande, problème, change standard / normal / emergency) et justifier :</b></p>
{OL(["Réinitialisation d'un mot de passe oublié.", "Ajout d'un disque dans un serveur de production.", "Redémarrage hebdomadaire planifié et documenté.", "Faille critique exploitée, correctif à appliquer maintenant.", "L'imprimante d'un service ne répond plus.", "Analyse de pourquoi l'imprimante tombe chaque lundi."])}''')}
{METHODE([
 "Cherche le <b>verbe</b> de la situation : signalé, clôturé, accordé, mis à jour, acquitté… Il désigne la pratique.",
 "Risque = la conséquence pour le service ou les données. Contrôle = la règle qui l'aurait évité. Preuve = le document à demander.",
 "Types de change : préautorisé et répétitif ? évalué et planifié ? urgent ? (C5)."])}
<p>{REF("F4")} {REF("C5", "types de change")}</p>
""")

add("F1", "F · Études de cas probables", "Cas MediRDV — prise de rendez-vous hospitalière", f"""
<div class="box d"><div class="bt">Énoncé (rappel de FS1)</div><ul class="sm"><li>Plateforme critique de RDV d'un hôpital. Objectifs : dispo 99,95 % · PEC critique ≤ 10 min · résolution critique ≤ 1 h 30 · RTO 1 h · RPO 15 min.</li><li><b>Incidents :</b> INC501 Critique 8 min / 1 h 10 / 0 réouv. / 1 réaff.<br>INC502 Critique 22 min / 2 h 40 / 0 / 3<br>INC503 Moyenne 35 min / 6 h / 1 / 2<br>INC504 Critique 9 min / 1 h 25 / 1 / 1.</li><li><b>Procédure :</b> escalade au médecin-chef de garde informatique si PEC &gt; 10 min ; trace d'escalade pour INC502.</li><li><b>Monitoring :</b> disque BDD à 96 % pendant 3 jours (Exception), ticket ouvert mais statut Pending depuis 10 jours.</li><li><b>Changement :</b> correctif urgent BDD un samedi 23 h ; Change Record créé le lundi ; autorisation verbale ; test non documenté ; rollback documenté.</li><li><b>Continuité :</b> PRA existant ; dernier test il y a 26 mois.</li></ul></div>
{H("Corrigé — ce qu'il faut voir")}
{T(["Bloc", "Analyse", "Statut"], [
 ["INC502", "PEC 22 > 10 ; résolution 2 h 40 > 1 h 30 ; <b>escalade tracée</b> → la procédure a fonctionné, mais objectifs dépassés", "Écart SLA (1 critique sur 3) — escalade OK"],
 ["INC504", "PEC et résolution OK, <b>mais rouvert</b> → qualité de résolution / validation avant clôture", "Point d'attention"],
 ["INC503", "Priorité Moyenne : pas d'objectif → ne pas conclure", "À vérifier"],
 ["Disque 96 %", "Exception event → ticket ouvert OK mais Pending 10 j sans action", "Constat (traitement des alertes)"],
 ["Change", "<b>Emergency change</b> : acceptable d'accélérer, mais autorisation verbale = non tracée ; Change Record a posteriori OK ; test non documenté", "Constat partiel (traçabilité)"],
 ["Continuité", "Test datant de 26 mois → on ne peut pas affirmer que RTO/RPO sont atteignables", "Constat (dispositif non testé)"]], [16, 60, 24])}
{KEY("Piège : ici l'escalade EXISTE pour INC502 → ne pas écrire « pas d'escalade ». Et un emergency change est légitime : c'est l'absence de traçabilité qui est l'écart.")}
{H("Recommandations")}
{UL(["Revue des causes de dépassement malgré escalade.", "Délai maximal pour les tickets Pending (en attente) liés à des alertes Exception.", "Formaliser l'autorisation des emergency changes (ECAB = comité d'urgence, trace écrite).", "Tester le PRA (plan de reprise) annuellement."])}
""")

add("F2", "F · Études de cas probables", "Cas PayFast — paiement mobile (Problem, CMDB, accès)", f"""
<div class="box d"><div class="bt">Énoncé (rappel de FS2)</div><ul class="sm"><li>Application de paiement mobile. Sur 2 mois : 6 incidents « timeout paiement » sur le même service API ; chaque fois résolu par vidage du cache.</li><li>Un workaround est documenté dans la base de connaissances. Pas de Problem Record.</li><li>La CMDB indique API-PAY v2.3 sur SRV-PAY-01 ; l'équipe a migré vers SRV-PAY-02 (v2.5) il y a 3 semaines via CHG88 (autorisé, testé, rollback OK), mais CHG88 n'est lié à aucun CI.</li><li>Par ailleurs, sur 10 demandes d'accès au back-office financier, 3 ont été accordées sans approbation du responsable ; 1 compte d'un employé parti il y a 2 mois est toujours actif.</li></ul></div>
{H("Corrigé")}
{T(["Point", "Constat / observation", "Risque", "Recommandation"], [
 ["Incidents récurrents", "6 incidents similaires traités par workaround sans Problem Record ni analyse de cause", "Récurrence, fraude ou perte de transactions, coût", "Problem obligatoire au-delà d'un seuil ; RCA ; Known Error tant que non résolu"],
 ["Workaround", "Documenté OK (point fort) — mais ne remplace pas la solution permanente", "Dépendance au workaround", "Suivre la solution permanente via Change"],
 ["CMDB", "CI obsolète (SRV-PAY-01 / v2.3 vs réel SRV-PAY-02 / v2.5) ; CHG88 non lié au CI", "Analyse d'impact erronée, diagnostic faussé", "MAJ CI dans la clôture du change + rapprochement périodique"],
 ["Change CHG88", "Autorisé, testé, rollback OK → <b>conforme</b> sauf lien CI", "—", "Ajouter « MAJ CMDB » à la checklist de clôture"],
 ["Accès", "3 accès sur 10 accordés sans approbation", "Accès non autorisé à des données financières, fraude", "Approbation tracée obligatoire ; moindre privilège"],
 ["Compte orphelin", "Compte actif 2 mois après départ", "Usurpation, accès illégitime", "Processus de départ (RH → IT) + revue périodique des accès"]], [15, 35, 22, 28])}
<p class="sm"><b>Pratiques :</b> Incident, Problem, Change Enablement, Service Configuration, Service Request (accès), Service Desk ; (+ Information Security Management, hors 11).</p>
{KEY("Réflexe : distinguer ce qui est CONFORME (CHG88) de ce qui ne l'est pas — l'objectivité rapporte des points.")}
""")

add("F3", "F · Études de cas probables", "Cas CampusLearn — Moodle en période d'examens", f"""
<div class="box d"><div class="bt">Énoncé (rappel de FS2B)</div><ul class="sm"><li>SLA Moodle : dispo 99,95 % — résultat du mois : 99,97 %.</li><li>Pendant la semaine d'examens : mémoire à 95 %, temps de réponse ×4, 120 plaintes d'étudiants.</li><li>Aucun plan de capacité ; la DSI avait estimé « 3 000 connexions max », 4 200 ont été atteintes.</li><li>Un incident affectant 400 étudiants a été enregistré en priorité « Basse » et escaladé après 2 h 30.</li><li>Le fournisseur propose d'automatiser immédiatement le traitement des tickets par chatbot ; le service veut remplacer entièrement Moodle.</li></ul></div>
{H("Corrigé")}
{UL([
 "<b>SLA respecté ≠ service satisfaisant</b> : 99,97 % ≥ 99,95 %, mais lenteurs ×4 et 120 plaintes.<br>→ l'indicateur de disponibilité ne reflète pas la performance réelle<br>→ recommander d'ajouter un <b>indicateur de temps de réponse</b> au SLA (Service Level Management).",
 "<b>Capacité</b> : 4 200 connexions vs 3 000 prévues, mémoire 95 %, aucun plan de capacité → <b>pic non anticipé</b> (Capacity & Performance).<br>Reco : plan de capacité intégrant le calendrier des examens, tests de charge, seuils d'alerte.",
 "<b>Priorisation</b> : 400 étudiants impactés en priorité Basse + escalade à 2 h 30 → priorité incohérente avec impact × urgence (Incident Management).<br>Contrôle : matrice + seuils d'escalade · preuves : ticket, horodatages, procédure.",
 "<b>Principes ITIL</b> : <i>Optimize and automate</i> → ne pas automatiser un processus mal priorisé<br>· <i>Start where you are</i> → ne pas remplacer Moodle sans analyser ce qui fonctionne ; <i>Focus on value</i>, <i>Progress iteratively</i>.",
 "<b>4 dimensions</b> : I&T (capacité serveur) · P&S (proposition fournisseur) · O&P (compétences du Service Desk) · VS&P (règles de priorisation).",
 "<b>SVC</b> : Engage (écouter les étudiants) · Plan · Improve · Design & Transition."])}
{KEY("Ce cas mélange cours (principes, dimensions, SVC) et audit : c'est le format le plus probable pour l'Ex.1.")}
""")

add("F4", "F · Études de cas probables", "12 mini-situations éclairs (réponse en 1 ligne)", f"""
{T(["Situation", "Pratique", "Risque", "Contrôle attendu / preuve"], [
 ["Incidents signalés par e-mail absents de l'outil", "Service Desk / Incident", "Perte de traçabilité", "Enregistrement obligatoire · rapprochement e-mails ↔ tickets"],
 ["Tickets clôturés sans solution renseignée", "Incident", "Clôture injustifiée", "Validation avant clôture · historique"],
 ["Même incident 3 fois / mois, pas d'analyse", "Problem", "Récurrence", "Seuil → Problem Record · RCA"],
 ["Accès accordé sur simple e-mail de l'utilisateur", "Service Request", "Accès non autorisé", "Approbation manager tracée"],
 ["Mise à jour en prod un vendredi 18 h sans test", "Change Enablement", "Panne, pas de retour", "Tests + rollback + fenêtre de changement"],
 ["Patch de sécurité appliqué en urgence sans trace", "Change (Emergency)", "Changement non tracé", "Enregistrement a posteriori + revue ECAB"],
 ["CMDB : serveur décommissionné encore « Actif »", "Configuration", "Analyse d'impact fausse", "MAJ CI à chaque change · audit CMDB"],
 ["Alertes disque 98 % acquittées sans action", "Monitoring & Event", "Saturation, arrêt", "Règle : commentaire + action/ticket obligatoires"],
 ["SLA 99,9 % respecté, plaintes de lenteur", "Service Level", "Insatisfaction non mesurée", "Indicateur de temps de réponse · enquête"],
 ["Panne 40 min le jour des inscriptions", "Availability", "Impact métier fort", "Mesure sur plages critiques · analyse d'interruption"],
 ["CPU 95 % chaque fin de mois", "Capacity & Perf.", "Dégradation récurrente", "Tendances · plan de capacité"],
 ["PRA jamais testé depuis 3 ans", "Continuity", "Reprise impossible dans le RTO", "Tests périodiques · rapport de test"]], [33, 18, 19, 30])}
{H("Questions « type, justifier » fréquentes")}
{T(["Question", "Réponse"], [
 ["Réinitialisation de mot de passe oublié ?", "Service Request (standard), souvent automatisable"],
 ["Ajout d'un disque dans un serveur de prod ?", "Normal Change (évaluer, autoriser, planifier)"],
 ["Redémarrage hebdomadaire planifié et documenté ?", "Standard Change (préautorisé, faible risque, répétitif)"],
 ["Faille critique exploitée, correctif à appliquer maintenant ?", "Emergency Change (accéléré, tracé)"],
 ["L'imprimante d'un service ne répond plus ?", "Incident"],
 ["Analyse de pourquoi l'imprimante tombe chaque lundi ?", "Problem"]], [55, 45])}
""")

# ------------------------------------------------------------------ G questions
G_G = "G · Questions probables"
SUJ_G = "<b>Questions de cours</b> · type Ex.1 · réponds en 1-2 phrases, sans documents"

add("G0", G_G, "Résumé G — répondre vite aux questions de cours", f"""
{FL([("1 Mot-clé", "souligne le terme demandé"), ("2 Définition", "1 phrase apprise (L1-L3)"), ("3 Exemple", "1 exemple concret"), ("4 Lien audit", "risque ou preuve si utile")], dark=(1,), per_row=4)}
{_pdc()}
{RESUME([
 "Commence par la <b>définition exacte</b> (mots du cours), puis ajoute <b>un exemple</b>.",
 "Pour une liste (7 principes, 4 dimensions…) : récite-la <b>en entier</b>, avec les noms anglais exacts.",
 "Pour « A vs B » : une phrase pour A, une phrase pour B, puis la différence clé.",
 "Pour un vrai/faux : V ou F + <b>une justification</b> ; la plupart des pièges sont « F ».",
 "Avant de rendre la copie, passe la <b>checklist G3</b>."])}
{PIEGES(["« Change Management » → le nom ITIL 4 exact est <b>Change Enablement</b>.", "ITIL n'est pas une norme certifiante (c'est ISO/IEC 20000).", "Une alerte (event) n'est pas forcément un incident."])}
<p>{REF("GS1", "questions audit + vrai/faux")} {REF("GS2", "questions ITIL")} {REF("G1")} {REF("G3", "checklist")}</p>
""")

add("GS1", G_G, "Questions audit + vrai/faux (sans réponse)", f"""
{SUJET(SUJ_G, f'''<p><b>A. Questions de cours — audit</b></p>
<div class="c2">{OL(["Définir l'audit des SI.", "Gestion des risques vs audit ?", "Comment évaluer un risque ?", "3 types de contrôles + un exemple chacun.", "Sources de preuves ?", "Qualités d'un constat ?", "Observation vs constat ?", "4 types de constatations ?", "3 phases d'une mission ?", "Techniques d'audit ?", "Structure d'un rapport ?", "Qualités d'un rapport ?", "Qualités d'une recommandation ?", "4 types d'audit ?", "4 référentiels ?", "Chaîne de raisonnement ?", "Pourquoi modéliser un processus en audit ?"])}</div>
<p><b>B. Vrai ou faux ? Justifier.</b></p>
{T(["Affirmation", "V / F", "Justification"], [
 ["1. Un SLA respecté prouve que le service est maîtrisé.", B_, B_],
 ["2. Un SLA non respecté est automatiquement une non-conformité.", B_, B_],
 ["3. Une anomalie dans les données est un constat.", B_, B_],
 ["4. L'Incident Management cherche d'abord la cause racine.", B_, B_],
 ["5. Un emergency change dispense de toute autorisation.", B_, B_],
 ["6. Une CMDB existante est forcément fiable.", B_, B_],
 ["7. Avoir un PRA suffit pour la continuité.", B_, B_],
 ["8. Il faut automatiser le plus tôt possible.", B_, B_],
 ["9. La valeur est créée uniquement par le fournisseur.", B_, B_],
 ["10. ITIL est une norme certifiante pour l'organisation.", B_, B_],
 ["11. Un redémarrage qui rétablit le service est une solution permanente.", B_, B_],
 ["12. La priorité dépend de l'impact et de l'urgence.", B_, B_],
 ["13. Une alerte CPU à 95 % est un incident.", B_, B_],
 ["14. Standard change = préautorisé.", B_, B_]], [62, 10, 28])}''')}
<p>{REF("G1")} {REF("G3")}</p>
""")

add("GS2", G_G, "Questions de cours ITIL (sans réponse)", f"""
{SUJET(SUJ_G, f'''<p><b>C. Questions de cours — ITIL</b></p>
<div class="c2">{OL(["Qu'est-ce qu'ITIL ?", "ITIL 4 → V5 : quelle évolution ?", "Définir un service.", "Output vs outcome (exemple) ?", "Utility vs warranty ?", "Rôles du consommateur ?", "3 composantes d'une relation de service ?", "4 dimensions ?", "PESTLE ?", "7 principes ?", "5 composantes du SVS ?", "Gouvernance : 3 activités ?", "6 activités de la SVC ?", "Combien de pratiques ? (répartition)", "Incident vs Problem vs Known Error vs Workaround ?", "Incident vs Service Request ?", "3 types de changements ?", "CI, CMDB, CMS ?", "Monitoring / Event / Incident ? 3 types d'events ?", "MTBF / MTRS ?", "BIA / RTO / RPO ?", "SIPOC vs BPMN ?"])}</div>''')}
{METHODE([
 "Réponds par écrit, cache la page G2, puis corrige-toi : 1 point par réponse exacte.",
 "Moins de 18 / 22 ? Relis le lexique L2-L3 et le mémo M2, puis recommence demain matin.",
 "Pour les listes, utilise les moyens mnémotechniques de M2 (VSPCHSO, PIE-DOD, DCCS, EDM)."])}
<p>{REF("G2")} {REF("M2", "mnémotechniques")}</p>
""")

add("G1", "G · Questions probables", "Questions de cours — audit (réponses courtes)", f"""
{T(["Question", "Réponse attendue"], [
 ["Définir l'audit des SI.", "Démarche structurée, indépendante et objective d'évaluation du SI (risques, contrôles, conformité, performance) → assurance raisonnable + amélioration."],
 ["Gestion des risques vs audit ?", "Gestion des risques : identifier et évaluer les risques. Audit : vérifier si les contrôles permettent de les maîtriser."],
 ["Comment évaluer un risque ?", "Probabilité d'occurrence × impact sur l'organisation."],
 ["3 types de contrôles + exemple.", "Préventif (MFA), détectif (surveillance des connexions suspectes), correctif (blocage du compte et réinitialisation)."],
 ["Sources de preuves ?", "Documents, logs et enregistrements, observations, entretiens, résultats de tests ; suffisantes et pertinentes."],
 ["Qualités d'un constat ?", "Factuel, précis, vérifiable, pertinent ; met en évidence un écart attendu ↔ observé."],
 ["Observation vs constat ?", "Observation = fait identifié ; constat = écart <b>confirmé par des preuves suffisantes</b>."],
 ["4 types de constatations ?", "NC majeure, NC mineure, observation, opportunité d'amélioration."],
 ["3 phases d'une mission ?", "Planification (objectifs, périmètre, risques) · Réalisation (preuves, tests) · Rapport (constats, risques, recommandations)."],
 ["Techniques d'audit ?", "Observation, entretien, analyse documentaire, analyse des traces/données, tests de contrôle."],
 ["Structure d'un rapport ?", "Contexte · objectifs/périmètre · méthodologie · constats · risques · recommandations · conclusion/plan d'action."],
 ["Qualités d'un rapport ?", "Factuel, objectif, précis, traçable, concis, orienté action."],
 ["Qualités d'une recommandation ?", "Répond au risque, agit sur la cause/le contrôle, réaliste, priorisée."],
 ["4 types d'audit ?", "Organisationnel, technique, applicatif, de conformité."],
 ["4 référentiels ?", "COBIT (gouvernance), ISO 27001 (sécurité), ISO 20000 (services IT), ITIL (bonnes pratiques ITSM)."],
 ["Chaîne de raisonnement ?", "Critère → Preuve → Observation → Constat → Risque → Recommandation → Plan d'action."],
 ["Pourquoi modéliser un processus en audit ?", "Comprendre, identifier acteurs, étapes critiques, points de contrôle, preuves produites et ruptures possibles."]], [34, 66])}
""")

add("G2", "G · Questions probables", "Questions de cours — ITIL (réponses courtes)", f"""
{T(["Question", "Réponse attendue"], [
 ["Qu'est-ce qu'ITIL ?", "Cadre de bonnes pratiques ITSM, adaptable, compatible Agile/DevOps/Lean, orienté co-création de valeur."],
 ["ITIL 4 → V5 ?", "Évolution, pas rupture : produits et services numériques, Product and Service Lifecycle Model, expérience, durabilité, résilience, IA/automatisation."],
 ["Définir un service.", "Moyen de co-créer de la valeur en facilitant les résultats du client sans qu'il gère certains coûts et risques."],
 ["Output vs outcome (exemple) ?", "Output : incident résolu. Outcome : l'utilisateur reprend son activité."],
 ["Utility vs warranty ?", "Utility = fit for purpose (ce que fait le service). Warranty = fit for use : disponibilité, capacité, continuité, sécurité."],
 ["Rôles du consommateur ?", "Customer (exigences, résultats), User (utilise), Sponsor (finance)."],
 ["3 composantes d'une relation de service ?", "Service Provision, Service Consumption, Service Relationship Management."],
 ["4 dimensions ?", "Organizations & People · Information & Technology · Partners & Suppliers · Value Streams & Processes."],
 ["PESTLE ?", "Political, Economic, Social, Technological, Legal, Environmental."],
 ["7 principes ?", "Focus on value · Start where you are · Progress iteratively with feedback · Collaborate & promote visibility · Think & work holistically · Keep it simple & practical · Optimize & automate."],
 ["5 composantes du SVS ?", "Guiding Principles, Governance, Service Value Chain, Practices, Continual Improvement."],
 ["Gouvernance : 3 activités ?", "Evaluate, Direct, Monitor."],
 ["6 activités de la SVC ?", "Plan, Improve, Engage, Design & Transition, Obtain/Build, Deliver & Support."],
 ["Combien de pratiques ?", "34 : 14 générales, 17 de gestion des services, 3 techniques."],
 ["Incident vs Problem vs Known Error vs Workaround ?", "Interruption · cause · problème analysé non résolu · solution temporaire."],
 ["Incident vs Service Request ?", "Interruption non planifiée vs demande normale prévue."],
 ["3 types de changements ?", "Standard (préautorisé), Normal (évalué/autorisé/planifié), Emergency (accéléré mais contrôlé)."],
 ["CI, CMDB, CMS ?", "Composant géré · base des CI et relations · système global (outils, données)."],
 ["Monitoring / Event / Incident ?", "Observation · changement d'état significatif · dégradation réelle. Events : informational, warning, exception."],
 ["MTBF / MTRS ?", "Temps moyen entre pannes (↑) · temps moyen de rétablissement (↓)."],
 ["BIA / RTO / RPO ?", "Analyse d'impact · durée max avant reprise · perte de données max (en temps)."],
 ["SIPOC vs BPMN ?", "Vision globale (périmètre) vs déroulement détaillé (fonctionnement)."]], [32, 68])}
""")

add("G3", "G · Questions probables", "Vrai / faux pièges + checklist de dernière minute", f"""
{T(["Affirmation", "V/F", "Justification"], [
 ["Un SLA respecté prouve que le service est maîtrisé.", "<b>F</b>", "Impact métier, moment de la panne, lenteurs, alertes non traitées."],
 ["Un SLA non respecté est automatiquement une non-conformité.", "<b>F</b>", "Vérifier SLA applicable, exclusions, horodatages, contexte."],
 ["Une anomalie dans les données est un constat.", "<b>F</b>", "Il faut des preuves complémentaires."],
 ["L'Incident Management cherche d'abord la cause racine.", "<b>F</b>", "Il restaure le service ; la cause relève du Problem Management."],
 ["Un emergency change dispense de toute autorisation.", "<b>F</b>", "Évaluation, tests et autorisation restent nécessaires autant que possible, + traçabilité."],
 ["Une CMDB existante est forcément fiable.", "<b>F</b>", "CMDB déclarée ≠ CMDB fiable : vérifier la concordance."],
 ["Avoir un PRA suffit pour la continuité.", "<b>F</b>", "Il doit être réaliste, testé, actualisé."],
 ["Il faut automatiser le plus tôt possible.", "<b>F</b>", "Optimiser d'abord ; ne pas automatiser un mauvais processus."],
 ["La valeur est créée uniquement par le fournisseur.", "<b>F</b>", "Co-création fournisseur ↔ consommateur."],
 ["ITIL est une norme certifiante pour l'organisation.", "<b>F</b>", "Cadre de bonnes pratiques ; la norme certifiante est ISO/IEC 20000."],
 ["Un redémarrage qui rétablit le service est une solution permanente.", "<b>F</b>", "C'est un workaround."],
 ["La priorité dépend de l'impact et de l'urgence.", "<b>V</b>", "Matrice impact × urgence."],
 ["Une alerte CPU à 95 % est un incident.", "<b>F</b>", "C'est un event ; incident seulement si le service est dégradé."],
 ["Standard change = préautorisé.", "<b>V</b>", "Faible risque, documenté, répétitif."]], [47, 7, 46])}
{H("Checklist avant de rendre la copie")}
<div class="box">{UL([
 "<span class='cb'></span> Chaque constat a : critère + preuve chiffrée + constat + risque + recommandation.",
 "<span class='cb'></span> J'ai écrit des <b>ratios</b> (« 2 sur 3 ») et des <b>écarts</b> (« +1 h 15 »).",
 "<span class='cb'></span> J'ai séparé ce qui est <b>confirmé</b> de ce qui est <b>à vérifier</b> (lien causal, calcul, incident « Haute »).",
 "<span class='cb'></span> Je n'ai pas écrit « non autorisé » quand l'autorisation existe.",
 "<span class='cb'></span> J'ai cité des <b>pratiques ITIL avec leur nom exact</b> (Change <b>Enablement</b>, pas « Change Management »).",
 "<span class='cb'></span> Plan d'action : action · priorité · responsable · échéance.",
 "<span class='cb'></span> Conclusion : niveau de maîtrise + priorités + suivi du plan d'action.",
 "<span class='cb'></span> Points forts mentionnés (objectivité).",
 "<span class='cb'></span> Aucune phrase de jugement sur les personnes."])}</div>
""")

# =================================================================== V sujet probable version 2
V_G = "V · Sujet probable — version 2"

add("V0", V_G, "Résumé V — l'examen blanc (sujet probable v2)", f"""
{FL([("V1 → V3", "Ex.1-2, puis leur corrigé"), ("V2 → VS1", "Ex.3 + méthode / brouillon"), ("V4 · V5", "corrigé Ex.3 : compare ta copie"), ("Bilan", "note tes oublis → relis C / M")], dark=(0,), per_row=4)}
{T(["Ex.", "Points", "Nouveauté par rapport à 2026-27", "Sujet", "Corrigé"], [
 ["1", "4", "4 nouvelles situations : d'autres concepts que 2026-27", "V1", "V3"],
 ["2", "6", "tableau de <b>changements</b> + règle d'enregistrement en 24 h", "V1", "V3"],
 ["3", "10", "cas LogiTrans : incidents, change, continuité, alertes, dispo", "V2", "V4-V5"]], [8, 10, 52, 14, 16])}
{RESUME([
 "Même moule que l'examen 2026-27 : mêmes points, mêmes types de questions, autres données.",
 "Ex.2 : compare chaque ligne du tableau à la <b>règle écrite</b> au-dessus ; le type de change change la règle.",
 "Ex.3 : chaque bloc contient un piège (lis la liste en bas de V2 avant de commencer).",
 "Fais le calcul de disponibilité et les écarts RTO / RPO <b>au brouillon</b> avant de rédiger.",
 "Une valeur conforme (dans un bloc) doit être <b>citée</b> comme conforme.",
 "Le rapport (6 pts) suit le même plan que X6-X7 et B5-B7."])}
{PIEGES(["Lis le <b>type</b> de change avant d'appliquer une règle.", "Avant d'écrire « aucun Problem », vérifie dans l'énoncé.", "Un incident le lendemain d'un change = lien <b>à investiguer</b>, pas prouvé."])}
<p>{REF("V1", "sujet")} {REF("VS1", "méthode")} {REF("V3")} {REF("V5", "rapport")}</p>
{KEY("Mets un chrono de 2 h, range ce document, et fais V1-V2 comme le jour J (dimanche 20/12, 10h30).")}
""")

add("V1", "V · Sujet probable — version 2", "Énoncé — Ex.1 (4 pts) · Ex.2 (6 pts)", f"""
<p class="xs muted">Sujet d'entraînement généré à partir du moule de la prof (A3) : mêmes structure, barème et pièges, autres variantes. 2 h, sans documents : fais-le chronométré avant de lire V3-V5.</p>
<div class="box"><div class="bt">Exercice 1 (4 points)</div>
{OL(["Une application bancaire mobile est disponible 99,99 % du temps et très rapide, mais elle ne permet pas les virements internationaux que les clients réclament. Identifier la composante concernée entre Utility et Warranty et justifier. (1 pt)",
 "La DSI veut remplacer entièrement son outil de gestion des tickets, alors que la base de connaissances et le portail utilisateurs sont très appréciés. Identifier le principe directeur à appliquer et expliquer. (1 pt)",
 "Le Service Desk et l'équipe infrastructure travaillent séparément : les informations sur les incidents en cours ne sont pas partagées et les utilisateurs ne sont pas informés. Identifier un principe directeur et une dimension concernés. Justifier. (1 pt)",
 "Les serveurs d'une application critique arrivent en fin de support constructeur et aucune supervision n'est en place. Identifier la dimension principalement concernée et citer une preuve que l'auditeur pourrait examiner. (1 pt)"])}</div>
<div class="box"><div class="bt">Exercice 2 (6 points)</div>
<p class="sm">Une entreprise utilise une application critique de paie. Procédure interne : <b>tout changement normal doit être autorisé par le CAB, testé et disposer d'un plan de retour arrière ; tout changement urgent doit être enregistré dans les 24 h</b>.</p>
{T(["Change", "Type", "Autorisation", "Test", "Rollback", "CI lié", "Remarque"], [
 ["CHG201", "Normal", "CAB", "Oui", "Oui", "Oui", "—"],
 ["CHG202", "Normal", "CAB", "Non documenté", "Oui", "Non", "—"],
 ["CHG203", "Urgent", "E-mail du DSI après mise en prod", "Non", "Non", "Non", "Enregistré 6 jours après la mise en production"],
 ["CHG204", "Standard", "Préautorisé", "—", "Oui", "Oui", "Redémarrage planifié hebdomadaire"],
 ["CHG205", "Normal", "CAB", "Oui", "Non", "Oui", "INC910 (paie bloquée) ouvert le lendemain"]], [10, 10, 22, 12, 10, 8, 28])}
<p class="sm"><b>Information recueillie :</b> le responsable des changements indique que les changements urgents « sont validés oralement par le DSI et enregistrés quand l'équipe a le temps ».</p>
{OL(["Identifier quatre observations ou points d'attention. (2 pts)",
 "Choisir deux observations : risque associé, contrôle attendu, preuve complémentaire. (2 pts)",
 "Formuler un constat d'audit uniquement pour un élément dont les preuves permettent de confirmer un écart. (1 pt)",
 "Proposer un test d'audit permettant de vérifier que tous les changements mis en production sont enregistrés et autorisés. (1 pt)"])}</div>
""")

add("V2", "V · Sujet probable — version 2", "Énoncé — Ex.3 étude de cas LogiTrans (10 pts)", f"""
<p class="sm"><b>Contexte :</b> LogiTrans exploite une plateforme de suivi des livraisons utilisée par ses chauffeurs et ses clients professionnels ; elle est considérée comme un <b>service critique</b>.</p>
<p class="sm"><b>Exigences et règles internes :</b> prise en charge des incidents critiques : <b>15 min</b> maximum · résolution des incidents critiques : <b>2 h</b> maximum · disponibilité mensuelle : <b>99,9 %</b> · <b>RTO 2 h, RPO 1 h</b> · tout changement en production doit être <b>testé</b> et disposer d'un <b>plan de retour arrière</b>.</p>
<p class="sm"><b>Incidents examinés :</b></p>
{T(["Ticket", "Priorité", "Prise en charge", "Résolution", "Réouvertures", "Réaffectations"], [
 ["INC801", "Critique", "12 min", "1 h 40", "0", "1"], ["INC802", "Critique", "35 min", "3 h 10", "1", "5"], ["INC803", "Haute", "25 min", "3 h 00", "0", "2"],
 ["INC804", "Critique", "14 min", "2 h 25", "0", "3"], ["INC805", "Moyenne", "40 min", "6 h 00", "1", "2"]])}
<p class="sm"><b>Changement :</b> CHG310 (modification de la configuration du serveur de cartographie) : Change Record présent, autorisé, tests réalisés, <b>aucun plan de retour arrière</b> ; mis en production un vendredi à 19 h. INC802 est survenu le samedi matin.</p>
<p class="sm"><b>Continuité :</b> lors du dernier test de reprise, le service a été rétabli en <b>2 h 40</b> ; les données restaurées dataient de <b>45 min</b> avant l'arrêt simulé.</p>
<p class="sm"><b>Monitoring et disponibilité :</b> des alertes « disque du serveur de base de données &gt; 90 % » ont été émises pendant 4 jours et acquittées sans commentaire ; un Problem a été ouvert mais est « en attente » depuis 3 semaines ;</p>
<p class="sm">une interruption de <b>50 min</b> est survenue un lundi matin, au moment du départ des tournées ; la disponibilité mensuelle calculée est de <b>99,93 %</b>.</p>
<div class="box"><div class="bt">Travail demandé</div>
{OL(["Identifier au moins six pratiques ITIL concernées par cette situation. (1,5 pt)",
 "Identifier cinq observations ou points d'attention pertinents. Attention : une observation ne constitue pas automatiquement un constat d'audit. (2,5 pts)",
 "Choisir deux observations et rédiger un extrait structuré de rapport d'audit : mission et objectif · périmètre · pour chaque observation : critère, preuve, constat pouvant être confirmé, risque, recommandation · actions prioritaires · conclusion générale. (6 pts)"])}</div>
{KEY("Pièges plantés (à repérer avant de lire le corrigé) : 1 délai OK sur 2 · une valeur de continuité conforme · un Problem qui existe · un incident « Moyenne » · un « le samedi » · une dispo ≥ 99,9 % douteuse.")}
""")

add("VS1", V_G, "Méthode V1-V2 + brouillon à remplir (sans réponse)", f"""
{METHODE([
 "<b>Ex.1</b> : souligne le mot-signal (« mais elle ne permet pas », « remplacer entièrement », « séparément », « fin de support ») → décodeur M1.",
 "<b>Ex.2</b> : écris la règle en haut du brouillon (normal = CAB + test + rollback ; urgent = enregistré en 24 h). Pour chaque change, coche ce qui manque.",
 "<b>Ex.2</b> : regarde le <b>type</b> avant de juger : un change standard suit-il la même règle qu'un normal ?",
 "<b>Ex.2</b> : « non documenté » = preuve absente → confirmé ou à vérifier ? L'entretien confirme-t-il une pratique ?",
 "<b>Ex.2 Q4</b> : test en 2 sens : déploiements → Change Records, puis Change Records → déploiements.",
 "<b>Ex.3</b> : remplis les tableaux ci-dessous avant d'écrire. Puis choisis 2 observations confirmables pour le rapport."])}
{T(["Change", "Règle applicable", "Autorisation OK ?", "Test OK ?", "Rollback OK ?", "Statut"], [
 ["CHG201", B_, B_, B_, B_, B_], ["CHG202", B_, B_, B_, B_, B_], ["CHG203", B_, B_, B_, B_, B_], ["CHG204", B_, B_, B_, B_, B_], ["CHG205", B_, B_, B_, B_, B_]], [14, 22, 17, 14, 15, 18])}
{CALC([("Délai CHG203", f"enregistré 6 jours après · règle 24 h = 1 jour → dépassement {B_} jours"),
 ("Incidents", f"INC802 : 35 − 15 = {B_} min · 3 h 10 − 2 h = {B_} · INC804 : 2 h 25 − 2 h = {B_}"),
 ("RTO / RPO", f"2 h 40 − 2 h = {B_} · 45 min ≤ 1 h ? oui / non"),
 ("Indispo max", f"43 200 × (100 − 99,9) ÷ 100 = {B_} min · arrêt réel 50 min"),
 ("Dispo réelle", f"(43 200 − 50) ÷ 43 200 × 100 = {B_} % · annoncé 99,93 % → cohérent ?")], "Calculs LogiTrans — à remplir")}
<p>{REF("V3")} {REF("V4")} {REF("V5", "rapport")}</p>
""")

add("V3", "V · Sujet probable — version 2", "Corrigé — Ex.1 (4 situations)", f"""
<div class="q">1. Application bancaire très disponible et rapide, mais sans virements internationaux <span class="pts">1 pt</span></div>
{ANS("<b>Utility</b> (« fit for purpose » = fait ce dont on a besoin)", "Le service fonctionne bien (warranty : disponibilité, performance) mais ne fait pas ce dont les clients ont besoin (fit for purpose).")}
<div class="q">2. Remplacer tout l'outil de tickets alors que base de connaissances et portail sont appréciés <span class="pts">1 pt</span></div>
{ANS("<b>Start where you are</b> (partir de l'existant)", "Analyser l'existant, conserver ce qui fonctionne (base de connaissances, portail) au lieu de tout remplacer ; ne changer que ce qui ne crée pas de valeur.")}
<div class="q">3. Service Desk et infrastructure travaillent séparément, information non partagée <span class="pts">1 pt</span></div>
{ANS("<b>Collaborate and promote visibility</b> + dimension <b>Organizations and People</b>", [
 "Principe : partager l'information, impliquer, informer les utilisateurs.",
 "Dimension Organizations and People : communication, rôles, culture de silos — ou Value Streams and Processes (coordination entre équipes)."])}
<div class="q">4. Serveurs en fin de support constructeur, aucune supervision <span class="pts">1 pt</span></div>
{ANS("Dimension <b>Information and Technology</b>", [
 "Infrastructure obsolète, absence d'outil de supervision.",
 "<b>Preuve :</b> inventaire / CMDB avec dates de fin de support, contrats de maintenance, configuration de l'outil de supervision (ou son absence)."])}
{KEY("Même gabarit qu'en X1 : « [Concept]. Justification : [définition en 1 phrase] + [mot de l'énoncé]. »")}
<p>Suite : {REF("V3B", "corrigé Ex.2")}</p>
""")

add("V3B", "V · Sujet probable — version 2", "Corrigé — Ex.2 changements (suite)", f"""
<div class="q">Ex.2 — Q1 observations <span class="pts">2 pts</span></div>
{OL(["<b>CHG203</b> (urgent) : enregistré 6 jours après la mise en production (règle : 24 h), autorisation a posteriori par e-mail, ni test, ni rollback, ni CI lié.<br>→ l'entretien confirme une pratique habituelle.",
 "<b>CHG205</b> : changement normal sans plan de retour arrière (règle non respectée) ; INC910 le lendemain → lien <b>à investiguer</b>.",
 "<b>CHG202</b> : test « non documenté » et aucun CI lié → absence de preuve du test : <b>à vérifier</b> ; traçabilité CI incomplète.",
 "<b>Points conformes</b> : CHG201 complet ; CHG204 standard préautorisé (pas de CAB requis) → ne pas le citer comme écart."])}
<div class="q">Q2. Risque · contrôle · preuve <span class="pts">2 pts</span></div>
{PR("CHG203 — changement urgent enregistré tard", [
 ("Risque", "Changement non maîtrisé sur la paie : erreurs de paie, impossibilité de revenir en arrière, pas de traçabilité."),
 ("Contrôle", "Procédure d'emergency change : validation par un ECAB (comité d'urgence) ou une personne désignée, enregistrement ≤ 24 h, revue a posteriori."),
 ("Preuve", "E-mail du DSI · journaux de déploiement · historique du Change Record.")])}
{PR("CHG205 — changement sans rollback", [
 ("Risque", "Incident sans retour arrière possible, arrêt de la paie."),
 ("Contrôle", "Rollback obligatoire avant autorisation CAB (checklist)."),
 ("Preuve", "Ticket INC910 et son analyse · journaux · PV du CAB.")])}
<div class="q">Q3. Constat (confirmé) <span class="pts">1 pt</span></div>
{ANS("Constat retenu : <b>CHG203 enregistré 6 jours après la mise en production</b>", "<u>Le changement urgent CHG203 a été enregistré six jours après sa mise en production, au lieu de 24 heures selon la procédure interne, et ne comporte ni test, ni plan de retour arrière, ni lien avec un CI ; l'entretien avec le responsable des changements confirme que les changements urgents sont enregistrés a posteriori sans délai défini.</u>")}
<div class="q">Q4. Test d'audit <span class="pts">1 pt</span></div>
{PR("Test — tous les changements en production sont enregistrés et autorisés", [
 ("Population", "Extraire des <b>journaux de déploiement</b> (outil de mise en production / serveurs) tous les déploiements du trimestre."),
 ("Sens 1", "Rapprocher chaque déploiement d'un Change Record autorisé (date d'autorisation antérieure à la mise en production, sauf urgence enregistrée ≤ 24 h)."),
 ("Sens 2", "Inversement, vérifier que chaque change clôturé correspond à un déploiement."),
 ("Critère", "100 % des déploiements rattachés à un change autorisé ; écarts quantifiés.")])}
""")

add("V4", "V · Sujet probable — version 2", "Corrigé — Ex.3 lecture · Q1 pratiques · Q2 observations", f"""
{T(["Donnée", "Analyse", "Statut"], [
 ["INC801", "12 min / 1 h 40 ≤ 15 min / 2 h", "Conforme"],
 ["INC802", "35 min (+20) / 3 h 10 (+1 h 10) ; 1 réouverture, 5 réaffectations", "<b>Écart</b> double"],
 ["INC804", "PEC 14 min OK · résolution 2 h 25 (+25 min)", "<b>Écart</b> résolution seule"],
 ["INC803 / 805", "Haute / Moyenne : aucun objectif défini", "À vérifier"],
 ["CHG310", "Autorisé, testé, <b>sans rollback</b> (règle) ; vendredi 19 h ; INC802 le samedi", "<b>Écart</b> confirmé ; lien à investiguer"],
 ["Continuité", "2 h 40 &gt; RTO 2 h (+40 min) · 45 min ≤ RPO 1 h", "RTO <b>KO</b> · RPO <b>OK</b>"],
 ["Alertes disque", "&gt; 90 % pendant 4 jours, acquittées sans commentaire", "Écart de traçabilité"],
 ["Problem", "Ouvert (bien) mais « en attente » depuis 3 semaines", "Suivi insuffisant"],
 ["Dispo", "50 min ⇒ ≈ 99,88 % en 24/7 ; 99,9 % tolère 43,2 min ; annoncé 99,93 %", "Calcul <b>à vérifier</b>"]], [16, 58, 26])}
<p class="sm"><b>Q1 · pratiques (≥ 6) :</b> Incident Management · Service Desk · Service Level Management · Change Enablement · Service Continuity Management · Monitoring and Event Management · Problem Management · Capacity and Performance Management · Availability Management.</p>
<div class="q">Q2 · cinq observations</div>
{OL(["<b>Incidents critiques</b> : 2 sur 3 dépassent au moins un délai (INC802 les deux ; INC804 la résolution) ; INC802 rouvert et réaffecté 5 fois.",
 "<b>Change sans retour arrière</b> : CHG310 mis en production sans plan de rollback, contrairement à la règle ; INC802 le lendemain (lien à investiguer).",
 "<b>RTO non atteint</b> lors du dernier test (2 h 40 pour 2 h) ; le RPO est respecté (45 min pour 1 h).",
 "<b>Alertes disque acquittées sans commentaire</b> et Problem en attente depuis 3 semaines → risque de saturation non traité.",
 "<b>Interruption de 50 min</b> au départ des tournées et disponibilité annoncée (99,93 %) incohérente avec un calcul 24/7 (≈ 99,88 %) → méthode à vérifier ; impact métier élevé."])}
{KEY("Variante clé : ici le RPO est CONFORME et un Problem EXISTE — le citer, c'est montrer que tu lis vraiment les données.")}
""")

add("V5", "V · Sujet probable — version 2", "Corrigé — Ex.3 Q3 rapport (condensé)", f"""
{PR("Cadrage du rapport — LogiTrans", [
 ("Mission et objectif", "Évaluer si la gestion des incidents, des changements, de la continuité et de la supervision de la plateforme critique de suivi des livraisons de LogiTrans permet de respecter les exigences internes :<br>15 min / 2 h / 99,9 % / RTO 2 h – RPO 1 h / test et rollback obligatoires."),
 ("Périmètre", "INC801-805 · CHG310 · dernier test de reprise · alertes et Problem associés · rapport de disponibilité.")])}
{PR("Observation 1 — Changement sans plan de retour arrière", [
 ("Critère", "Tout changement en production doit être testé et disposer d'un plan de retour arrière."),
 ("Preuve", "Change Record CHG310 (autorisé, testé, rollback absent), mise en production vendredi 19 h."),
 ("Constat", "<u>Le changement CHG310 a été mis en production sans plan de retour arrière, contrairement à la règle interne.</u> (Le lien avec INC802 survenu le lendemain reste à investiguer.)"),
 ("Risques", "Incident prolongé sans possibilité de revenir à l'état stable · indisponibilité du suivi des livraisons."),
 ("R1", "Rendre le plan de rollback <b>bloquant</b> pour l'autorisation CAB<br>· éviter les mises en production en fin de semaine sans astreinte<br>· analyser le lien CHG310 / INC802.")])}
{PR("Observation 2 — Objectif de reprise non atteint", [
 ("Critère", "RTO 2 h, RPO 1 h."),
 ("Preuve", "Rapport du dernier test de reprise : rétablissement en 2 h 40, données de 45 min avant l'arrêt."),
 ("Constat", "<u>Le dernier test de reprise n'a pas permis de respecter le RTO (2 h 40 au lieu de 2 h, soit 40 min de dépassement) ; le RPO a en revanche été respecté (45 min pour 1 h).</u>"),
 ("Risques", "Interruption prolongée après sinistre · tournées bloquées · pénalités clients."),
 ("R2", "Analyser les étapes de restauration les plus longues · automatiser la reprise · retester à une date fixée et suivre jusqu'à conformité.")])}
<p>Suite : {REF("V5B", "actions + conclusion")}</p>
""")

add("V5B", "V · Sujet probable — version 2", "Corrigé — Ex.3 Q3 actions + conclusion (suite)", f"""
{H("Actions prioritaires")}
{T(["Action prioritaire", "Priorité", "Responsable", "Échéance"], [
 ["Rollback bloquant pour l'autorisation des changements", "Haute", "Change Manager / CAB", "≤ 1 mois"],
 ["Réduire le temps de reprise, nouveau test", "Haute", "Responsable continuité", "≤ 3 mois"],
 ["Escalade et règles d'affectation des incidents critiques", "Haute", "Incident Manager", "≤ 1 mois"],
 ["Traitement tracé des alertes ; débloquer le Problem disque", "Haute", "Supervision / Problem Manager", "Immédiat"]], [48, 12, 24, 16])}
{PR("Conclusion générale", [
 ("Cadre existant", "LogiTrans dispose d'un cadre (exigences, Change Records autorisés et testés, test de reprise réalisé, Problem ouvert)."),
 ("Niveau de maîtrise", "Mais la maîtrise reste <b>partielle</b> pour un service critique : changement sans retour arrière, RTO non atteint, incidents critiques hors délais."),
 ("Priorités", "Les actions prioritaires et un suivi formalisé sont nécessaires."),
 ("Réserve", "La cohérence du calcul de disponibilité et le lien CHG310 / INC802 doivent être vérifiés.")])}
{KEY("Même plan que X6-X7 et B5-B7 : Mission · Périmètre · 2 observations (critère, preuve, constat, risque, reco) · Actions · Conclusion.")}
""")

# ============================================================ index (keyword → codes)
INDEX = [
 ("Définitions / lexique", "L1-L3B"), ("Glossaire", "L1-L3B"),
 ("Analyse de cause (RCA)", "C4 B1"), ("Assurance raisonnable", "D1"), ("AssurPlus", "A1 D6"), ("Autorisation (change)", "C5 B4"),
 ("Availability Management", "C7"), ("BIA", "C8"), ("BPMN", "D7"), ("Calcul disponibilité", "D6 B3"),
 ("Capacity & Performance", "C7 F3"), ("Chaîne de raisonnement", "C1"), ("Change Enablement", "C5 B1"), ("Checklist copie", "G3"),
 ("CI / CMDB / CMS", "C5 E1 E1B"), ("Classification incidents", "E1 F4"), ("COBIT / ISO", "D1"), ("Co-création", "D3"),
 ("Compte orphelin", "F2"), ("Conclusion (modèle)", "B7 C1"), ("Constat (rédiger)", "C1 D2"), ("Continuité (RTO/RPO)", "C8 D6 B6"),
 ("Contrôles P/D/C", "D1 C8 C8B"), ("Dimensions (4)", "D4"), ("Emergency change", "C5 F1"), ("Escalade", "C3 B6"),
 ("Event (types)", "C6"), ("Ex.2 examen", "B1 B2"), ("Ex.3 TravelNow", "B3-B7"), ("GLPI", "D7"),
 ("Gouvernance (EDM)", "D5"), ("Incident Management", "C3"), ("Incident→Problem→Change", "B1 D7"), ("Known Error", "C4"),
 ("Méthodologie", "C2"), ("Monitoring & Event", "C6"), ("MTBF / MTRS", "D6 C7"), ("Output / Outcome", "D3"),
 ("PESTLE", "D4"), ("Phases d'audit", "D2"), ("Plan d'action", "B7 C2"), ("Points forts", "B5"),
 ("Preuves (banque)", "C8B"), ("Principes (7)", "D4"), ("Priorité impact×urgence", "C3 E2"), ("Problem Management", "C4"),
 ("Rapport (squelette)", "C2"), ("Recommandation", "C1"), ("Risques (banque)", "C8"), ("Service (définition)", "D3"),
 ("Service Desk", "C3"), ("Service Level (SLA)", "C6"), ("Service Request", "C4 E2 E2B"), ("SIPOC", "D7 E3"),
 ("SVC (6 activités)", "D5"), ("SVS", "D5"), ("Temps (gestion)", "A1"), ("Ticket (rédiger)", "E2"),
 ("Tickets 20 (UCI)", "E4"), ("Types d'audit", "D1"), ("Types de changes", "C5 F4"), ("Types de constatations", "C1"),
 ("Utility / Warranty", "D3 X1 M1"), ("Vrai / faux", "G3"), ("Workaround", "C4 B2"),
 ("Examen final 2026-27", "X1-X7"), ("NeoMarket", "X4-X7"), ("Moule de la prof", "A2 A3"), ("Sujet probable v2", "V1-V5B"),
 ("Accès privilégié", "C9 X6B X7 C10"), ("Double validation", "C9 X6B X7"), ("Information Security", "C9"), ("Supplier Management", "C9 X1"),
 ("Fournisseur Cloud", "X1 C9"), ("Test d'audit (concevoir)", "C10 X3B"), ("Fiabilité CMDB", "X3B C10"), ("Observation vs constat", "X5 A3"),
 ("Décodeur situation → concept", "M1"), ("Mémo par cœur", "M2"), ("Matrice de priorité", "M2 X2"), ("Mnémotechniques", "M2"),
 ("Optimize and automate", "X1 M1"), ("Start where you are", "M1 V3"), ("Engage", "X1 M1"), ("LogiTrans", "V2 V4 V5"),
 ("Changes (tableau)", "V1 V3B"), ("Emergency change tardif", "V3B"), ("RTO KO / RPO OK", "V4 V5"), ("Disponibilité piège", "A3 X4 V4"),
 ("Résumés (x0)", "A0 X0 M0 B0 C0 D0 E0 F0 G0 V0"), ("Sujets sans réponse (xS)", "XS1 BS1 ES1 FS1 GS1 VS1"),
 ("Calculs pas à pas", "D0 D0B M0 C0"), ("Brouillon à remplir", "XS4 BS3 VS1"), ("Taux d'écart (x sur n)", "C0 C10"),
 ("Indispo max (formule)", "M0 D0 D6"), ("MTRS (calcul)", "D0B"), ("Sujet 2026-27 (sans réponse)", "XS1-XS4 XS2B"),
 ("Sujet TravelNow (sans réponse)", "BS1-BS3"), ("Sujets des TD", "ES1-ES3"), ("Questions sans réponse", "GS1 GS2"),
]

DOC.index = INDEX

# ---- ordre d'impression : chaque sujet est suivi directement de son corrigé
DOC.arrange("XS1", "X1", "XS2", "XS2B", "X2", "X3", "X3B", "XS3", "XS4", "X4", "X5", "X6", "X6B", "X7")
DOC.arrange("BS1", "B1", "B2", "BS2", "BS3", "B3", "B4", "B5", "B6", "B7")
DOC.arrange("ES1", "E1", "E1B", "ES2", "E2", "E2B", "ES3", "E3", "E4", "E4B")
DOC.arrange("FS1", "F1", "FS2", "F2", "FS2B", "F3", "FS3", "F4")
DOC.arrange("GS1", "G1", "G3", "GS2", "G2")
DOC.arrange("V1", "V3", "V3B", "V2", "VS1", "V4", "V5", "V5B")
