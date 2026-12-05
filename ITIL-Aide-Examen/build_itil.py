# -*- coding: utf-8 -*-
"""Aide-mémoire autorisé — Audit des SI / ITIL. A4 paysage = 2 pages A5. Noir & blanc."""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "ITIL_Audit_SI_Aide_Examen.pdf"

# ============================================================ helpers
def T(headers, rows, w=None, cls="t"):
    cols = "".join(f'<col style="width:{x}%">' for x in w) if w else ""
    th = "".join(f"<th>{h}</th>" for h in headers)
    trs = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<table class="{cls}"><colgroup>{cols}</colgroup><tr>{th}</tr>{trs}</table>'


def BOX(title, body, cls=""):
    return f'<div class="box {cls}"><div class="bt">{title}</div>{body}</div>'


def UL(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def OL(items):
    return "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"


def H(t):
    return f"<h3>{t}</h3>"


def KEY(t):
    return f'<div class="key">{t}</div>'


def CHAIN(rows):
    return '<div class="chain">' + "".join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in rows) + "</div>"


def PR(name, d):
    """Fiche pratique compacte."""
    rows = "".join(f'<tr><th>{k}</th><td>{v}</td></tr>' for k, v in d)
    return f'<div class="prac"><div class="pn">{name}</div><table>{rows}</table></div>'


# ============================================================ CSS
CSS = r"""
@page{size:A4 landscape;margin:0}
*{box-sizing:border-box}
html,body{margin:0;padding:0;background:#fff;color:#000;font-family:"Segoe UI",Arial,sans-serif;font-size:7.9pt;line-height:1.3;
 -webkit-print-color-adjust:exact;print-color-adjust:exact;font-feature-settings:"cv11","ss01"}
.sheet{width:297mm;height:210mm;display:flex;page-break-after:always;break-after:page;position:relative;overflow:hidden}
.sheet:after{content:"";position:absolute;left:148.5mm;top:6mm;bottom:6mm;border-left:.5pt dashed #999}
.p{width:148.5mm;height:210mm;position:relative;overflow:hidden}
.in{position:absolute;top:13mm;left:8.5mm;right:8.5mm;bottom:10mm;overflow:hidden}
.tab{position:absolute;top:6mm;right:8.5mm;height:9mm;min-width:13mm;padding:0 2.4mm;background:#000;color:#fff;font-weight:900;
 font-size:15pt;letter-spacing:-.02em;display:flex;align-items:center;justify-content:center;border-radius:1.2mm}
.ptitle{position:absolute;top:6mm;left:8.5mm;right:26mm;height:9mm;display:flex;align-items:center;font-weight:700;font-size:10.4pt;
 letter-spacing:-.01em;border-bottom:1.6pt solid #000;white-space:nowrap;overflow:hidden}
.ptitle small{font-weight:600;color:#444;font-size:7pt;letter-spacing:.06em;text-transform:uppercase;margin-right:2mm}
.in{top:17.5mm}
.foot{position:absolute;bottom:4.5mm;left:8.5mm;right:8.5mm;display:flex;justify-content:space-between;font-size:6.4pt;color:#555;
 border-top:.4pt solid #bbb;padding-top:1mm}
.foot b{color:#000;font-size:8pt}
h3{font-size:8.6pt;font-weight:700;margin:2.2mm 0 1mm;padding:.5mm 1.6mm;background:#e8e8e8;border-left:2.4pt solid #000;letter-spacing:-.005em}
h3:first-child{margin-top:0}
p{margin:0 0 1.2mm}
ul,ol{margin:0 0 1.2mm;padding-left:4mm}
li{margin:0 0 .35mm}
b{font-weight:700}
.muted{color:#444}
.sm{font-size:7.2pt}
.xs{font-size:6.6pt}
table.t{width:100%;border-collapse:collapse;margin:0 0 1.4mm;font-size:7.3pt;line-height:1.25}
table.t th{background:#000;color:#fff;font-weight:700;text-align:left;padding:.7mm 1.2mm;font-size:6.9pt}
table.t td{border:.4pt solid #888;padding:.6mm 1.2mm;vertical-align:top}
table.t tr:nth-child(odd) td{background:#f4f4f4}
.box{border:.9pt solid #000;border-radius:1mm;padding:1.3mm 2mm;margin:0 0 1.6mm}
.box .bt{font-weight:700;font-size:7.2pt;text-transform:uppercase;letter-spacing:.06em;margin-bottom:.6mm}
.box.g{background:#efefef;border-color:#efefef}
.box.k{background:#000;color:#fff;border-color:#000}
.box.d{border-style:dashed}
.key{border:1.4pt solid #000;padding:1.1mm 2mm;margin:1mm 0 1.6mm;font-weight:700;font-size:7.8pt}
.key:before{content:"À RETENIR";font-weight:900;font-size:6.4pt;letter-spacing:.08em;background:#000;color:#fff;padding:.2mm 1.2mm;margin-right:1.6mm;border-radius:.6mm;vertical-align:.2mm}
.chain{display:grid;grid-template-columns:repeat(7,1fr);gap:.6mm;margin:0 0 1.6mm}
.chain div{border:.8pt solid #000;padding:.8mm;text-align:center;font-size:6.5pt;line-height:1.15}
.chain div b{display:block;font-size:7pt}
.chain div:nth-child(odd){background:#e8e8e8}
.prac{border:.9pt solid #000;margin:0 0 1.8mm;border-radius:1mm;overflow:hidden}
.prac .pn{background:#000;color:#fff;font-weight:700;font-size:8.2pt;padding:.7mm 2mm}
.prac table{width:100%;border-collapse:collapse;font-size:7.2pt;line-height:1.25}
.prac th{width:19mm;text-align:left;vertical-align:top;padding:.6mm 1.4mm;background:#ececec;font-weight:700;font-size:6.8pt;border-top:.4pt solid #aaa}
.prac td{padding:.6mm 1.4mm;border-top:.4pt solid #aaa;vertical-align:top}
.two{display:grid;grid-template-columns:1fr 1fr;gap:2.4mm}
.flow{display:flex;align-items:stretch;gap:0;margin:1mm 0 1.6mm}
.flow .st{flex:1;border:1.2pt solid #000;padding:1.2mm 1.4mm;font-size:6.9pt;line-height:1.22}
.flow .st b{display:block;font-size:8pt;margin-bottom:.6mm;text-transform:uppercase}
.flow .ar{width:7mm;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:13pt}
.flow .dec{font-size:6.2pt;text-align:center;line-height:1.1;padding:0 .5mm}
.ans{border-left:2.4pt solid #000;padding:.4mm 0 .4mm 2mm;margin:0 0 1.4mm}
.q{font-weight:700}
.pts{display:inline-block;border:.8pt solid #000;padding:0 1.2mm;font-size:6.6pt;font-weight:700;margin-left:1mm;border-radius:2mm}
.toc a{display:grid;grid-template-columns:11mm 1fr 8mm;align-items:baseline;padding:.22mm 0;font-size:7.2pt;line-height:1.12;border-bottom:.4pt dotted #999;color:#000;text-decoration:none}
.toc .c{font-weight:900;font-size:8.6pt}
.toc .n{text-align:right;font-weight:700}
.toc .grp{display:block;margin-top:.8mm;padding:.35mm 1.6mm;background:#000;color:#fff;font-weight:700;font-size:7.6pt;letter-spacing:.04em}
.idx{column-count:2;column-gap:4mm;font-size:7pt;line-height:1.28}
.idx div{break-inside:avoid;display:flex;justify-content:space-between;border-bottom:.3pt dotted #bbb;padding:.25mm 0}
.idx div b{font-weight:900}
.idx .L{font-weight:900;font-size:8pt;border-bottom:1pt solid #000;margin-top:.8mm}
.cb{display:inline-block;width:2.6mm;height:2.6mm;border:.8pt solid #000;vertical-align:-.3mm;margin-right:.8mm}
li:has(.cb){list-style:none;margin-left:-4mm;padding:.3mm 0}
.mark{font-weight:900;text-decoration:underline}
.ok{font-weight:700}
.ko{font-weight:900;text-decoration:underline}
"""

# ============================================================ PANELS (code, group, title, html)
P = []


def add(code, group, title, html):
    P.append((code, group, title, html))


# ------------------------------------------------------------------ A1 stratégie
add("A1", "A · Stratégie", "Comment la prof pense — et comment répondre", f"""
{H("1. Ce que l'examen recycle (vu dans les documents)")}
{T(["Examen", "Source quasi identique", "Aller à"], [
 ["Ex.2 Incident → Problem → Change (paiement / commandes, 4 pannes, redémarrage, admin modifie la config)", "Cours slide 149-152 (ERP) + Série 2 Ex.3B", "<b>B1-B2</b>"],
 ["Ex.3 TravelNow : objectifs 99,9 % / 15 min / 2 h / RTO 2 h / RPO 30 min + 4 blocs", "AssurPlus (énoncé+corrigé) + Série 2 Ex.4 + Ex.5", "<b>B3-B7</b>"],
 ["Ex.1 (probable) : questions de cours, classification, ticket, CMDB, type de change", "TD1, Série 2 Ex.1-2, slides", "<b>G1-G3, E1-E2</b>"]], [44, 38, 18])}
{H("2. Sa structure fixe d'étude de cas")}
<p><b>Objectifs chiffrés</b> (dispo, prise en charge, résolution, RTO, RPO) → <b>4 blocs de preuves</b> : (1) tableau d'incidents (+ escalade absente) (2) monitoring/capacité (alertes acquittées, pas de Problem, interruption) (3) changement (test / rollback / autorisation) (4) continuité (test de reprise vs RTO/RPO). <b>Ton travail = comparer chaque chiffre à son objectif.</b></p>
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
{H("5. Gestion du temps (2 h)")}
{T(["Ex.1 (5 pts)", "Ex.2 (5 pts)", "Ex.3 (10 pts)", "Relecture"], [["25 min", "25 min", "60 min (dont 35 min pour Q3)", "10 min"]])}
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

add("B1", "B · Correction de l'examen", "Ex.2 — Q1 flux + Q2 étapes attendues", f"""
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

add("B2", "B · Correction de l'examen", "Ex.2 — Q3 risques · Q4 contrôles · Q5 preuves", f"""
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

add("B3", "B · Correction de l'examen", "Ex.3 TravelNow — lire les données (brouillon)", f"""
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

add("B4", "B · Correction de l'examen", "Ex.3 — Q1 pratiques ITIL · Q2 observations", f"""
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

add("B5", "B · Correction de l'examen", "Ex.3 Q3 — extrait de rapport (1/3) cadrage", f"""
<p class="sm muted">Q3 <span class="pts">6,5 pts</span> — Choisir 2 observations : <b>(1) Incidents critiques / escalade</b> et <b>(2) Continuité RTO/RPO</b> (preuves chiffrées, aucun lien causal à supposer).</p>
<div class="box"><div class="bt">Rapport d'audit — Gestion opérationnelle de la plateforme TravelNow (extrait)</div>
<p><b>1. Mission et objectif.</b> À la demande de la direction, une mission d'audit ciblée a été réalisée sur la plateforme web de TravelNow, qui permet aux clients de rechercher, réserver et payer des billets de transport et qui est considérée comme un <b>service critique</b>. L'objectif est d'<b>évaluer si la gestion opérationnelle du service — incidents, supervision et capacité, changements et continuité — permet de respecter les objectifs de service définis</b> (disponibilité 99,9 %, prise en charge des incidents critiques en 15 min, résolution en 2 h, RTO 2 h, RPO 30 min) et de maîtriser les risques d'interruption.</p>
<p><b>2. Périmètre.</b></p>
{UL(["<b>Incident Management / Service Desk</b> : échantillon de 5 incidents (INC301 à INC305), délais, réouvertures, réaffectations, escalade ;",
 "<b>Monitoring, Capacity & Performance, Availability</b> : alertes et interruption de 65 min ;",
 "<b>Change Enablement</b> : changement de configuration mis en production la veille d'un incident ;",
 "<b>Service Continuity Management</b> : dernier test de reprise ;",
 "<b>Service Level Management</b> : respect des objectifs mensuels."])}
<p><b>Critères :</b> objectifs de service ci-dessus, procédure d'escalade des incidents critiques vers le responsable d'astreinte, procédure de gestion des changements, plan de continuité ; ITIL comme référentiel de bonnes pratiques.</p>
<p><b>Méthodologie :</b> analyse des tickets et de leurs historiques (horodatages, escalades), des journaux de supervision, du Change Record et du rapport du dernier test de reprise ; rapprochement des preuves avec les critères.</p></div>
{H("Points forts relevés (montre l'objectivité — bonus)")}
{UL(["Objectifs de service et de continuité <b>formalisés et mesurables</b> ;",
 "Incidents <b>enregistrés et horodatés</b> dans un outil (INC301 et INC305 traités dans les délais) ;",
 "Change Record <b>existant</b> avec <b>autorisation tracée</b> dans l'outil ; test de reprise <b>effectivement réalisé</b>."])}
""")

add("B6", "B · Correction de l'examen", "Ex.3 Q3 — extrait de rapport (2/3) constats", f"""
<div class="box"><div class="bt">Observation retenue n°1 — Prise en charge et escalade des incidents critiques</div>
<p><b>Critère :</b> un incident critique doit être pris en charge en 15 min maximum et résolu en 2 h maximum ; en cas de dépassement, il doit être escaladé vers le responsable d'astreinte.</p>
<p><b>Preuves :</b> INC302 : PEC 28 min, résolution 3 h 20, 1 réouverture, 4 réaffectations. INC304 : PEC 32 min, résolution 4 h 00, 1 réouverture, 5 réaffectations. Aucune trace d'escalade dans leur historique. INC301 (10 min / 1 h 35) respecte les objectifs.</p>
<p><b>Constat d'audit :</b> <u>Sur les trois incidents critiques de l'échantillon, deux (INC302 et INC304) ont dépassé à la fois le délai de prise en charge de 15 minutes et le délai de résolution de 2 heures, sans qu'aucune trace d'escalade vers le responsable d'astreinte n'apparaisse dans leur historique.</u> <i>(Non-conformité majeure : service critique.)</i></p>
<p><b>Risques :</b> mobilisation tardive des équipes compétentes ; prolongation de l'indisponibilité de la réservation et du paiement ; perte de chiffre d'affaires et insatisfaction client ; non-respect des engagements de service ; résolutions instables (réouvertures).</p>
<p><b>Recommandation R1 :</b> mettre en place un <b>contrôle automatique du délai de prise en charge</b> des incidents critiques avec <b>escalade automatique</b> vers l'astreinte au-delà de 15 min ; revoir les règles de routage pour réduire les réaffectations ; réaliser une <b>revue mensuelle</b> des incidents critiques hors objectifs et des réouvertures.</p></div>
<div class="box"><div class="bt">Observation retenue n°2 — Respect des objectifs de continuité</div>
<p><b>Critère :</b> le plan de continuité fixe un RTO de 2 h et un RPO de 30 min pour la plateforme.</p>
<p><b>Preuves :</b> rapport du dernier test de reprise : service rétabli en 3 h 15 ; dernière sauvegarde exploitable datant de 1 h 10 avant l'arrêt.</p>
<p><b>Constat d'audit :</b> <u>Le dernier test de reprise n'a permis de respecter ni le RTO (3 h 15 au lieu de 2 h, soit 1 h 15 de dépassement) ni le RPO (1 h 10 de données potentiellement perdues au lieu de 30 min maximum).</u> <i>(Non-conformité majeure.)</i></p>
<p><b>Risques :</b> indisponibilité prolongée après un sinistre ; perte de réservations et de paiements supérieure au niveau accepté ; impact financier, juridique et d'image.</p>
<p><b>Recommandation R2 :</b> analyser les causes des écarts (durée de restauration, fréquence des sauvegardes) ; <b>augmenter la fréquence des sauvegardes</b> (≤ 30 min) ou mettre en place une réplication ; mettre à jour les procédures de reprise ; <b>retester</b> selon une périodicité définie et suivre les résultats jusqu'à conformité.</p></div>
""")

add("B7", "B · Correction de l'examen", "Ex.3 Q3 — extrait de rapport (3/3) actions + conclusion", f"""
{H("Actions prioritaires")}
{T(["Action", "Priorité", "Responsable", "Échéance"], [
 ["Escalade automatique des incidents critiques au-delà de 15 min", "Haute", "Incident Manager / Service Desk Manager", "Court terme (1 mois)"],
 ["Revue mensuelle des incidents critiques hors SLA, réouverts et réaffectés", "Haute", "Service Manager", "Mensuel"],
 ["Analyse des écarts RTO/RPO, ajustement sauvegardes / réplication", "Critique", "Responsable continuité / DSI", "Court terme"],
 ["Nouveau test de reprise, puis tests périodiques", "Haute", "Responsable continuité", "≤ 3 mois puis périodique"],
 ["Règles de traitement des alertes (commentaire + action obligatoires) et ouverture d'un Problem pour les alertes récurrentes", "Haute", "Équipe monitoring / Problem Manager", "Court terme"],
 ["Tests et plan de retour arrière obligatoires pour tout changement du service critique ; analyse du lien avec l'incident du lendemain", "Haute", "Change Manager", "Court terme"]], [48, 11, 24, 17])}
{H("Conclusion générale")}
<div class="box"><p>Les éléments examinés montrent que TravelNow dispose d'un cadre de gestion du service (objectifs formalisés, outil de tickets, Change Record, test de reprise réalisé). Toutefois, <b>le niveau de maîtrise du service reste insuffisant</b> au regard de sa criticité : deux incidents critiques sur trois ont dépassé les objectifs de prise en charge et de résolution sans escalade tracée, et le dernier test de reprise n'a respecté ni le RTO ni le RPO.</p>
<p>Ces écarts exposent la plateforme à des interruptions prolongées et à des pertes de données supérieures au niveau accepté. <b>La mise en œuvre prioritaire</b> des recommandations relatives à l'escalade des incidents critiques et à la continuité, complétée par un traitement tracé des alertes et un renforcement des tests de changement, permettra d'améliorer la maîtrise du service. <b>Un suivi formalisé du plan d'action</b> est recommandé.</p>
<p class="sm"><i>Certains éléments — notamment le lien entre le changement et l'incident du lendemain, et le mode de calcul de la disponibilité — nécessitent des vérifications complémentaires avant d'être qualifiés de constats.</i></p></div>
{KEY("Barème probable Q3 : mission+objectif · périmètre · 2 × (constat factuel + risque + recommandation) · actions prioritaires · conclusion. N'oublie aucun titre.")}
""")

# ------------------------------------------------------------------ C méthode + fiches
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
<p class="sm">Retard de rétablissement · prolongation de l'indisponibilité · impact métier / clients / chiffre d'affaires · non-respect des SLA · récurrence des incidents · perte de traçabilité · perte / corruption de données · changement échoué sans retour arrière · faille de sécurité · accès non autorisés · décisions fondées sur des données fausses (CMDB) · atteinte à l'image · non-conformité réglementaire.</p>
{H("Banque générique — Contrôles (P = préventif · D = détectif · C = correctif)")}
<p class="sm"><b>P</b> : matrice de priorisation, approbation avant changement/accès, tests, rollback, seuils d'alerte, moindre privilège, MFA. <b>D</b> : supervision, alertes de délai SLA, revue des tickets rouverts/réaffectés, rapprochement CMDB ↔ réel, revue des accès, logs. <b>C</b> : escalade, workaround, restauration de sauvegarde, rollback, blocage de compte, plan d'action.</p>
{H("Banque générique — Preuves")}
<p class="sm">Tickets + horodatages + historiques · procédures / politiques · SLA · Problem Records + RCA · Change Records / RFC + autorisations + tests + rollback + PIR · CMDB / fiches CI · logs / alertes / tableaux de bord · rapports de disponibilité / capacité · BIA, PCA/PRA, résultats de tests de reprise, journaux de sauvegarde · comptes rendus de revue · entretiens · enquêtes de satisfaction.</p>
""")

# ------------------------------------------------------------------ D cours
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
<p class="sm"><b>Techniques :</b> observation · entretien · analyse documentaire · analyse des traces et données · tests de contrôle (combinées pour <b>croiser les preuves</b>). <b>Tests</b> sur : application des procédures, autorisations, fiabilité des enregistrements, mécanismes de contrôle, traçabilité → comparer contrôle prévu ↔ fonctionnement réel. <b>Analyse des résultats</b> : identifier écarts, évaluer impact, criticité, prioriser.</p>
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
<p class="sm"><b>ITIL</b> = cadre de <b>bonnes pratiques</b> de gestion des services IT (ITSM) : concevoir, fournir, améliorer des services de qualité ; co-création de valeur ; compatible Agile, DevOps, Lean. <b>ITIL 4</b> : valeur, 4 dimensions, principes, SVS, pratiques, amélioration continue. <b>ITIL V5</b> = évolution (pas rupture) : produits et services numériques, Product and Service Lifecycle Model, expérience, durabilité, résilience, IA et automatisation.</p>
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
<p class="sm"><b>14 General Management</b> · <b>17 Service Management</b> · <b>3 Technical Management</b>. Pratique = ensemble de ressources organisationnelles pour réaliser un travail.<br><b>Les 11 à enjeux d'audit (cours) :</b> Service Desk · Incident · Problem · Service Request · Change Enablement · Service Configuration · Monitoring & Event · Service Level · Availability · Capacity & Performance · Service Continuity → fiches C3-C8.</p>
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
{T(["S", "I", "P", "O", "C"], [["Utilisateur · Outil de monitoring · Service Desk · Équipe technique", "Signalement · alerte technique · infos complémentaires · données techniques", "Enregistrer → Classifier → Prioriser → Affecter → Diagnostiquer → Résoudre → Clôturer", "Service rétabli · ticket documenté · historique des actions · infos de résolution", "Utilisateur · responsable du service · équipe métier · Service Desk"]])}
<p class="xs">Lecture audit : repérer acteurs, entrées à vérifier, résultats attendus, <b>points de contrôle</b>.</p>
{H("BPMN — déroulement détaillé")}
<p class="sm"><b>Événement</b> (début/fin) · <b>Activité/Task</b> · <b>Gateway</b> (décision) · <b>Sequence Flow</b> (ordre) · <b>Pool/Lane</b> (acteurs). <b>SIPOC = comprendre le périmètre ; BPMN = comprendre le fonctionnement.</b></p>
{H("Lire un processus avec le regard de l'auditeur")}
<p class="sm">Activités critiques · responsabilités et <b>séparation des rôles</b> · décisions à valider · contrôles prévus · preuves générées · étapes contournables · ruptures de traçabilité. Ex. <b>Clôture</b> : risque = clôture sans rétablissement réel ; contrôle = validation avant clôture ; preuves = solution, historique, validation utilisateur, horodatage.</p>
{H("Outils ITSM")}
<p class="sm"><b>GLPI</b> (open source : incidents, demandes, problèmes, changements, SLA, actifs, CMDB) · <b>ServiceNow</b> (ITSM complet, workflows, CMDB, automatisation) · <b>Jira Service Management</b> · <b>Freshservice</b>.</p>
{T(["GLPI — modules", "GLPI — statuts d'un ticket"], [["<b>Assets</b> (inventaire) · <b>Assistance</b> (tickets, problèmes, changements, plannings, stats) · <b>Management</b> (fournisseurs, contrats, budgets, documents) · <b>Tools</b> (projets, base de connaissances, rapports) · <b>Administration/Setup</b> (utilisateurs, profils, règles, notifications, SLA)", "<b>New</b> → <b>Processing (assigned / planned)</b> → <b>Pending</b> → <b>Solved</b> (solution proposée) → <b>Closed</b> (solution validée). Type : Incident ou Request."]])}
<p class="sm"><b>Traces d'un ticket = preuves :</b> date/heure de création · type · impact/urgence/priorité · demandeur · groupe/technicien affecté · historique des statuts · suivis/tâches · solution · dates de résolution et clôture · CI associé. <i>Une trace GLPI doit être analysée et corroborée avant de devenir une conclusion.</i></p>
""")

# ------------------------------------------------------------------ E corrigés TD
add("E1", "E · Corrigés des TD", "TD1 — Exercices 1 à 4 (corrigé officiel condensé)", f"""
{H("Ex.1 Université (Moodle, messagerie, Wi-Fi)")}
<p class="sm"><b>Objectif :</b> évaluer si les pratiques permettent un traitement efficace et traçable des incidents et demandes, une gestion des incidents récurrents, une clôture justifiée, des changements maîtrisés. <b>Périmètre :</b> Service Desk, tickets Moodle/messagerie/Wi-Fi, procédures, problèmes récurrents, changements, acteurs. <b>Pratiques :</b> Service Desk, Incident, Problem, Service Request, Change Enablement (+ Configuration). <b>Risques :</b> retard, mauvaise priorisation, perte de traçabilité, récurrence, clôture injustifiée, changement → nouvel incident, insatisfaction. <b>Preuves :</b> tickets, historiques, procédures, Problem Records, RFC, autorisations, horodatages, tableaux de bord.<br><b>Tests :</b> (1) priorité cohérente avec impact × urgence (2) incidents similaires → Problem ? (3) tickets clôturés : solution, traçabilité, justification (4) changements : demande, risque, autorisation, tests, vérification.</p>
{H("Ex.2 Classification")}
{T(["Cas", "Pratique", "Priorité", "Pourquoi"], [
 ["S1 enseignant ne peut plus accéder à Moodle", "Incident", "Modérée", "Service interrompu, 1 utilisateur"],
 ["S2 nouvel accès demandé", "Service Request", "Faible-modérée", "Demande normale, pas d'interruption"],
 ["S3 site indisponible, inscriptions, centaines d'utilisateurs", "Incident", "<b>Critique</b>", "Impact large + urgence forte"],
 ["S4 même panne BDD 3 fois en 2 semaines", "<b>Problem</b>", "Élevée", "Récurrence → analyse de cause"],
 ["S5 installer logiciel déjà approuvé", "Service Request", "Faible-modérée", "Demande standard"]], [38, 18, 15, 29])}
<p class="sm"><b>S3 :</b> risque = escalade tardive · contrôle = règles impact × urgence + seuils d'escalade · preuves = ticket, priorité, horodatages, procédure, historique d'escalade.</p>
{H("Ex.3 Nouveau serveur plateforme (week-end, pas de rollback, tests annoncés sans résultat, accord e-mail)")}
<p class="sm"><b>Normal Change</b> (ni routinier préautorisé, ni urgence). Risques : indisponibilité, perte de données, incompatibilité, performance, vulnérabilité, retour arrière impossible. Contrôles : RFC, risque/impact, autorisation, tests documentés, sauvegarde + rollback, communication, vérification. <b>Conclusion : non maîtrisé</b> — l'e-mail est une preuve partielle ; absence de rollback et de résultats de tests = lacunes.</p>
{H("Ex.4 CMDB (Ubuntu 22.04 déclaré / 24.04 réel)")}
<p class="sm"><b>Écart :</b> CI obsolète + change non lié au CI. Risques : analyse d'impact erronée, diagnostic moins fiable, décisions sur info obsolète, perte de traçabilité. <b>Contrôle :</b> MAJ du CI après tout changement + lien Change↔CI + rapprochement périodique. Preuves : fiche CI, historique, Change Record, config réelle, logs, outil de découverte. <b>Relations :</b> Moodle-APP <i>hébergée sur</i> SRV-MOODLE-01 · <i>dépend de</i> DB-MOODLE-01 · SRV <i>connecté via</i> SW-CORE-01 · flux <i>protégés par</i> FW-CAMPUS-01.</p>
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
<p class="sm"><b>Risque :</b> priorité sous-estimée / escalade tardive → arrêt prolongé des expéditions ; récurrence sans Problem (redémarrage = workaround). <b>Contrôle :</b> priorisation impact × urgence + escalade incident majeur + validation avant clôture. <b>Preuve :</b> historique horodaté du ticket + procédure de priorisation.</p>
{H("Ex.2 — Service Request (nouvelle responsable Achats)")}
<p class="sm"><b>Service Request</b> : demande normale et prévue, aucune interruption de service. <b>Ticket :</b> « Création compte ERP + accès module Achats + dossier partagé Achats — nouvelle responsable Achats » ; catégorie Gestion des accès / comptes ; impact faible (1 personne), urgence moyenne (date de prise de poste) ; affectation : administration ERP / gestion des identités.<br><b>Validations avant accès :</b> responsable hiérarchique (direction Achats), <b>propriétaire de l'application / des données</b>, confirmation RH de l'arrivée. <b>À enregistrer :</b> identité, droits/profil précis, approbateurs + dates, actions réalisées, technicien, horodatages. <b>Contrôle avant clôture :</b> droits accordés = droits approuvés (<b>moindre privilège</b>) + confirmation de l'utilisatrice. <b>4 traces :</b> demande, approbations, log de création de compte, attribution des droits, horodatages, confirmation. <b>2 contrôles spécifiques (absents d'un incident) :</b> autorisation préalable du propriétaire/manager · respect du moindre privilège et de la <b>séparation des tâches</b> (Achats) + revue périodique des accès.</p>
""")

add("E3", "E · Corrigés des TD", "Série 2 — Ex.3 SIPOC + I→P→C · Ex.4 ERP performance", f"""
{H("Ex.3 A — SIPOC facturation")}
{T(["S", "I", "P", "O", "C"], [["Utilisateur (comptabilité) · Service Desk · Équipe applicative · monitoring", "Signalement « impossible de générer les factures » · message d'erreur · infos poste/heure · logs", "Enregistrer → qualifier (catégorie, priorité) → affecter à l'équipe applicative → diagnostiquer/résoudre → enregistrer la résolution → valider → clôturer", "Facturation rétablie · ticket documenté · solution enregistrée · historique", "Utilisateur / service comptable · responsable facturation · clients facturés · Service Desk"]])}
<p class="sm"><b>Point de contrôle :</b> validation de la résolution avant clôture → <b>preuve :</b> confirmation utilisateur + solution + horodatages dans l'historique. (Autre : cohérence de la priorité → procédure + ticket.)</p>
{H("Ex.3 B — paiement, interruptions, admin modifie la config")}
<p class="sm"><b>= Ex.2 de l'examen → voir B1-B2.</b></p>
{H("Ex.4 — ERP : 99,93 % mesuré, panne 55 min au pic, alertes CPU, test RTO 3 h 10 / RPO 1 h 20")}
<p class="sm"><b>Pratiques :</b> Service Level, Availability, Monitoring & Event, Capacity & Performance, Incident, Problem, Service Continuity.<br><b>Le taux suffit-il ? Non :</b> 99,93 % ≥ 99,9 % mais la panne de 55 min tombe au <b>pic des expéditions</b> (impact métier fort) ; elle était <b>annoncée par des alertes non traitées</b> ; la continuité n'est pas assurée. (+ 55 min → ≈ 99,87 % sur 30 j 24/7 : calcul à vérifier.)</p>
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
<p class="sm"><b>SLA non respecté = constat automatique ? Non</b> : vérifier le SLA applicable, les horodatages, le contexte, les exclusions/suspensions (Pending) avant de conclure.<br><b>Champ « ? » (CI, Problem, RFC)</b> : l'auditeur ne peut <b>ni conclure à une anomalie ni à l'absence de lien</b> ; c'est une <b>limite de la preuve</b> → rechercher l'information dans l'outil source / CMDB ; si confirmé, l'absence de lien est un écart de traçabilité.</p>
{BOX("Fiche type — INC0000102 (corrigé du cours)", "<b>Observation :</b> réaffecté 4 fois, rouvert 1 fois. <b>Risque :</b> mauvaise orientation, délai allongé, résolution insuffisante. <b>Contrôle :</b> règles de catégorisation/affectation + validation de la résolution avant clôture. <b>Preuves :</b> historique des affectations, commentaires, motif de réouverture, solution, procédure. <b>Rappel :</b> une anomalie apparente n'est pas encore un constat.", "g")}
{H("Ex.5 LogiDistrib — trame de rapport")}
<p class="sm"><b>Objectif :</b> évaluer la maîtrise de la gestion des incidents, de la disponibilité, de la capacité et de la continuité de l'ERP. <b>Périmètre :</b> incidents ERP, SLA, affectation/résolution, dispo/capacité, liens I-P-C, continuité. <b>Critères :</b> ITIL, SLA, procédures incidents/changements, règles de priorisation/escalade, PRA. <b>Méthodes :</b> analyse de l'échantillon, historiques, Problem/Change Records, journaux d'alertes, rapport de test.<br><b>Constats confirmables :</b> RTO/RPO non atteints (3 h 10 / 1 h 20) · alertes CPU sans action avant la panne. <b>Points d'attention (à confirmer) :</b> 10/20 SLA non respectés · réaffectations multiples · réouvertures. <b>Reco R1-R5 :</b> suivi des dépassements SLA · routage/escalade · revue des réouvertures et validation avant clôture · exploitation des alertes de capacité · traçabilité Incident-Problem-Change (+ R6 PRA).</p>
""")

# ------------------------------------------------------------------ F nouvelles études de cas
add("F1", "F · Études de cas probables", "Cas MediRDV — prise de rendez-vous hospitalière", f"""
<div class="box d"><p class="sm"><b>Énoncé.</b> Plateforme critique de RDV d'un hôpital. Objectifs : dispo 99,95 % · PEC critique ≤ 10 min · résolution critique ≤ 1 h 30 · RTO 1 h · RPO 15 min.<br>
<b>Incidents :</b> INC501 Critique 8 min / 1 h 10 / 0 réouv. / 1 réaff. · INC502 Critique 22 min / 2 h 40 / 0 / 3 · INC503 Moyenne 35 min / 6 h / 1 / 2 · INC504 Critique 9 min / 1 h 25 / 1 / 1. Procédure : escalade au médecin-chef de garde informatique si PEC &gt; 10 min ; trace d'escalade pour INC502.<br>
<b>Monitoring :</b> disque BDD à 96 % pendant 3 jours (Exception), ticket ouvert mais statut Pending depuis 10 jours.<br>
<b>Changement :</b> correctif urgent BDD un samedi 23 h ; Change Record créé le lundi ; autorisation verbale ; test non documenté ; rollback documenté.<br>
<b>Continuité :</b> PRA existant ; dernier test il y a 26 mois.</p></div>
{H("Corrigé — ce qu'il faut voir")}
{T(["Bloc", "Analyse", "Statut"], [
 ["INC502", "PEC 22 > 10 ; résolution 2 h 40 > 1 h 30 ; <b>escalade tracée</b> → la procédure a fonctionné, mais objectifs dépassés", "Écart SLA (1 critique sur 3) — escalade OK"],
 ["INC504", "PEC et résolution OK, <b>mais rouvert</b> → qualité de résolution / validation avant clôture", "Point d'attention"],
 ["INC503", "Priorité Moyenne : pas d'objectif → ne pas conclure", "À vérifier"],
 ["Disque 96 %", "Exception event → ticket ouvert OK mais Pending 10 j sans action", "Constat (traitement des alertes)"],
 ["Change", "<b>Emergency change</b> : acceptable d'accélérer, mais autorisation verbale = non tracée ; Change Record a posteriori OK ; test non documenté", "Constat partiel (traçabilité)"],
 ["Continuité", "Test datant de 26 mois → on ne peut pas affirmer que RTO/RPO sont atteignables", "Constat (dispositif non testé)"]], [16, 60, 24])}
{KEY("Piège : ici l'escalade EXISTE pour INC502 → ne pas écrire « pas d'escalade ». Et un emergency change est légitime : c'est l'absence de traçabilité qui est l'écart.")}
<p class="sm"><b>Recos :</b> revue des causes de dépassement malgré escalade · délai maximal pour les tickets Pending liés à des alertes Exception · formaliser l'autorisation des emergency changes (ECAB, trace écrite) · tester le PRA annuellement.</p>
""")

add("F2", "F · Études de cas probables", "Cas PayFast — paiement mobile (Problem, CMDB, accès)", f"""
<div class="box d"><p class="sm"><b>Énoncé.</b> Application de paiement mobile. Sur 2 mois : 6 incidents « timeout paiement » sur le même service API ; chaque fois résolu par vidage du cache. Un workaround est documenté dans la base de connaissances. Pas de Problem Record. La CMDB indique API-PAY v2.3 sur SRV-PAY-01 ; l'équipe a migré vers SRV-PAY-02 (v2.5) il y a 3 semaines via CHG88 (autorisé, testé, rollback OK), mais CHG88 n'est lié à aucun CI. Par ailleurs, sur 10 demandes d'accès au back-office financier, 3 ont été accordées sans approbation du responsable ; 1 compte d'un employé parti il y a 2 mois est toujours actif.</p></div>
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
<div class="box d"><p class="sm"><b>Énoncé.</b> SLA Moodle : dispo 99,95 % — résultat du mois : 99,97 %. Pendant la semaine d'examens : mémoire à 95 %, temps de réponse ×4, 120 plaintes d'étudiants. Aucun plan de capacité ; la DSI avait estimé « 3 000 connexions max », 4 200 ont été atteintes. Un incident affectant 400 étudiants a été enregistré en priorité « Basse » et escaladé après 2 h 30. Le fournisseur propose d'automatiser immédiatement le traitement des tickets par chatbot ; le service veut remplacer entièrement Moodle.</p></div>
{H("Corrigé")}
{UL([
 "<b>SLA respecté ≠ service satisfaisant</b> : 99,97 % ≥ 99,95 %, mais lenteurs ×4 et 120 plaintes → l'indicateur de disponibilité ne reflète pas la performance réelle ; recommander d'ajouter un <b>indicateur de temps de réponse</b> au SLA (Service Level Management).",
 "<b>Capacité</b> : 4 200 connexions vs 3 000 prévues, mémoire 95 %, aucun plan de capacité → <b>pic non anticipé</b> (Capacity & Performance). Reco : plan de capacité intégrant le calendrier des examens, tests de charge, seuils d'alerte.",
 "<b>Priorisation</b> : 400 étudiants impactés en priorité Basse + escalade à 2 h 30 → priorité incohérente avec impact × urgence (Incident Management) ; contrôle : matrice + seuils d'escalade ; preuves : ticket, horodatages, procédure.",
 "<b>Principes ITIL</b> : <i>Optimize and automate</i> → ne pas automatiser un processus mal priorisé ; <i>Start where you are</i> → ne pas remplacer Moodle sans analyser ce qui fonctionne ; <i>Focus on value</i>, <i>Progress iteratively</i>.",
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

# ============================================================ index (keyword → codes)
INDEX = [
 ("Analyse de cause (RCA)", "C4 B1"), ("Assurance raisonnable", "D1"), ("AssurPlus", "A1 D6"), ("Autorisation (change)", "C5 B4"),
 ("Availability Management", "C7"), ("BIA", "C8"), ("BPMN", "D7"), ("Calcul disponibilité", "D6 B3"),
 ("Capacity & Performance", "C7 F3"), ("Chaîne de raisonnement", "C1"), ("Change Enablement", "C5 B1"), ("Checklist copie", "G3"),
 ("CI / CMDB / CMS", "C5 E1"), ("Classification incidents", "E1 F4"), ("COBIT / ISO", "D1"), ("Co-création", "D3"),
 ("Compte orphelin", "F2"), ("Conclusion (modèle)", "B7 C1"), ("Constat (rédiger)", "C1 D2"), ("Continuité (RTO/RPO)", "C8 D6 B6"),
 ("Contrôles P/D/C", "D1 C8"), ("Dimensions (4)", "D4"), ("Emergency change", "C5 F1"), ("Escalade", "C3 B6"),
 ("Event (types)", "C6"), ("Ex.2 examen", "B1 B2"), ("Ex.3 TravelNow", "B3-B7"), ("GLPI", "D7"),
 ("Gouvernance (EDM)", "D5"), ("Incident Management", "C3"), ("Incident→Problem→Change", "B1 D7"), ("Known Error", "C4"),
 ("Méthodologie", "C2"), ("Monitoring & Event", "C6"), ("MTBF / MTRS", "D6 C7"), ("Output / Outcome", "D3"),
 ("PESTLE", "D4"), ("Phases d'audit", "D2"), ("Plan d'action", "B7 C2"), ("Points forts", "B5"),
 ("Preuves (banque)", "C8"), ("Principes (7)", "D4"), ("Priorité impact×urgence", "C3 E2"), ("Problem Management", "C4"),
 ("Rapport (squelette)", "C2"), ("Recommandation", "C1"), ("Risques (banque)", "C8"), ("Service (définition)", "D3"),
 ("Service Desk", "C3"), ("Service Level (SLA)", "C6"), ("Service Request", "C4 E2"), ("SIPOC", "D7 E3"),
 ("SVC (6 activités)", "D5"), ("SVS", "D5"), ("Temps (gestion)", "A1"), ("Ticket (rédiger)", "E2"),
 ("Tickets 20 (UCI)", "E4"), ("Types d'audit", "D1"), ("Types de changes", "C5 F4"), ("Types de constatations", "C1"),
 ("Utility / Warranty", "D3"), ("Vrai / faux", "G3"), ("Workaround", "C4 B2"),
]


# ============================================================ assemble
def build():
    panels = []
    # cover
    cover = f"""
<div style="position:absolute;inset:0;padding:12mm 11mm;display:flex;flex-direction:column">
<div style="display:flex;justify-content:space-between;font-size:7pt;font-weight:700;letter-spacing:.14em;text-transform:uppercase">
<span>Document autorisé · Examen final</span><span>2026 – 2027</span></div>
<div style="margin-top:20mm;border-top:3pt solid #000;padding-top:4mm;font-size:9pt;font-weight:700;letter-spacing:.2em;text-transform:uppercase">Module</div>
<div style="font-size:46pt;font-weight:900;line-height:.92;letter-spacing:-.045em;margin-top:2mm">AUDIT<br>DES SI</div>
<div style="display:inline-block;align-self:flex-start;font-size:40pt;font-weight:900;line-height:1;letter-spacing:-.03em;margin-top:3mm;background:#000;color:#fff;padding:1mm 4mm 2mm">ITIL</div>
<div style="font-size:11pt;font-weight:600;margin-top:6mm;line-height:1.35">Aide-mémoire de l'examen · correction · méthode · études de cas</div>
<div style="margin-top:8mm;display:grid;grid-template-columns:1fr 1fr;gap:2mm;font-size:8pt">
<div style="border:1.2pt solid #000;padding:2mm"><b>5e année SDDI</b><br>Pr. Soukaïna MERZOUK</div>
<div style="border:1.2pt solid #000;padding:2mm"><b>Durée 2 h</b><br>Ex.1 : 5 · Ex.2 : 5 · Ex.3 : 10</div></div>
<div style="margin-top:auto;background:#000;color:#fff;padding:3mm 3.5mm;font-size:8.2pt;line-height:1.45">
<b style="font-size:9pt">MODE D'EMPLOI EN EXAMEN</b><br>
(1) Lis la question → (2) cherche le mot-clé dans l'<b>INDEX (page 3)</b> ou le <b>SOMMAIRE (page 2)</b> → (3) va au <b>code</b> en haut à droite de la page (ex. <b>B6</b>) → (4) adapte la réponse aux chiffres de ton énoncé.</div>
<div style="margin-top:3mm;font-size:7.5pt;line-height:1.4"><b>A</b> Stratégie · <b>B</b> Correction de l'examen · <b>C</b> Méthode & fiches pratiques · <b>D</b> Cours condensé · <b>E</b> Corrigés des TD · <b>F</b> Études de cas probables · <b>G</b> Questions probables</div>
</div>"""
    panels.append(("", cover, True))
    panels.append(("TOC", None, False))
    panels.append(("IDX", None, False))
    body_start = len(panels) + 1
    for code, group, title, html in P:
        panels.append((code, (group, title, html), False))
    if len(panels) % 2:
        notes = ('<div class="in" style="top:17.5mm">' + "".join('<div style="border-bottom:.4pt solid #999;height:7mm"></div>' for _ in range(24)) + "</div>")
        panels.append(("NOTES", notes, False))
    pageof = {}
    for i, (code, _, _) in enumerate(panels):
        if code and code not in ("TOC", "IDX", "NOTES"):
            pageof[code] = i + 1

    def toc_html():
        out, last = [], None
        for code, group, title, _ in P:
            if group != last:
                out.append(f'<span class="grp">{group}</span>')
                last = group
            out.append(f'<a href="#{code}"><span class="c">{code}</span><span>{title}</span><span class="n">{pageof[code]}</span></a>')
        return f'<div class="toc">{"".join(out)}</div>'

    def idx_html():
        items, letter = [], None
        for k, v in sorted(INDEX, key=lambda x: x[0].lower().replace("é", "e")):
            L = k[0].upper()
            if L != letter:
                items.append(f'<div class="L"><span>{L}</span><span></span></div>')
                letter = L
            items.append(f"<div><span>{k}</span><b>{v}</b></div>")
        return '<div class="idx">' + "".join(items) + "</div>"

    html_panels = []
    for i, (code, content, bare) in enumerate(panels):
        n = i + 1
        if bare:
            html_panels.append(f'<div class="p">{content}</div>')
            continue
        if code == "TOC":
            inner, title, tab = toc_html(), "Sommaire", "§"
        elif code == "IDX":
            inner, title, tab = '<p class="sm" style="margin-bottom:1.6mm">Mot-clé → <b>code de page</b> (en haut à droite de chaque page).</p>' + idx_html(), "Index rapide par mot-clé", "A–Z"
        elif code == "NOTES":
            html_panels.append(f'<div class="p"><div class="ptitle">Notes</div><div class="tab">N</div>{content}'
                               f'<div class="foot"><span>Audit des SI — ITIL · aide-mémoire</span><b>{n}</b></div></div>')
            continue
        else:
            group, title, inner = content
            tab = code
            title = f'<small>{group.split("·")[0].strip()}</small>{title}'
        html_panels.append(
            f'<div class="p" id="{code}"><div class="ptitle">{title}</div><div class="tab">{tab}</div>'
            f'<div class="in">{inner}</div><div class="foot"><span>Audit des SI — ITIL · aide-mémoire examen</span><b>{n}</b></div></div>')
    sheets = "".join(f'<section class="sheet">{html_panels[k]}{html_panels[k + 1]}</section>' for k in range(0, len(html_panels), 2))
    doc = ('<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Audit des SI — ITIL · aide-mémoire</title>'
           
           f'<style>{CSS}</style></head><body>{sheets}</body></html>')
    out = HERE / "itil.html"
    out.write_text(doc, encoding="utf-8")
    return out, len(panels)


def render(src, shots=None):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch(channel="msedge")
        pg = b.new_page(viewport={"width": 1123, "height": 794})
        pg.goto(src.as_uri(), wait_until="networkidle")
        pg.evaluate("document.fonts.ready")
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
    import sys
    s, n = build()
    print(n, "pages A5 →", (n + 1) // 2, "feuilles A4")
    render(s, sys.argv[1] if len(sys.argv) > 1 else None)
