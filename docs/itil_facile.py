# -*- coding: utf-8 -*-
"""ITIL facile : Audit des SI et ITIL 4 expliqués très simplement, en français facile + arabe. Build: py make_pdf.py itil_facile

Public : débutant en audit / ITIL et en français. Chaque notion = explication simple + analogie « comme à un enfant »
+ encadré en arabe + schéma + « à retenir ». Contenu conforme aux supports de la Pr Merzouk et à docs/itil.py (aide-mémoire
complet, examens réels corrigés). Ici : comprendre, retenir, s'entraîner (jeux, vraies questions, examen blanc EduPay).
"""
from pdfgen import COVER, Doc, H, KEY, OL, T, UL

DOC = Doc(
    title="ITIL facile · français + arabe",
    footer="Audit des SI · ITIL facile · FR + العربية",
    pdf="ITIL_Facile_FR_AR_Comprendre.pdf",
    toc_panels=2,
    cover=COVER(
        kicker="Comprendre · réviser · réussir", year="2026 – 2027",
        title="AUDIT DES SI<br>ITIL<br>FACILE", badge="FR · عربي", title_size="42", title_lh=".95", title_ls="-.03",
        subtitle="Audit et ITIL 4 expliqués simplement · français facile + شرح بالعربية · schémas · calculs de disponibilité pas à pas · pièges de la prof · vocabulaire · jeux · vraies questions · examen blanc corrigé",
        boxes=("<b>5e année SDDI · parcours GL</b><br>Audit des SI – ITIL · Pr. Soukaïna MERZOUK", "<b>Dim. 20/12/2026 · 10h30 – 12h30</b><br>2 h · documents NON autorisés · Ex.1 : 4 · Ex.2 : 6 · Ex.3 : 10"),
        howto_title="MODE D'EMPLOI",
        howto="Chaque page : <b>explication simple</b> → <b>★ comme à un enfant</b> → <b>encadré en arabe</b> → <b>schéma</b> → <b>À RETENIR</b>. Lis <b>A → E</b>, puis les <b>pièges P</b>. Mot inconnu ? Vocabulaire <b>V</b>. Entraîne-toi avec <b>J</b>, <b>Q</b> (vrais examens) et l'<b>examen blanc S</b>. Le matin de l'examen : <b>X3</b> et <b>M1</b>.",
        legend="<b>A</b> Commencer ici · <b>B</b> L'audit · <b>C</b> Les bases d'ITIL · <b>D</b> Les pratiques · <b>E</b> Les calculs · <b>P</b> Pièges de la prof · <b>V</b> Vocabulaire · <b>J</b> Jeux corrigés · <b>Q</b> Vrais examens · <b>S</b> Examen blanc · <b>X</b> Réussir l'examen · <b>M</b> Résumés",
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
.ko{font-weight:800;text-decoration:underline}
""",
)
add = DOC.add


# ------------------------------------------------------------------ helpers (identiques à gdp_facile)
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
    return T(["Mot du cours", "Sens très simple", "العربية"], [[f"<b>{f}</b>", s, a(r)] for f, s, r in rows], [28, 47, 25], cls="t vo")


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


# ------------------------------------------------------------------ schémas
def _course_map():
    b = _rect(130, 22, 230, 30, ["PARTIE 1 · L'AUDIT DES SI", "vérifier avec des preuves"], "#000", "#fff", fs=8.6, rx=4)
    b += _rect(390, 22, 230, 30, ["PARTIE 2 · ITIL 4", "les bonnes pratiques des services IT"], "#000", "#fff", fs=8.6, rx=4)
    b += _rect(130, 70, 230, 40, ["risque · contrôle · preuve · constat", "critère → preuve → constat → risque", "→ recommandation · rapport"], fs=7.8, rx=3)
    b += _rect(390, 70, 230, 40, ["utility / warranty · 4 dimensions", "7 principes · chaîne de valeur", "pratiques : incident, problem, change…"], fs=7.8, rx=3)
    b += _ar("M130,37 L130,50") + _ar("M390,37 L390,50")
    b += _ar("M130,90 L130,104 L250,104 L250,114") + _ar("M390,90 L390,104 L270,104 L270,114")
    b += _rect(260, 130, 380, 30, ["À L'EXAMEN : on t'appelle AUDITEUR d'un service IT", "tu compares ce qui est ATTENDU (règles, SLA) à ce qui est OBSERVÉ (données)"], "#e6e6e6", fs=8, rx=4)
    return _svg(520, 150, b)


def _audit_chain():
    b = _row([["1 CRITÈRE", "ce qui est", "attendu"], ["2 PREUVE", "ce que je", "vérifie"], ["3 OBSERVATION", "le fait", "trouvé"], ["4 CONSTAT", "écart", "CONFIRMÉ"]], dark=(3,), w=110, gap=128, x0=66)
    b += _ar("M450,53 L450,66 L66,66 L66,78")
    b += _row([["5 RISQUE", "ce qui peut", "arriver"], ["6 RECOMMAND.", "l'action", "proposée"], ["7 PLAN", "qui · priorité", "· quand"]], y=100, dark=(), w=110, gap=128, x0=66)
    b += _t(260, 140, "Le prof corrige exactement dans cet ordre : critère ? preuve ? confirmé ou à vérifier ?", 8, "700", "middle")
    return _svg(520, 146, b)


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


def _pdc():
    b = '<line x1="20" y1="60" x2="500" y2="60" stroke="#000" stroke-width="1.6"/>'
    b += _rect(260, 60, 110, 30, ["LE PROBLÈME", "arrive"], "#000", "#fff", fs=8.4, rx=4)
    b += _rect(90, 22, 150, 36, ["PRÉVENTIF", "AVANT : empêcher"], fs=8.4, rx=4) + _t(90, 52, "ex. MFA, validation", 7.6, "400", "middle")
    b += _rect(260, 112, 150, 36, ["DÉTECTIF", "PENDANT : voir vite"], fs=8.4, rx=4) + _t(260, 140, "ex. supervision, alerte, logs", 7.6, "400", "middle")
    b += _rect(430, 22, 150, 36, ["CORRECTIF", "APRÈS : réparer"], fs=8.4, rx=4) + _t(430, 52, "ex. rollback, restauration", 7.6, "400", "middle")
    b += _ar("M150,40 L200,56") + _ar("M260,96 L260,78") + _ar("M318,56 L370,40")
    return _svg(520, 148, b)


def _phases():
    b = _row([["1 PLANIFIER", "objectifs,", "périmètre, risques"], ["2 RÉALISER", "preuves, entretiens,", "tests de contrôle"], ["3 RAPPORTER", "constats, risques,", "recommandations"], ["4 SUIVRE", "le plan d'action", "est-il appliqué ?"]], dark=(2,), w=112, gap=128, x0=66)
    b += _ar("M450,53 L450,68 L66,68 L66,53", dash=True)
    b += _t(258, 82, "amélioration continue : on recommence", 8, "700", "middle")
    return _svg(520, 88, b)


def _uw():
    b = _rect(100, 34, 170, 52, ["UTILITY", "« fit for purpose »", "CE QUE le service fait", "(les fonctions)"], fs=8.2, rx=4)
    b += _t(200, 40, "+", 18, "800", "middle")
    b += _rect(300, 34, 170, 52, ["WARRANTY", "« fit for use »", "COMMENT il fonctionne", "dispo · capacité · continuité · sécurité"], fs=7.8, rx=4)
    b += _ar("M386,34 L414,34")
    b += _rect(468, 34, 96, 52, ["= VALEUR", "il faut", "LES DEUX"], "#000", "#fff", fs=8.4, rx=4)
    return _svg(520, 70, b)


def _dims():
    b = '<rect x="4" y="4" width="512" height="168" rx="8" fill="#f3f3f3" stroke="#000" stroke-dasharray="4 3"/>'
    b += _t(14, 18, "Facteurs externes PESTLE : Politique · Économique · Social · Technologique · Légal · Environnemental", 7.8, "700")
    b += _rect(260, 96, 120, 40, ["LE SERVICE", "et sa valeur"], "#000", "#fff", fs=9, rx=20)
    d = [(130, 50, ["1 ORGANIZATIONS", "& PEOPLE", "rôles, compétences, culture"]), (390, 50, ["2 INFORMATION", "& TECHNOLOGY", "outils, données, serveurs"]),
         (130, 142, ["3 PARTNERS", "& SUPPLIERS", "fournisseurs, contrats"]), (390, 142, ["4 VALUE STREAMS", "& PROCESSES", "processus, workflows"])]
    for x, y, lines in d:
        b += f'<line x1="260" y1="96" x2="{x}" y2="{y}" stroke="#000" stroke-width="1"/>'
    b += _rect(260, 96, 120, 40, ["LE SERVICE", "et sa valeur"], "#000", "#fff", fs=9, rx=20)
    for x, y, lines in d:
        b += _rect(x, y, 170, 42, lines, "#fff", fs=8, rx=4)
    return _svg(520, 176, b)


def _svc():
    b = _rect(260, 86, 150, 40, ["SERVICE VALUE CHAIN", "demande → VALEUR"], "#000", "#fff", fs=8.6, rx=6)
    acts = [(80, 24, ["PLAN", "la vision, les priorités"]), (260, 22, ["IMPROVE", "améliorer sans arrêt"]), (440, 24, ["ENGAGE", "écouter les utilisateurs"]),
            (80, 148, ["DESIGN & TRANSITION", "concevoir, préparer"]), (260, 150, ["OBTAIN / BUILD", "acheter ou construire"]), (440, 148, ["DELIVER & SUPPORT", "fournir + aider au quotidien"])]
    for x, y, _l in acts:
        b += f'<line x1="260" y1="86" x2="{x}" y2="{y}" stroke="#000" stroke-width="1"/>'
    b += _rect(260, 86, 150, 40, ["SERVICE VALUE CHAIN", "demande → VALEUR"], "#000", "#fff", fs=8.6, rx=6)
    for x, y, lines in acts:
        b += _rect(x, y, 150, 34, lines, "#fff", fs=8, rx=4)
    return _svg(520, 170, b)


def _ipc():
    b = _row([["INCIDENT", "ça ne marche plus :", "RÉTABLIR vite"], ["PROBLEM", "ça revient souvent :", "trouver la CAUSE"], ["CHANGE", "il faut modifier :", "autoriser, TESTER"], ["CMDB", "mettre à jour", "les CI"]],
             dark=(0,), w=112, gap=128, x0=66)
    b += _t(66, 70, "workaround = redémarrer", 7.6, "400", "middle") + _t(194, 70, "known error = cause connue", 7.6, "400", "middle")
    b += _t(322, 70, "+ rollback + PIR", 7.6, "400", "middle") + _t(450, 70, "trace à jour", 7.6, "400", "middle")
    return _svg(520, 78, b)


def _events():
    b = '<rect x="20" y="20" width="480" height="24" fill="#fff" stroke="#000"/>'
    b += '<rect x="20" y="20" width="300" height="24" fill="#e9e9e9"/><rect x="320" y="20" width="110" height="24" fill="#a9a9a9"/><rect x="430" y="20" width="70" height="24" fill="#000"/>'
    b += _t(170, 36, "INFORMATIONAL · normal (disque 60 %)", 8, "700", "middle") + _t(375, 36, "WARNING 85 %", 8, "700", "middle")
    b += f'<text x="465" y="36" font-size="8" font-weight="700" text-anchor="middle" fill="#fff">EXCEPT. 98 %</text>'
    b += _t(170, 60, "on enregistre seulement", 7.8, "400", "middle") + _t(375, 60, "seuil approché : agir AVANT", 7.8, "400", "middle") + _t(465, 60, "seuil dépassé :", 7.8, "400", "middle") + _t(465, 71, "incident possible", 7.8, "400", "middle")
    return _svg(520, 76, b)


def _rto():
    b = '<line x1="20" y1="54" x2="500" y2="54" stroke="#000" stroke-width="1.6" marker-end="url(#ah)"/>'
    b += _t(500, 72, "temps", 7.6, "700", "end")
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


def _mindmap():
    nodes = [(80, 26, ["AUDIT", "critère → preuve", "→ constat"]), (260, 24, ["CONTRÔLES", "préventif · détectif", "· correctif"]),
             (440, 26, ["ITIL BASES", "utility / warranty", "output / outcome"]), (440, 100, ["4 DIMENSIONS", "7 PRINCIPES", "6 ACTIVITÉS SVC"]),
             (440, 178, ["PRATIQUES", "incident · problem", "change · CMDB"]), (260, 184, ["CALCULS", "dispo · MTBF/MTRS", "RTO / RPO"]),
             (80, 178, ["RAPPORT", "mission · périmètre", "2 constats · plan"]), (80, 100, ["PIÈGES", "observation ≠ constat", "SLA ≠ service OK"])]
    b = ""
    for x, y, _l in nodes:
        b += f'<line x1="260" y1="100" x2="{x}" y2="{y}" stroke="#000" stroke-width="1"/>'
    b += _rect(260, 100, 120, 34, ["AUDIT DES SI", "ITIL 4"], "#000", "#fff", fs=9, rx=6)
    for x, y, lines in nodes:
        b += _rect(x, y, 140, 40, lines, "#fff", fs=8, rx=4)
    return _svg(520, 206, b)


# =================================================================== A commencer ici
A_ = "A · Commencer ici"

add("A1", A_, "Le module en une image : tu es l'AUDITEUR", f"""
<p class="sm">Le cours a <b>deux parties</b>. <b>L'audit des SI</b> : vérifier, avec des <b>preuves</b>, qu'un système informatique respecte les règles et maîtrise ses <b>risques</b>. <b>ITIL 4</b> : le livre des <b>bonnes pratiques</b> pour bien gérer des services informatiques (support, pannes, changements…). À l'examen, ITIL sert de <b>règle de comparaison</b> pour ton audit.</p>
{_course_map()}
{KID("Le <b>contrôle technique</b> d'une voiture. Le contrôleur (l'<b>auditeur</b>) a une <b>liste de règles</b> (les freins doivent arrêter la voiture en x mètres = le <b>critère</b>). Il <b>mesure</b> (la <b>preuve</b>). Si les freins sont trop faibles, il écrit un <b>constat</b>, explique le <b>danger</b> (risque) et dit quoi <b>réparer</b> (recommandation). Il ne dit jamais « le conducteur est nul » : il écrit des <b>faits</b>.")}
{AR(f"<p><b>تدقيق نظم المعلومات</b> = التحقق، بالأدلة، من أن النظام المعلوماتي يحترم القواعد ويتحكم في المخاطر.</p><p><b>{L('ITIL 4')}</b> = دليل أفضل الممارسات لتسيير الخدمات المعلوماتية (الدعم، الأعطال، التغييرات...).</p><p>في الامتحان أنت <b>المدقق</b>: تقارن ما هو <b>مطلوب</b> (القواعد، {L('SLA')}) بما هو <b>ملاحظ</b> (المعطيات)، وتكتب الفرق بالأرقام.</p>")}
{KEY("Tout l'examen = comparer ATTENDU ↔ OBSERVÉ, avec des chiffres, sans inventer et sans juger les personnes.")}
""")

add("A2", A_, "Ton examen · comment utiliser ce PDF · plan de révision", f"""
{T(["Exercice", "Ce qu'elle demande", "Pages pour réviser"], [
 ["<b>Ex.1 · 4 pts</b> (20 min)", "4 petites situations : trouver le <b>concept ITIL</b> caché (utility/warranty, principe, dimension, activité) + <b>justifier</b>", "C1-C5, jeu <b>J1</b>, décodeur <b>X1</b>"],
 ["<b>Ex.2 · 6 pts</b> (35 min)", "Un tableau (tickets, CMDB, accès…) : observations · risque / contrôle / preuve · <b>un constat SEULEMENT s'il est confirmé</b> · un test d'audit", "B4, D1-D6, <b>P1-P2</b>"],
 ["<b>Ex.3 · 10 pts</b> (55 min)", "Une étude de cas : objectifs chiffrés + incidents + monitoring + dispo → pratiques ITIL · observations · <b>rapport d'audit (6 pts)</b>", "B5, E1, <b>Q2</b>, examen blanc <b>S</b>"]], [20, 54, 26])}
{AR(f"<p><b>الامتحان:</b> الأحد {L('20/12')} من {L('10h30')} إلى {L('12h30')}. <b>الوثائق ممنوعة</b>: يجب أن تحفظ.</p><ol><li>تمرين 1 ({L('4')} نقط): وضعيات قصيرة، تعرف على المفهوم وعلّل.</li><li>تمرين 2 ({L('6')} نقط): جدول معطيات، ملاحظات، خطر/مراقبة/دليل، معاينة مؤكدة فقط، اختبار تدقيق.</li><li>تمرين 3 ({L('10')} نقط): دراسة حالة + <b>تقرير تدقيق</b> ({L('6')} نقط).</li></ol>")}
{H("Plan de révision (tu as aussi 3 examens le samedi)")}
{T(["Quand", "Quoi", "Durée"], [
 ["<b>Mer. 16 et jeu. 17/12</b>", "A, B (audit), C (bases ITIL) + vocabulaire V1-V2", "1 h par jour"],
 ["<b>Ven. 18/12</b>", "D (pratiques), E (calculs), P (pièges) + jeux J1-J3", "2 h"],
 ["<b>Sam. 19/12 soir</b>", "Vrais examens Q1-Q3 (cache la réponse) + <b>examen blanc S1</b> (au moins l'Ex.3)", "2 h, puis dormir"],
 ["<b>Dim. 20/12 matin</b>", "Seulement M1, X3 et la liste des 7 principes / 4 dimensions", "30 min"]], [24, 58, 18])}
{KEY("Le samedi soir, ne relis pas tout : fais l'Ex.3 de l'examen blanc et corrige-toi. C'est l'exercice qui vaut 10 points.")}
""")

# =================================================================== B audit
B_ = "B · L'audit des SI"

add("B1", B_, "C'est quoi un audit des SI ? Types et référentiels", f"""
<p class="sm">Un <b>audit des SI</b> est une démarche <b>structurée</b> (avec une méthode), <b>indépendante</b> (l'auditeur ne contrôle pas son propre travail) et <b>objective</b> (des faits, pas des opinions). Il évalue : les <b>risques</b>, les <b>contrôles</b>, la <b>conformité</b>, la fiabilité et la performance des services IT. Le résultat : une <b>assurance raisonnable</b> (confiance forte mais pas à 100 %) + des <b>axes d'amélioration</b>.</p>
{T(["4 types d'audit", "Il regarde…", "Exemple"], [["<b>Organisationnel</b>", "qui fait quoi, les procédures, la gouvernance", "les rôles du support sont-ils clairs ?"],
 ["<b>Technique</b>", "les serveurs, le réseau, l'infrastructure", "les serveurs sont-ils supervisés ?"], ["<b>Applicatif</b>", "une application, ses données, ses contrôles", "le module paiement vérifie-t-il les montants ?"],
 ["<b>De conformité</b>", "le respect des lois, normes, règles internes", "respect de la loi 09-08 (données personnelles)"]], [22, 42, 36])}
{T(["Référentiel (= la règle de comparaison)", "Il parle de…"], [["<b>COBIT</b>", "gouvernance et contrôle du SI"], ["<b>ISO/IEC 27001</b>", "sécurité de l'information (certifiable)"], ["<b>ISO/IEC 20000</b>", "management des services IT (certifiable)"], ["<b>ITIL</b>", "bonnes pratiques de gestion des services IT"]], [40, 60])}
{KID("Le <b>médecin</b> qui fait un bilan de santé : il ne te soigne pas tout de suite, il <b>mesure</b> (tension, sang), il compare aux <b>valeurs normales</b> (le référentiel) et il te dit ce qui ne va pas et quoi changer.")}
{AR(f"<p>التدقيق = عمل <b>منهجي، مستقل وموضوعي</b> لتقييم المخاطر والمراقبات والمطابقة. النتيجة: <b>ضمان معقول</b> (ثقة كبيرة لكن ليست {L('100 %')}) + توصيات للتحسين.</p><p>أنواعه: تنظيمي، تقني، تطبيقي، تدقيق المطابقة. المراجع: {L('COBIT, ISO 27001, ISO 20000, ITIL')}.</p>")}
{KEY("Définition à réciter : « démarche structurée, indépendante et objective… assurance raisonnable + axes d'amélioration ».")}
""")

add("B2", B_, "Risque, contrôle, preuve, conformité : les 4 mots de base", f"""
{T(["Mot", "Sens simple", "Exemple"], [["<b>Risque</b>", "un événement qui <b>pourrait</b> faire du mal au service ; on l'évalue par <b>probabilité × impact</b>", "« des données clients volées »"],
 ["<b>Contrôle</b>", "une mesure qui <b>réduit</b> le risque", "mot de passe + MFA"], ["<b>Preuve</b>", "un élément <b>objectif et vérifiable</b>, suffisant et pertinent", "un log, un ticket, un document signé"],
 ["<b>Conformité</b>", "respecter l'<b>attendu</b> (loi, norme, procédure, SLA)", "le SLA dit 2 h, on a résolu en 1 h 30 → conforme"]], [16, 52, 32])}
{H("Les 3 familles de contrôles : avant · pendant · après")}
{_pdc()}
<p class="sm"><b>Preuves possibles</b> : documents (procédures, SLA, contrats) · <b>traces</b> (logs, tickets horodatés, alertes) · <b>observation</b> · <b>entretien</b> · <b>test</b> (refaire le contrôle). Un entretien seul est une preuve <b>faible</b> : on <b>croise</b> au moins 2 sources.</p>
{KID("Pour ne pas se brûler : <b>préventif</b> = on met la casserole loin du bord ; <b>détectif</b> = le détecteur de fumée sonne ; <b>correctif</b> = l'extincteur.")}
{AR(f"<p><b>الخطر</b> = حدث محتمل يضر بالخدمة (احتمال × أثر). <b>المراقبة</b> = إجراء يقلل الخطر: وقائية (قبل)، كاشفة (أثناء)، تصحيحية (بعد). <b>الدليل</b> = عنصر موضوعي يمكن التحقق منه. <b>المطابقة</b> = احترام المطلوب.</p>")}
{KEY("L'auditeur vérifie 3 choses sur un contrôle : il EXISTE ? il est PERTINENT ? il FONCTIONNE vraiment (efficacité) ?")}
""")

add("B3", B_, "Les phases de l'audit et les techniques de collecte", f"""
{_phases()}
{T(["Technique", "Ce qu'on fait", "Exemple"], [["<b>Analyse documentaire</b>", "lire les procédures, SLA, contrats, PCA", "la procédure d'escalade existe-t-elle ?"],
 ["<b>Entretien</b>", "poser des questions aux personnes", "interroger l'Incident Manager"], ["<b>Observation</b>", "regarder le travail se faire", "voir le Service Desk traiter un appel"],
 ["<b>Analyse des traces</b>", "lire les logs, historiques, alertes", "horodatages des tickets"], ["<b>Test de contrôle</b>", "vérifier qu'un contrôle marche (échantillon)", "20 tickets : priorité correcte ? escalade faite ?"],
 ["<b>Rapprochement</b>", "comparer 2 sources indépendantes", "CMDB ↔ serveur réel ; comptes ↔ liste RH"]], [24, 38, 38])}
{H("Le test d'audit en 5 lignes (Ex.2, question 4)")}
{OL(["<b>Objectif</b> : ce que je veux vérifier.", "<b>Population et échantillon</b> : ex. les changements des 3 derniers mois → 20 changements.", "<b>Procédure</b> : comparer A à B (ex. chaque changement ↔ CI mis à jour).", "<b>Critère</b> : ce qui est attendu (0 écart sur les CI critiques).", "<b>Preuve conservée</b> : capture, export ; résultat en <b>« x sur n »</b>."])}
{KID("Vérifier que la cantine sert des repas chauds : tu ne goûtes pas les 500 assiettes, tu en prends <b>20 au hasard</b> (échantillon), tu mesures la température (procédure), tu compares à la règle « ≥ 60 °C » (critère), tu écris « 3 sur 20 étaient froides ».")}
{AR(f"<p>مراحل التدقيق: التخطيط ← الإنجاز (جمع الأدلة) ← التقرير ← تتبع التوصيات.</p><p><b>اختبار التدقيق</b>: الهدف، المجتمع والعينة، الإجراء (مقارنة مصدرين)، المعيار، الدليل. النتيجة تُكتب على شكل «{L('x')} من {L('n')}».</p>")}
{KEY("Phrase type : « Sélectionner un échantillon de [n] [objets] sur [période] et vérifier pour chacun que [A] correspond à [B] ; tout écart sera documenté et quantifié. »")}
""")

add("B4", B_, "La chaîne d'audit · observation ≠ constat (LE point clé)", f"""
{_audit_chain()}
{_obs_constat()}
{T(["Exemple", "Observation ou constat ?", "Pourquoi"], [
 ["INC302 critique pris en charge en 28 min ; règle = 15 min", "<b>Constat</b>", "critère clair + chiffre prouvé"],
 ["INC303 « Haute » résolu en 2 h 10 ; aucun objectif pour « Haute »", "Observation <b>à vérifier</b>", "pas de critère → pas d'écart démontrable"],
 ["Des alertes, puis une panne le lendemain", "Observation <b>à investiguer</b>", "« ensuite » ≠ « à cause de »"],
 ["Validation du propriétaire « Non disponible », accès accordé, règle = 2 validations", "<b>Constat</b>", "la règle exige une trace : elle manque"]], [52, 22, 26], cls="t ct")}
{AR(f"<p><b>الملاحظة</b> = واقعة في المعطيات. <b>المعاينة</b> ({L('constat')}) = فرق <b>مؤكد</b> بين المطلوب والملاحظ، بمعيار واضح ودليل كافٍ.</p><p>إذا لم يوجد معيار أو دليل: نكتب «نقطة يجب التحقق منها»، وليس «غير مطابق».</p>")}
{KEY("Un constat = critère + preuve + écart. Sinon : « point à vérifier ». C'est ce que la prof note dans l'Ex.2 et l'Ex.3.")}
""")

add("B5", B_, "Le rapport d'audit : le plan à recopier (6 points)", f"""
{T(["#", "Partie", "Ce que tu écris (1-3 phrases)"], [
 ["1", "<b>Mission et objectif</b>", "« Une mission d'audit a été menée sur [service critique]. Objectif : évaluer si [pratiques] permettent de respecter [exigences chiffrées] et de maîtriser [risques]. »"],
 ["2", "<b>Périmètre et méthode</b>", "pratiques ITIL concernées + échantillon (INC…, REQ…) + méthode (analyse des tickets, logs, entretiens) + référentiel (exigences internes, ITIL)"],
 ["3", "<b>Observation retenue n°1</b>", "<b>Critère</b> · <b>Preuves</b> (chiffres) · <b>Constat</b> (phrase factuelle) · <b>Risques</b> · <b>Recommandation R1</b>"],
 ["4", "<b>Observation retenue n°2</b>", "même plan (choisir un écart <b>confirmé</b>)"],
 ["5", "<b>Actions prioritaires</b>", "tableau : action · priorité · responsable · échéance"],
 ["6", "<b>Conclusion</b>", "points forts + niveau de maîtrise (insuffisant / partiel) + priorités + suivi ; et ce qui reste <b>à vérifier</b>"]], [5, 25, 70])}
{T(["Un bon rapport est…", "Mauvais", "Bon"], [["<b>factuel, chiffré</b>", "« le support travaille mal »", "« 2 incidents critiques sur 3 dépassent 15 min »"],
 ["<b>orienté action</b>", "« il faut mieux gérer »", "« mettre une escalade automatique après 15 min »"], ["<b>prudent</b>", "« les alertes ont causé la panne »", "« le lien doit être investigué »"]], [24, 34, 42])}
{KID("Comme une <b>ordonnance</b> du médecin : le diagnostic (constat), le danger (risque), le médicament (recommandation), et quand le prendre (plan d'action).")}
{AR(f"<p>خطة التقرير: المهمة والهدف ← النطاق والمنهجية ← معاينتان (المعيار، الأدلة، المعاينة، المخاطر، التوصية) ← الإجراءات ذات الأولوية (من؟ متى؟) ← الخلاصة.</p><p>اختر دائمًا معاينتين <b>مؤكدتين</b> بالأرقام.</p>")}
{KEY("Les responsables types : Incident Manager, Service Desk Manager, Problem Manager, Change Manager (CAB), Service Level Manager, RSSI, responsable continuité.")}
""")

# =================================================================== C bases ITIL
C_ = "C · Les bases d'ITIL 4"

add("C1", C_, "ITIL, service, valeur · output et outcome · les rôles", f"""
<p class="sm"><b>ITIL</b> = un cadre de <b>bonnes pratiques</b> pour gérer les services IT (ITSM). Un <b>service</b> permet au client d'obtenir un résultat <b>sans gérer lui-même certains coûts et risques</b>. La <b>valeur</b> est ce que le client <b>perçoit</b> (utile, important) ; elle est <b>co-créée</b> par le fournisseur ET le client.</p>
{T(["Mot", "Sens simple", "Exemple messagerie"], [["<b>Output</b>", "ce que l'activité <b>produit</b>", "« incident résolu, connexion rétablie »"],
 ["<b>Outcome</b>", "ce que la personne <b>obtient</b> vraiment", "« l'employé reprend ses échanges »"], ["<b>Customer</b>", "définit les exigences, responsable des résultats", "le directeur commercial"],
 ["<b>User</b>", "utilise le service", "le vendeur"], ["<b>Sponsor</b>", "autorise le budget", "le directeur financier"], ["<b>Service provider</b>", "fournit le service", "la DSI ou un prestataire"]], [20, 42, 38])}
{KID("Tu commandes une pizza. <b>Output</b> : le livreur a livré la pizza. <b>Outcome</b> : tu as <b>mangé</b> et tu n'as plus faim. Si la pizza arrive froide, l'output est fait… mais pas l'outcome. ITIL préfère l'<b>outcome</b>.")}
{AR(f"<p>{L('ITIL')} = إطار لأفضل الممارسات في تسيير الخدمات المعلوماتية. <b>الخدمة</b> تسمح للزبون بالحصول على نتيجة دون أن يتحمل بعض التكاليف والمخاطر. <b>القيمة</b> = ما يراه الزبون مفيدًا، وتُخلق بالتعاون.</p><p>{L('Output')} = ما ينتجه النشاط. {L('Outcome')} = ما يحصل عليه المستخدم فعلًا. الزبون يحدد الحاجة، المستخدم يستعمل، الممول يدفع.</p>")}
{KEY("« Ticket clôturé » = output. « L'utilisateur a pu payer / travailler » = outcome. Piège fréquent de l'Ex.1.")}
""")

add("C2", C_, "Utility et warranty : les deux moitiés de la valeur", f"""
{_uw()}
{T(["Situation (style Ex.1)", "Réponse", "Le mot qui trahit"], [
 ["Toutes les fonctions sont là, mais pannes et lenteurs aux heures de pointe", "<b>Warranty</b>", "« mais… interruptions »"],
 ["L'appli est rapide et stable, mais ne permet pas d'annuler un rendez-vous", "<b>Utility</b>", "« ne permet pas »"],
 ["Le site marche, mais pas de sauvegarde ni de reprise après sinistre", "<b>Warranty</b> (continuité)", "« reprise »"],
 ["L'application fonctionne mais des failles laissent voir les données", "<b>Warranty</b> (sécurité)", "« failles »"]], [56, 20, 24], cls="t ct")}
{KID("Un <b>parapluie</b>. <b>Utility</b> : il protège de la pluie (c'est son travail). <b>Warranty</b> : il ne se casse pas au premier vent, il s'ouvre quand il faut. Un parapluie qui se casse tout de suite ne sert à rien, même s'il est bien fait pour la pluie.")}
{AR(f"<p><b>{L('Utility')}</b> = ماذا تفعل الخدمة؟ هل تلبي الحاجة؟ ({L('fit for purpose')}).</p><p><b>{L('Warranty')}</b> = كيف تعمل الخدمة؟ التوفر، السعة، الاستمرارية، الأمن ({L('fit for use')}).</p><p>القيمة تحتاج الاثنين معًا.</p>")}
{KEY("Warranty = DCCS : Disponibilité · Capacité · Continuité · Sécurité. Le reste (les fonctions) = utility.")}
""")

add("C3", C_, "Les 4 dimensions : regarder tout le service", f"""
<p class="sm">ITIL dit : pour bien gérer un service, il faut regarder <b>4 côtés à la fois</b> (vision <b>holistique</b>). Autour, il y a les facteurs <b>externes</b> (PESTLE) qu'on ne contrôle pas.</p>
{_dims()}
{T(["Si la situation parle de…", "Dimension"], [["rôles flous, compétences, culture, communication, utilisateurs pas consultés", "<b>Organizations & People</b>"],
 ["outils, données, serveurs, supervision, Cloud (côté technique), obsolescence", "<b>Information & Technology</b>"], ["fournisseur, contrat, SLA externe, sous-traitance, responsabilités avec un tiers", "<b>Partners & Suppliers</b>"],
 ["étapes, workflow, transferts entre équipes, procédures, coordination", "<b>Value Streams & Processes</b>"]], [66, 34])}
{KID("Une <b>équipe de foot</b> : les <b>joueurs</b> (people), le <b>ballon et le terrain</b> (technology), le <b>sponsor et le fournisseur de maillots</b> (suppliers), la <b>tactique</b> (processes). Si un seul côté manque, on perd.")}
{AR(f"<p>الأبعاد الأربعة: الأشخاص والتنظيم، المعلومات والتكنولوجيا، الشركاء والموردون، مسارات القيمة والعمليات. و{L('PESTLE')} = عوامل خارجية: سياسية، اقتصادية، اجتماعية، تكنولوجية، قانونية، بيئية.</p>")}
{KEY("Ex.1 2026-27 : « dépendance à un fournisseur Cloud, responsabilités mal définies » → Partners & Suppliers ; preuve = le contrat / SLA du fournisseur.")}
""")

add("C4", C_, "Les 7 principes directeurs (avec le mot-signal)", T(["Principe", "Idée en français simple", "Signal dans l'énoncé", "العربية"], [
 ["<b>1 Focus on value</b>", "chaque action doit servir le client", "activité / indicateur sans lien avec le besoin", a("التركيز على القيمة")],
 ["<b>2 Start where you are</b>", "partir de l'existant, garder ce qui marche", "« tout remplacer », « repartir de zéro »", a("ابدأ من حيث أنت")],
 ["<b>3 Progress iteratively with feedback</b>", "petits pas + retours des utilisateurs", "gros projet livré en une fois, sans retour", a("التقدم بخطوات مع التغذية الراجعة")],
 ["<b>4 Collaborate and promote visibility</b>", "travailler ensemble, partager l'information", "silos, équipes qui ne se parlent pas", a("التعاون والشفافية")],
 ["<b>5 Think and work holistically</b>", "voir l'ensemble, pas une seule équipe", "optimiser une équipe sans voir l'impact sur les autres", a("التفكير الشامل")],
 ["<b>6 Keep it simple and practical</b>", "supprimer ce qui n'apporte rien", "validations, rapports, étapes inutiles", a("البساطة والواقعية")],
 ["<b>7 Optimize and automate</b>", "<b>d'abord</b> simplifier, <b>puis</b> automatiser", "« automatiser tout de suite » un processus lourd", a("التحسين ثم الأتمتة")]], [26, 30, 30, 14], cls="t ct")
 + KID("Avant de mettre un <b>robot</b> pour ranger ta chambre (automatiser), jette d'abord ce qui ne sert à rien (optimiser). Sinon le robot range… des déchets !")
 + AR(f"<p>المبادئ السبعة تُطبق معًا. أكثرها في الامتحان: «حسّن قبل أن تؤتمت» و«ابدأ من الموجود». لحفظها: {L('VSPCHSO')}.</p>")
 + KEY("Mnémotechnique : Value · Start · Progress · Collaborate · Holistic · Simple · Optimize → « VSPCHSO ».")
)

add("C5", C_, "La chaîne de valeur (6 activités) · SVS · gouvernance", f"""
<p class="sm">Le <b>SVS</b> (Service Value System) transforme une <b>demande / opportunité</b> en <b>valeur</b>. Il a 5 composantes : <b>principes directeurs · gouvernance · chaîne de valeur · pratiques · amélioration continue</b>. La <b>gouvernance</b> dirige et contrôle : <b>Evaluate · Direct · Monitor</b> (EDM).</p>
{_svc()}
{T(["Si la situation parle de…", "Activité"], [["besoins recueillis trop tard, utilisateurs pas écoutés", "<b>Engage</b>"], ["pas de vision, pas de priorités, pas de feuille de route", "<b>Plan</b>"],
 ["mêmes erreurs répétées, pas de retour d'expérience", "<b>Improve</b>"], ["nouvelle version mal préparée, mise en service mal conçue", "<b>Design & Transition</b>"],
 ["composants, licences, développements en retard", "<b>Obtain / Build</b>"], ["incidents, demandes, exploitation au quotidien", "<b>Deliver & Support</b>"]], [70, 30])}
<p class="sm"><b>Amélioration continue (7 questions)</b> : Quelle est la vision ? → Où en sommes-nous ? → Où voulons-nous aller ? → Comment y aller ? → Agir → Avons-nous réussi ? → Comment garder l'élan ?</p>
{AR(f"<p>سلسلة القيمة فيها 6 أنشطة: التخطيط، التحسين، التواصل مع الأطراف ({L('Engage')})، التصميم والانتقال، الحصول/البناء، التقديم والدعم. الحوكمة = تقييم، توجيه، مراقبة ({L('EDM')}).</p>")}
{KEY("Mnémotechnique des 6 activités : « PIE-DOD » = Plan · Improve · Engage · Design & Transition · Obtain/Build · Deliver & Support.")}
""")

# =================================================================== D pratiques
D_ = "D · Les pratiques ITIL à auditer"

add("D1", D_, "Service Desk et Incident Management · la priorité", f"""
<p class="sm"><b>Service Desk</b> = le <b>point de contact unique</b> entre les utilisateurs et l'IT : il enregistre, classe, oriente, communique. <b>Incident</b> = une <b>interruption non planifiée</b> ou une baisse de qualité d'un service. But de l'Incident Management : <b>rétablir vite</b> (pas chercher la cause).</p>
{_svg(520, 50, _row([["ENREGISTRER", "un ticket"], ["CLASSER", "catégorie"], ["PRIORISER", "impact × urgence"], ["DIAGNOSTIQUER", "+ ESCALADER"], ["RÉSOUDRE", "+ CLÔTURER"]], y=24, h=34, dark=(2,)))}
{T(["Impact ↓ / Urgence →", "Élevée", "Moyenne", "Faible"], [["<b>Élevé</b>", "<b>Critique (P1)</b>", "Élevée (P2)", "Modérée (P3)"], ["<b>Moyen</b>", "Élevée (P2)", "Modérée (P3)", "Basse (P4)"], ["<b>Faible</b>", "Modérée (P3)", "Basse (P4)", "Planifiée (P5)"]], [28, 24, 24, 24], cls="t vt")}
<p class="sm"><b>Impact</b> = combien de personnes / quelle importance métier. <b>Urgence</b> = combien de temps on peut attendre. <b>Escalade</b> : <b>fonctionnelle</b> (vers plus compétent) ou <b>hiérarchique</b> (vers un chef).</p>
{T(["L'auditeur vérifie", "Signaux d'écart dans les données"], [["délais de prise en charge (PEC) et de résolution vs SLA", "PEC 28 min pour un objectif de 15 min"], ["priorité cohérente avec la matrice", "« Élevé × Élevée » classé seulement « Élevée »"], ["escalade tracée", "aucune trace d'escalade vers l'astreinte"], ["qualité de la résolution", "<b>réouvertures</b>, nombreuses <b>réaffectations</b>"]], [48, 52])}
{AR(f"<p><b>مكتب الخدمة</b> = نقطة الاتصال الوحيدة. <b>الحادث</b> = انقطاع غير مخطط. الهدف: <b>إرجاع الخدمة بسرعة</b>. الأولوية = الأثر × الاستعجال. التصعيد: وظيفي (نحو الأكفأ) أو تسلسلي (نحو المسؤول).</p>")}
{KEY("Réaffectations élevées = mauvais routage. Réouverture = résolution instable. Les deux vont souvent avec « hors SLA ».")}
""")

add("D2", D_, "Incident → Problem → Change : la suite logique", f"""
{_ipc()}
{T(["Mot", "Sens simple", "Exemple"], [["<b>Problem</b>", "la <b>cause</b> d'un ou plusieurs incidents", "la mémoire du serveur sature chaque lundi"],
 ["<b>Workaround</b>", "solution <b>temporaire</b> qui réduit l'impact", "redémarrer le serveur"], ["<b>Known error</b>", "problème dont la cause est <b>connue</b> mais pas encore corrigée", "« bug de fuite mémoire identifié »"],
 ["<b>RCA</b>", "analyse de la cause racine", "rapport d'analyse"]], [18, 46, 36])}
{H("Le cas d'examen TravelNow (Ex.2)")}
<p class="sm">Même panne <b>4 fois</b> dans le mois, réglée par <b>redémarrage</b> ; <b>aucun Problem Record</b> ; un administrateur <b>modifie la configuration en production</b> sans Change Record, autorisation ni test. → Écarts : pas de Problem malgré la récurrence · changement non maîtrisé. Risques : la panne revient · nouvelle panne sans retour arrière possible.</p>
{KID("Ton vélo crève chaque semaine. <b>Incident</b> : tu répares la chambre à air (vite). <b>Problem</b> : pourquoi ça crève toujours ? Un clou dans le pneu ! <b>Change</b> : changer le pneu, mais en vérifiant d'abord que le nouveau est à la bonne taille (test) et en gardant l'ancien (rollback).")}
{AR(f"<p><b>الحادث</b>: نُرجع الخدمة بسرعة (حل مؤقت مثل إعادة التشغيل). <b>المشكلة</b>: عندما يتكرر الحادث نبحث عن <b>السبب الجذري</b>. <b>التغيير</b>: إذا احتاج الحل تعديلًا، نسجله ونقيّم خطره ونحصل على الموافقة ونختبره ونجهز خطة الرجوع.</p>")}
{KEY("Phrase-résumé : « Incident Management restaure le service ; Problem Management cherche la cause ; Change Enablement maîtrise la modification. »")}
""")

add("D3", D_, "Service Request et Change Enablement", f"""
<p class="sm"><b>Service Request</b> = une demande <b>normale et prévue</b> (un accès, un PC, une information). Ce n'est <b>pas</b> un incident. Certaines demandes demandent une <b>autorisation</b> (accès privilégiés : souvent <b>2 validations</b> : le chef + le propriétaire de l'application).</p>
{T(["", "Incident", "Service Request"], [["Exemple", "« Je n'arrive plus à ouvrir ma messagerie »", "« Je voudrais un accès à l'application X »"], ["Nature", "non planifié, quelque chose est cassé", "prévu, rien n'est cassé"]], [16, 42, 42])}
<p class="sm"><b>Changement</b> = ajouter, modifier ou supprimer tout ce qui peut affecter un service. Le <b>Change Enablement</b> veut des changements <b>réussis</b> : évaluer le risque, <b>autoriser</b> (CAB / autorité), <b>tester</b>, prévoir un <b>rollback</b> (retour arrière), vérifier après (<b>PIR</b>), mettre à jour la <b>CMDB</b>.</p>
{T(["Type", "Sens", "Exemple"], [["<b>Standard</b>", "faible risque, connu, <b>préautorisé</b>", "ajouter un utilisateur standard"], ["<b>Normal</b>", "à évaluer et <b>autoriser</b> avant", "mise à jour de la base de données"], ["<b>Emergency</b>", "urgent, processus accéléré, mais <b>tracé</b>", "corriger une faille exploitée"]], [18, 44, 38])}
{KID("Changer une ampoule à la maison = <b>standard</b> (tout le monde sait faire). Refaire l'électricité de la maison = <b>normal</b> (il faut un plan, l'accord des parents, couper le courant). Un fil brûle = <b>urgence</b> (on agit vite, mais on note tout après).")}
{AR(f"<p><b>طلب الخدمة</b> = طلب عادي ومتوقع (صلاحية، حاسوب). الصلاحيات الحساسة تحتاج موافقتين.</p><p><b>التغيير</b>: معياري (مرخص مسبقًا)، عادي (يُقيَّم ويُرخص)، طارئ (سريع لكن موثق). المطلوب: ترخيص، اختبار، خطة رجوع، مراجعة بعد التنفيذ.</p>")}
{KEY("Piège : un change AUTORISÉ mais SANS test ni rollback n'est pas « non autorisé » : écris « autorisé, mais ni test ni rollback ».")}
""")

add("D4", D_, "La CMDB · Monitoring & Event Management", f"""
<p class="sm"><b>CI</b> (Configuration Item) = un élément à gérer (serveur, application, base, réseau…). <b>CMDB</b> = la base qui garde les CI, leurs <b>versions</b> et leurs <b>liens</b>. Elle sert à mesurer l'impact d'un incident ou d'un changement. Après chaque changement, le CI doit être <b>mis à jour</b> et <b>lié</b> au changement.</p>
{T(["CMDB dit", "Réalité", "Conclusion"], [["APP-COM version <b>5.2</b>", "en production : <b>5.4</b> (après CHG087)", "<b>CMDB inexacte</b> : CI pas mis à jour, change non lié → constat confirmé"]], [26, 34, 40])}
<p class="sm"><b>Monitoring</b> = surveiller en continu. <b>Event</b> = un changement d'état important. <b>Alerte</b> = un event qui demande une <b>action</b>.</p>
{_events()}
<p class="sm"><b>Écart classique</b> : « alertes acquittées / clôturées <b>sans action documentée</b> » → écart de <b>traçabilité</b>. Alertes <b>répétées</b> → il fallait ouvrir un <b>Problem</b>.</p>
{KID("La CMDB, c'est la <b>liste des jouets</b> de ta chambre. Si tu reçois un nouveau vélo et que la liste dit encore « vieux vélo », la liste est fausse : en cas de vol, tu déclares le mauvais vélo ! Le monitoring, c'est la <b>jauge d'essence</b> : orange = remplis bientôt, rouge = panne proche.")}
{AR(f"<p>{L('CMDB')} = قاعدة بيانات عناصر التهيئة ({L('CI')}) ونسخها وعلاقاتها. يجب تحديثها بعد كل تغيير. <b>المراقبة</b>: حدث إعلامي (عادي)، تحذير (اقتراب من العتبة)، استثناء (تجاوز العتبة). تنبيه أُغلق دون إجراء موثق = خلل في التتبع.</p>")}
{KEY("« CMDB déclarée ≠ CMDB fiable ». Une alerte importante doit toujours avoir une action tracée.")}
""")

add("D5", D_, "Service Level · Availability · Capacity & Performance", f"""
{T(["Pratique", "En simple", "Ce que l'auditeur compare"], [
 ["<b>Service Level Management</b>", "transformer les attentes en <b>objectifs mesurables</b> (SLA) et suivre les écarts", "objectif (15 min, 2 h, 99,9 %) ↔ résultat réel"],
 ["<b>Availability Management</b>", "le service marche <b>quand on en a besoin</b>", "disponibilité recalculée ↔ annoncée ; moment de la panne"],
 ["<b>Capacity & Performance</b>", "assez de ressources maintenant et demain (CPU, mémoire, connexions)", "alertes de saturation ↔ actions, plan pour les pics"]], [26, 40, 34])}
{T(["Indicateur", "Sens", "Bon si…"], [["<b>MTBF</b>", "temps moyen <b>entre</b> deux pannes", "<b>grand</b> (fiable)"], ["<b>MTRS</b>", "temps moyen pour <b>rétablir</b>", "<b>petit</b> (rapide)"], ["<b>SLA / OLA / UC</b>", "accord avec le client / entre équipes internes / contrat fournisseur", "cohérents entre eux"]], [22, 52, 26])}
{H("Les 2 phrases d'or de la prof")}
{UL(["<b>« SLA respecté ≠ service maîtrisé »</b> : 99,91 % est ≥ 99,9 %, mais une panne de 65 min un jour de forte activité a un gros impact métier.", "<b>« SLA non respecté ≠ non-conformité automatique »</b> : vérifier le SLA applicable, les exclusions, les horodatages (ticket en attente ?)."])}
{KID("Ton bus doit passer à l'heure 99 % du temps. S'il est en retard <b>une seule fois</b>… le jour de ton examen, la moyenne est bonne mais pour toi c'est une catastrophe : c'est l'<b>impact métier</b>.")}
{AR(f"<p>{L('SLA')} = اتفاق على مستوى الخدمة (أهداف قابلة للقياس). التوفر = الخدمة تعمل عندما نحتاجها. السعة = موارد كافية الآن ومستقبلًا. {L('MTBF')} كبير = موثوق، {L('MTRS')} صغير = سريع.</p><p>احترام {L('SLA')} لا يعني أن الخدمة جيدة دائمًا، وعدم احترامه لا يعني دائمًا عدم المطابقة.</p>")}
{KEY("Toujours regarder QUAND la panne arrive (pic d'activité, fin de mois) : l'impact métier compte autant que le pourcentage.")}
""")

add("D6", D_, "Continuité (RTO / RPO) · sécurité des accès · fournisseurs", f"""
<p class="sm"><b>Continuité</b> = reprendre le service après une <b>grosse</b> interruption (sinistre, crise). On fixe 2 limites après une <b>BIA</b> (analyse d'impact métier) :</p>
{_rto()}
{T(["Test de reprise TravelNow", "Réel", "Objectif", "Verdict"], [["Durée de reprise", "3 h 15", "RTO 2 h", "<b>KO</b> (+1 h 15)"], ["Âge de la dernière sauvegarde exploitable", "1 h 10", "RPO 30 min", "<b>KO</b> (+40 min)"]], [40, 18, 20, 22], cls="t vt")}
<p class="sm"><b>Information Security</b> : protéger <b>confidentialité, intégrité, disponibilité</b>. Accès privilégiés : <b>double validation</b>, <b>moindre privilège</b>, comptes nominatifs, <b>revue périodique</b>, désactiver les comptes des personnes parties (<b>comptes orphelins</b>). <b>Supplier Management</b> : contrat et SLA fournisseur clairs, responsabilités (RACI), revues de performance, plan de sortie.</p>
{KID("<b>RPO</b> : tu écris un devoir sur l'ordinateur et tu sauvegardes toutes les 10 minutes ; s'il s'éteint, tu perds au maximum 10 minutes de travail. <b>RTO</b> : le temps pour rallumer et continuer.")}
{AR(f"<p><b>{L('RTO')}</b> = أقصى مدة مقبولة لتوقف الخدمة. <b>{L('RPO')}</b> = أقصى كمية بيانات يمكن فقدانها (عمر آخر نسخة احتياطية). إذا كانت القيمة الحقيقية أكبر من الهدف ← معاينة مؤكدة.</p><p>الصلاحيات الحساسة: موافقتان، أقل صلاحية ممكنة، مراجعة دورية، حذف حسابات المغادرين.</p>")}
{KEY("« L'existence du plan de continuité ne suffit pas : il doit être réaliste, testé et à jour. »")}
""")

# =================================================================== E calculs
E_ = "E · Les calculs"

add("E1", E_, "Calculer la disponibilité pas à pas (le piège préféré)", f"""
{_dispo_bar()}
<div class="calc">Disponibilité (%) = (temps convenu − temps d'arrêt) ÷ temps convenu × 100<br>Arrêt maximum autorisé = temps convenu × (100 − objectif) ÷ 100</div>
{T(["Objectif", "Arrêt max / mois de 30 jours", "À retenir"], [["99 %", "432 min = 7 h 12", ""], ["99,5 %", "216 min = 3 h 36", ""], ["<b>99,9 %</b>", "<b>43,2 min</b>", "TravelNow"], ["<b>99,95 %</b>", "<b>21,6 min</b>", "NeoMarket"], ["99,99 %", "4,3 min", ""]], [24, 46, 30], cls="t vt")}
{H("Exemple NeoMarket (examen 2026-27)")}
<div class="calc">Objectif 99,95 % · arrêt réel 40 min · disponibilité annoncée 99,96 %<br>1) arrêt max = 43 200 × 0,05 ÷ 100 = 21,6 min  →  40 min &gt; 21,6 min<br>2) dispo réelle = (43 200 − 40) ÷ 43 200 × 100 = 99,907 % ≈ 99,91 %  &lt; 99,95 %<br>3) Conclusion : l'annonce 99,96 % est INCOHÉRENTE → « mode de calcul à vérifier »</div>
{H("MTBF et MTRS")}
<div class="calc">MTBF = temps de fonctionnement ÷ nombre de pannes      ex. 720 h ÷ 3 pannes = 240 h<br>MTRS = temps total d'arrêt ÷ nombre d'interruptions    ex. 6 h ÷ 3 = 2 h</div>
{AR(f"<p>شهر من {L('30')} يومًا فيه {L('43200')} دقيقة. معادلة التوفر:</p><p dir='ltr' style='text-align:left'>(43200 − arrêt) ÷ 43200 × 100</p><p>إذا أعلنت المؤسسة نسبة أكبر من الهدف لكن مدة التوقف أكبر من الحد الأقصى، نكتب: «طريقة الحساب يجب التحقق منها» ولا نقول «خطأ» مباشرة.</p>")}
{KEY("Ne dis pas « le chiffre est faux » : dis « le mode de calcul (période, plages horaires, exclusions) doit être vérifié ».")}
""")

# =================================================================== P pièges
P_ = "P · Les pièges de la prof"

add("P1", P_, "Les 7 règles qu'elle répète à chaque sujet", T(["Ce qu'elle met toujours", "Le piège", "Ce que tu écris"], [
 ["<b>1 Un élément conforme</b> (INC701, REQ052, CHG autorisé)", "le traiter comme un écart", "le citer comme <b>point fort</b> (objectivité)"],
 ["<b>2 Une priorité « Haute » sans objectif</b>", "écrire « non conforme »", "« pas d'objectif défini → <b>point à vérifier</b> »"],
 ["<b>3 Un pourcentage qui semble bon</b>", "« la disponibilité est respectée »", "recalculer ; « mode de calcul <b>à vérifier</b> »"],
 ["<b>4 Un « ensuite »</b> (alertes → panne ; change la veille → incident)", "« les alertes ont causé la panne »", "« lien plausible <b>à investiguer</b> »"],
 ["<b>5 Une preuve absente</b> (« Non disponible », « ? »)", "inventer ce qui s'est passé", "si la règle exige une trace → écart de <b>traçabilité</b>"],
 ["<b>6 Deux critiques sur trois hors délais</b>", "rester vague", "écrire le <b>ratio</b> et les <b>écarts en minutes</b>"],
 ["<b>7 Le rapport final vaut le plus</b>", "manquer de temps", "garder <b>35 min</b> pour le rapport"]], [32, 28, 40], cls="t ct")
 + KID("C'est comme un jeu des 7 erreurs : elle cache toujours les <b>mêmes</b> pièges, seul le décor change (TravelNow, NeoMarket…). Apprends les pièges, pas l'histoire.")
 + AR(f"<p>الأستاذة تضع دائمًا: عنصرًا مطابقًا (اذكره كنقطة قوة)، أولوية بدون هدف (نقطة للتحقق)، نسبة تبدو جيدة (أعد الحساب)، «بعد ذلك» (علاقة يجب التحقق منها)، دليلًا غائبًا (خلل في التتبع)، حادثين حرجين من ثلاثة خارج الآجال، والتقرير هو الأهم.</p>")
)

add("P2", P_, "À écrire / à ne jamais écrire · phrases de prudence", f"""
{T(["Ne JAMAIS écrire", "Écrire plutôt"], [["« Le service informatique travaille mal. »", "« Sur l'échantillon examiné, 2 incidents critiques sur 3 dépassent le délai de 15 min. »"],
 ["« INC303 est non conforme. »", "« Aucun objectif n'est défini pour la priorité Haute : point à vérifier. »"], ["« Les alertes ont causé la panne. »", "« L'interruption est survenue après les alertes ; le lien doit être investigué. »"],
 ["« La disponibilité est respectée. »", "« 99,91 % ≥ 99,9 %, mais l'impact métier et le mode de calcul sont à vérifier. »"], ["« Il n'y a pas d'escalade » (si l'énoncé n'en parle pas)", "ne rien inventer : n'utilise que les faits de l'énoncé"],
 ["« L'administrateur est incompétent. »", "jamais juger les personnes : parler des processus et contrôles"]], [40, 60])}
{H("Phrases de prudence de la prof (à réutiliser)")}
{UL(["« Une anomalie apparente n'est pas encore un constat d'audit. »", "« Un constat ne doit être formulé que lorsque les éléments disponibles permettent de confirmer un écart. »",
 "« Les éléments disponibles ne permettent pas, à ce stade, de confirmer… ; une vérification de [preuve] est nécessaire. »", "« Ne pas automatiser un mauvais processus. » · « CMDB déclarée ≠ CMDB fiable. »"])}
{AR(f"<p>لا تحكم على الأشخاص، لا تخترع أدلة غير موجودة في النص، اكتب الأرقام ونسبة «{L('x')} من {L('n')}». عندما لا يكون الدليل كافيًا استعمل جمل الحذر.</p>")}
{KEY("La prudence rapporte des points : distinguer « confirmé » et « à vérifier » est exactement ce que la consigne « Attention » teste.")}
""")

# =================================================================== V vocabulaire
V_ = "V · Vocabulaire FR → sens simple → arabe"

add("V1", V_, "Vocabulaire 1 : l'audit", VOC([
 ("Audit", "vérification avec méthode et preuves", "تدقيق"), ("Auditeur", "la personne qui vérifie", "مدقق"), ("Indépendant / objectif", "ne contrôle pas son travail / des faits", "مستقل / موضوعي"),
 ("Assurance raisonnable", "confiance forte, pas à 100 %", "ضمان معقول"), ("Périmètre", "ce qu'on vérifie et ce qu'on ne vérifie pas", "نطاق التدقيق"), ("Critère", "ce qui est attendu (la règle)", "معيار"),
 ("Preuve", "élément objectif et vérifiable", "دليل"), ("Observation", "un fait trouvé", "ملاحظة"), ("Constat", "écart confirmé par des preuves", "معاينة / نتيجة مؤكدة"),
 ("Écart", "différence attendu ↔ observé", "فرق / انحراف"), ("Conformité", "respect des règles", "مطابقة"), ("Non-conformité majeure / mineure", "écart grave / limité", "عدم مطابقة كبيرة / صغيرة"),
 ("Risque", "ce qui pourrait arriver de mal", "خطر"), ("Contrôle préventif / détectif / correctif", "avant / pendant / après", "مراقبة وقائية / كاشفة / تصحيحية"), ("Recommandation", "action proposée", "توصية"),
 ("Plan d'action", "qui fait quoi, quand", "خطة العمل"), ("Échantillon", "une partie choisie pour le test", "عينة"), ("Traçabilité", "retrouver qui a fait quoi et quand", "التتبع"),
 ("Entretien", "interview d'une personne", "مقابلة"), ("Rapprochement", "comparer deux sources", "مطابقة مصدرين"), ("Référentiel", "la norme de comparaison", "مرجع / إطار"),
]))

add("V2", V_, "Vocabulaire 2 : ITIL et les pratiques", VOC([
 ("Service", "aide le client à obtenir un résultat", "خدمة"), ("Valeur", "ce que le client trouve utile", "قيمة"), ("Utility / Warranty", "ce que fait / comment ça marche", "المنفعة / الضمان"),
 ("Output / Outcome", "produit / résultat obtenu", "المُخرَج / النتيجة الفعلية"), ("Partie prenante", "personne concernée", "طرف معني"), ("Principe directeur", "règle de conduite", "مبدأ توجيهي"),
 ("Chaîne de valeur", "les 6 activités qui créent la valeur", "سلسلة القيمة"), ("Gouvernance", "diriger et contrôler", "حوكمة"), ("Pratique", "ensemble de moyens pour un travail", "ممارسة"),
 ("Incident", "interruption non planifiée", "حادث"), ("Problem", "cause des incidents", "مشكلة"), ("Workaround", "solution temporaire", "حل مؤقت / التفاف"),
 ("Changement / rollback", "modification / retour arrière", "تغيير / الرجوع للحالة السابقة"), ("Demande de service", "demande prévue (accès, PC)", "طلب خدمة"), ("Escalade", "passer à plus compétent ou au chef", "تصعيد"),
 ("Prise en charge (PEC)", "moment où quelqu'un commence à traiter", "التكفل / بداية المعالجة"), ("Réaffectation / réouverture", "ticket renvoyé à une autre équipe / rouvert", "إعادة التعيين / إعادة الفتح"),
 ("Disponibilité", "le service marche quand il faut", "التوفر"), ("Capacité / saturation", "ressources disponibles / plein", "السعة / التشبع"), ("Sauvegarde / reprise", "copie des données / redémarrage après crise", "نسخ احتياطي / استئناف"),
 ("Fournisseur", "entreprise externe qui aide", "مورد / مزود"), ("Accès privilégié", "droits d'administrateur", "صلاحية امتيازية"),
]))

add("V3", V_, "Les mots des consignes d'examen", T(["Mot de la consigne", "Ce que la prof veut", "العربية"], [
 ["<b>Identifiez</b>", "donner le nom du concept", a("حدِّد")], ["<b>Justifiez</b>", "dire pourquoi, avec un mot de la situation", a("علِّل")], ["<b>Citez une preuve</b>", "nommer un document / log à examiner", a("اذكر دليلًا")],
 ["<b>Relevez</b>", "trouver dans les données", a("استخرج")], ["<b>Point d'attention</b>", "chose à surveiller (pas forcément un écart)", a("نقطة انتباه")], ["<b>Formulez un constat</b>", "écrire l'écart confirmé en une phrase factuelle", a("صُغ معاينة")],
 ["<b>Uniquement lorsque…</b>", "seulement si c'est prouvé", a("فقط عندما")], ["<b>Proposez un test d'audit</b>", "objectif, échantillon, procédure, critère, preuve", a("اقترح اختبار تدقيق")], ["<b>Contrôle attendu</b>", "la mesure qui aurait dû exister", a("المراقبة المنتظرة")],
 ["<b>Rédigez un rapport structuré</b>", "suivre le plan en 6 parties (B5)", a("حرِّر تقريرًا منظمًا")], ["<b>Au moins six</b>", "6 ou plus", a("ستة على الأقل")], ["<b>Exigences / objectifs</b>", "les règles chiffrées = tes critères", a("المتطلبات / الأهداف")],
 ["<b>Horodatage</b>", "date et heure enregistrées", a("الختم الزمني")], ["<b>Hors délai</b>", "après la limite", a("خارج الأجل")], ["<b>Acquittée</b>", "alerte « vue » sans forcément agir", a("تم الإقرار بها")],
 ["<b>Échéance</b>", "date limite", a("أجل")]], [32, 46, 22], cls="t vo"))

# =================================================================== J jeux
J_ = "J · Jeux corrigés"

add("J1", J_, "Jeu 1 : quel concept ITIL ? (style Ex.1)", T(["Situation", "Réponse", "Justification courte"], [
 ["La DSI veut remplacer tout l'outil de tickets, alors qu'il marche bien pour 3 équipes sur 4", "<b>Start where you are</b>", "garder ce qui fonctionne"],
 ["On veut un robot qui crée les tickets, mais le processus a 12 étapes dont 5 inutiles", "<b>Optimize and automate</b>", "optimiser avant d'automatiser"],
 ["Le site de vente a toutes ses fonctions mais tombe pendant les soldes", "<b>Warranty</b>", "disponibilité / capacité"],
 ["L'appli de notes est rapide, mais les profs ne peuvent pas saisir les absences (leur besoin)", "<b>Utility</b>", "ne répond pas au besoin"],
 ["Hébergement chez un prestataire sans contrat clair sur les responsabilités", "<b>Partners & Suppliers</b>", "preuve : contrat / SLA"],
 ["Les techniciens ne savent pas qui est responsable de quoi", "<b>Organizations & People</b>", "rôles flous"],
 ["Les utilisateurs découvrent la nouvelle version le jour J, sans avoir été consultés", "<b>Engage</b> (SVC)", "besoins non recueillis"],
 ["La même erreur de déploiement se répète à chaque version", "<b>Improve</b> (SVC)", "pas de retour d'expérience"],
 ["Ticket « résolu » mais l'utilisateur n'a toujours pas pu payer", "<b>Output ≠ outcome</b>", "résultat réel non obtenu"],
 ["Une équipe accélère ses livraisons, le support est débordé", "<b>Think and work holistically</b>", "impact sur les autres"],
 ["5 signatures pour une demande de souris", "<b>Keep it simple and practical</b>", "étapes sans valeur"],
 ["Grand projet livré en une fois après 18 mois, sans démo", "<b>Progress iteratively with feedback</b>", "petits pas + retours"],
 ["Le réseau et le développement ne partagent pas les informations", "<b>Collaborate and promote visibility</b>", "silos"]], [52, 26, 22], cls="t ct"))

add("J2", J_, "Jeu 2 : vrai ou faux ? (pièges)", T(["Affirmation", "V/F", "Correction"], [
 ["Une observation est toujours un constat", "<b>F</b>", "constat = critère + preuve + écart confirmé"], ["Un incident et une demande de service, c'est pareil", "<b>F</b>", "incident = cassé ; demande = prévue"],
 ["Le but de l'Incident Management est de trouver la cause", "<b>F</b>", "rétablir vite ; la cause = Problem"], ["Un change autorisé est forcément maîtrisé", "<b>F</b>", "il faut aussi test + rollback"],
 ["Warranty = disponibilité, capacité, continuité, sécurité", "<b>V</b>", "DCCS"], ["SLA respecté = service maîtrisé", "<b>F</b>", "impact métier, moment de la panne"],
 ["RPO = durée maximale de la coupure", "<b>F</b>", "ça, c'est le RTO ; RPO = données perdues"], ["MTBF élevé = service fiable", "<b>V</b>", "pannes espacées"],
 ["Un entretien seul suffit comme preuve", "<b>F</b>", "croiser au moins 2 sources"], ["La CMDB doit être mise à jour après un changement", "<b>V</b>", "et le change lié au CI"],
 ["Il faut automatiser tout de suite pour gagner du temps", "<b>F</b>", "optimiser d'abord"], ["Une alerte acquittée sans action est un écart de traçabilité", "<b>V</b>", "action tracée attendue"],
 ["Un contrôle détectif empêche le problème d'arriver", "<b>F</b>", "c'est le préventif"], ["Dans le rapport, on cite aussi les points forts", "<b>V</b>", "objectivité"],
 ["Les 6 activités : Plan, Improve, Engage, Design & Transition, Obtain/Build, Deliver & Support", "<b>V</b>", "PIE-DOD"]], [52, 8, 40], cls="t ct"))

add("J3", J_, "Jeu 3 : calculs à refaire (cache la réponse)", f"""
{Q("C1", "Objectif 99,9 %, mois de 30 jours. Combien de minutes d'arrêt maximum ?")}{A("43 200 × 0,1 ÷ 100 = <b>43,2 min</b>.")}
{Q("C2", "Objectif 99,95 %. Arrêt réel 30 min. Objectif atteint ?")}{A("Max 21,6 min ; 30 &gt; 21,6 → <b>non</b>. Dispo = (43 200 − 30) ÷ 43 200 = <b>99,93 %</b> &lt; 99,95 %.")}
{Q("C3", "Objectif 99,9 %. Arrêt 50 min. L'entreprise annonce 99,93 %. Que dis-tu ?")}{A("(43 200 − 50) ÷ 43 200 = <b>99,88 %</b> &lt; 99,9 %. L'annonce est incohérente : « mode de calcul à vérifier » (plages, exclusions).")}
{Q("C4", "720 h de fonctionnement, 4 pannes, 8 h d'arrêt au total. MTBF ? MTRS ?")}{A("MTBF = 720 ÷ 4 = <b>180 h</b> · MTRS = 8 ÷ 4 = <b>2 h</b>.")}
{Q("C5", "Test de reprise : 5 h ; RTO = 4 h. Dernière sauvegarde : 20 min avant ; RPO = 30 min.")}{A("RTO <b>KO</b> (+1 h) → constat confirmé · RPO <b>OK</b> (20 ≤ 30) → point fort.")}
{Q("C6", "Incident critique : PEC 22 min (objectif 15), résolution 1 h 50 (objectif 2 h).")}{A("PEC <b>hors délai de 7 min</b> ; résolution <b>conforme</b>. Écrire les deux, avec les chiffres.")}
{AR(f"<p>اكتب دائمًا: المعادلة ← الحساب ← النتيجة ← الحكم (مطابق / غير مطابق / يجب التحقق). الفرق بالدقائق يعطي نقطًا.</p>")}
{KEY("Écris toujours l'écart en minutes (+14 min, +1 h) : la prof veut des constats chiffrés.")}
""")

# =================================================================== Q vrais examens
Q_ = "Q · Les vrais examens (réponses simples)"

add("Q1", Q_, "Examen 2026-27 · Ex.1 (4 situations) et Ex.2 (tickets + CMDB)", f"""
{T(["Ex.1 · situation", "Réponse simple"], [
 ["1. Réservation : toutes les fonctions, mais interruptions en forte activité", "<b>Warranty</b> : l'utility est là ; le problème = disponibilité et capacité"],
 ["2. Automatiser tout de suite un support plein d'étapes inutiles", "<b>Optimize and automate</b> : simplifier d'abord, automatiser ensuite"],
 ["3. Utilisateurs non consultés, besoins recueillis trop tard", "Dimension <b>Organizations & People</b> · activité <b>Engage</b>"],
 ["4. Dépendance à un fournisseur Cloud, responsabilités floues", "<b>Partners & Suppliers</b> · preuve : <b>contrat / SLA</b> du fournisseur"]], [50, 50], cls="t ct")}
<p class="sm"><b>Ex.2 données</b> : 5 tickets (INC502 et INC504 hors SLA, avec 5 et 4 réaffectations, 1 réouverture chacun) · CMDB : APP-COM en <b>5.2</b> alors que la production est en <b>5.4</b> depuis le change <b>CHG087</b> (autorisé), CI non mis à jour, aucun lien change ↔ CI.</p>
{T(["Question", "Réponse simple"], [
 ["Q1 · 4 observations", "(1) CMDB inexacte 5.2 ≠ 5.4 · (2) CHG087 non lié au CI (mais autorisé : point positif) · (3) les 2 tickets hors SLA sont les plus réaffectés et rouverts · (4) priorisation à vérifier avec la matrice"],
 ["Q2 · risque / contrôle / preuve", "<b>CMDB</b> : diagnostic et analyse d'impact faussés / MAJ du CI obligatoire avant clôture du change / historique du CI + Change Record · <b>Tickets</b> : indisponibilité prolongée / règles de routage + escalade / historique des affectations"],
 ["Q3 · constat confirmé", "<b>Seulement la CMDB</b> : version 5.2 enregistrée ≠ 5.4 en production, après CHG087 autorisé ; CI non mis à jour, pas de lien (3 preuves concordantes)"],
 ["Q4 · test d'audit", "échantillon de 20-25 changements clôturés sur 3 mois : change → CI lié et mis à jour ; CI critiques → comparer à la production ; taux d'écart"]], [22, 78], cls="t ct")}
{AR(f"<p>في التمرين الثاني، المعاينة المؤكدة الوحيدة هي {L('CMDB')} (ثلاثة أدلة متطابقة). التذاكر خارج الآجال تبقى «ملاحظة» لأننا نحتاج التحقق من {L('SLA')} ومن مصفوفة الأولويات.</p>")}
""")

add("Q2", Q_, "Examen 2026-27 · Ex.3 NeoMarket (10 pts) en simple", f"""
<p class="sm"><b>Exigences</b> : PEC critique ≤ 10 min · résolution ≤ 1 h 30 · dispo 99,95 % · accès privilégié = 2 validations.</p>
{T(["Donnée", "Lecture", "Statut"], [["INC701 critique 8 min / 1 h 10", "dans les délais", "<b>point fort</b>"], ["INC702 critique 24 min / 2 h 30, 4 réaff., 1 réouv.", "+14 min / +1 h", "<b>écart confirmé</b>"],
 ["INC704 critique 18 min / 1 h 55, 3 réaff.", "+8 min / +25 min", "<b>écart confirmé</b>"], ["INC703, INC705 « Haute »", "pas d'objectif", "à vérifier"],
 ["REQ051 admin BDD : validation propriétaire « Non disponible », accordé", "règle 2 validations", "<b>écart confirmé</b>"], ["REQ052 : 2 validations", "conforme", "<b>point fort</b>"],
 ["Alertes BDD &gt; 95 %, 2 clôturées sans action", "traçabilité", "écart de traçabilité"], ["Interruption 40 min ensuite", "lien avec les alertes ?", "à investiguer"],
 ["Dispo annoncée 99,96 %", "max 21,6 min ; 40 min → ≈ 99,91 %", "calcul à vérifier"]], [46, 32, 22], cls="t ct")}
<p class="sm"><b>Q1 · 6 pratiques</b> : Incident Mgmt · Service Desk · Service Level · Service Request · Information Security · Monitoring & Event (+ Capacity, Availability, Problem).<br><b>Q2 · 5 observations</b> : les 5 lignes en gras/statut ci-dessus, chacune avec son statut.<br><b>Q3 · rapport</b> : 2 observations retenues = <b>incidents critiques hors délais</b> (R1 : escalade automatique après 10 min + règles d'affectation) et <b>REQ051 sans 2e validation</b> (R2 : blocage dans l'outil, revoir l'accès REQ051, revue périodique des privilèges).</p>
{AR(f"<p>في التقرير نختار ملاحظتين <b>مؤكدتين</b>: الحوادث الحرجة خارج الآجال، والصلاحية الامتيازية بدون موافقة المالك. الباقي (التنبيهات، الانقطاع، نسبة التوفر) نذكره في الخلاصة كنقاط يجب التحقق منها.</p>")}
{KEY("Le corrigé complet (avec le rapport rédigé mot à mot) est dans le PDF « 6 - ITIL », pages X1 à X7.")}
""")

add("Q3", Q_, "Ancien sujet TravelNow : les réponses clés", T(["Question", "Réponse simple"], [
 ["Ex.2 Q1 · flux attendu", "Incident (rétablir, ticket) → Problem (récurrence 4 fois → Problem Record, cause racine) → Change (RFC, risque, autoriser, tester, rollback, PIR) → CMDB à jour"],
 ["Ex.2 Q2 · étapes manquantes", "créer un Problem Record · analyser la cause · enregistrer le change · l'autoriser · le tester · prévoir un rollback · vérifier et mettre à jour la CMDB"],
 ["Ex.2 Q3 · 2 risques", "réapparition des pannes · changement non maîtrisé (nouvelle panne, pas de retour arrière)"],
 ["Ex.2 Q4 · 2 contrôles", "Problem obligatoire au-delà de 2-3 incidents similaires · aucun changement en production sans Change Record autorisé et testé"],
 ["Ex.2 Q5 · 2 preuves", "tickets des 4 incidents (horodatages) · logs des modifications du serveur"],
 ["Ex.3 Q1 · ≥ 5 pratiques", "Incident · Service Desk · Service Level · Monitoring & Event · Capacity · Problem · Availability · Change Enablement · Continuity"],
 ["Ex.3 Q2 · 4 observations", "(1) INC302 et INC304 hors délais (28 min / 3 h 20 ; 32 min / 4 h), sans escalade · (2) alertes CPU &gt; 90 % acquittées sans action · (3) 99,91 % ≥ 99,9 % mais 65 min en forte activité, calcul ≈ 99,85 % à vérifier · (4) change autorisé sans test ni rollback, la veille d'un incident (à investiguer)"],
 ["Ex.3 · constats les plus solides", "incidents critiques hors délais + continuité : reprise 3 h 15 &gt; RTO 2 h et sauvegarde 1 h 10 &gt; RPO 30 min"]], [24, 76], cls="t ct")
 + AR(f"<p>نفس القالب كل سنة: أهداف بالأرقام ← حوادث (اثنان من ثلاثة خارج الآجال) ← مراقبة ← تغيير أو استمرارية ← نسبة توفر مخادعة ← تقرير.</p>"))

# =================================================================== S examen blanc
S_ = "S · Examen blanc corrigé (EduPay)"

add("S1", S_, "Sujet · Ex.1 (4 pts) et Ex.2 (6 pts)", f"""
<p class="xs muted">2 h, sans documents, comme le vrai. Corrigé en S3-S5. Nouveau décor, même moule.</p>
{H("Exercice 1 — 4 situations (1 pt chacune)")}
{OL(["Une application de prise de rendez-vous est rapide et ne tombe jamais en panne, mais elle ne permet pas d'annuler un rendez-vous, alors que c'est la demande n°1 des patients. Utility ou warranty ? Justifiez.",
 "Le nouveau DSI veut remplacer tout l'outil de tickets, alors que 3 équipes sur 4 en sont satisfaites. Quel principe directeur est oublié ?",
 "Les sauvegardes sont confiées à un hébergeur externe ; personne ne sait qui doit tester la restauration. Dimension concernée + une preuve à examiner ?",
 "Le ticket est « résolu » (connexion rétablie), mais le parent n'a toujours pas pu payer les frais avant la date limite. Quel couple de notions ITIL ? Expliquez."])}
{H("Exercice 2 — demandes d'accès d'EduPay (6 pts)")}
<p class="sm"><b>Règle interne</b> : tout accès privilégié exige la validation du <b>responsable hiérarchique</b> ET du <b>propriétaire de l'application</b> ; les droits sont revus <b>chaque trimestre</b> ; un compte doit être désactivé le jour du départ d'un employé.</p>
{T(["Demande", "Accès", "Valid. hiérarchique", "Valid. propriétaire", "Accordé"], [["REQ301", "Admin serveur web", "Oui", "Oui", "Oui"], ["REQ302", "Admin base des paiements", "Oui", "Non disponible", "Oui"], ["REQ303", "Lecture reporting", "Oui", "Oui", "Oui"]], [14, 30, 20, 20, 16], cls="t vt")}
<p class="sm"><b>Extraction des comptes</b> : le compte <b>k.amrani</b> (administrateur BDD) est <b>actif</b> ; la liste RH indique son départ il y a <b>2 mois</b>. <b>Entretien</b> : le responsable dit que la revue des accès est faite « chaque trimestre » ; le dernier compte rendu fourni date d'il y a <b>9 mois</b>.</p>
{OL(["Relevez <b>4 observations</b> (2 pts).", "Pour 2 observations : un <b>risque</b>, un <b>contrôle attendu</b>, une <b>preuve complémentaire</b> (2 pts).", "Formulez un <b>constat</b> uniquement là où l'écart est confirmé (1 pt).", "Proposez un <b>test d'audit</b> sur les comptes à privilèges (1 pt)."])}
""")

add("S2", S_, "Sujet · Ex.3 étude de cas EduPay (10 pts)", f"""
<p class="sm"><b>EduPay</b> est la plateforme de paiement en ligne des frais de scolarité d'un groupe d'écoles : <b>service critique</b>, surtout pendant la semaine de clôture des paiements.</p>
<p class="sm"><b>Exigences internes</b> : prise en charge d'un incident critique ≤ <b>15 min</b> · résolution ≤ <b>2 h</b> · disponibilité mensuelle <b>99,9 %</b> · <b>RTO 4 h</b> · <b>RPO 1 h</b> · tout changement normal doit avoir une <b>autorisation</b>, un <b>test</b> et un <b>plan de retour arrière</b>.</p>
{T(["Ticket", "Priorité", "PEC", "Résolution", "Réouv.", "Réaff."], [["INC901", "Critique", "12 min", "1 h 40", "0", "1"], ["INC902", "Critique", "35 min", "3 h 10", "1", "4"], ["INC903", "Haute", "20 min", "2 h 30", "0", "2"], ["INC904", "Critique", "25 min", "2 h 45", "0", "3"], ["INC905", "Moyenne", "30 min", "5 h 00", "0", "1"]], [16, 16, 16, 20, 16, 16], cls="t vt")}
{T(["Changement", "Autorisé", "Test", "Rollback", "Remarque"], [["CHG210", "Oui", "Oui", "Oui", "mise à jour du serveur web"], ["CHG211", "Oui", "Non", "Non", "mise à jour de la base, la veille de INC904"]], [16, 14, 12, 14, 44], cls="t vt")}
<p class="sm"><b>Supervision</b> : alertes répétées « disque de la base &gt; 90 % » pendant 2 semaines, aucun ticket ni Problem. <b>Disponibilité</b> : une interruption de <b>50 min</b> le dernier jour de paiement ; le rapport mensuel annonce <b>99,93 %</b>. <b>Test de reprise</b> : service repris en <b>3 h 30</b> ; dernière sauvegarde exploitable : <b>2 h</b> avant l'arrêt.</p>
{OL(["Citez <b>au moins 5 pratiques ITIL</b> concernées, avec l'élément du cas (1,5 pt).", "Relevez <b>5 observations</b> en indiquant pour chacune si l'écart est <b>confirmé</b> ou <b>à vérifier</b> (2,5 pts). Attention : une observation n'est pas toujours un constat.",
 "Rédigez un <b>rapport d'audit structuré</b> : mission et objectif · périmètre · 2 observations retenues (critère, preuves, constat, risques, recommandation) · actions prioritaires · conclusion (6 pts)."])}
{AR(f"<p>قبل الكتابة: قارن كل رقم بهدفه في المسودة (مطابق / غير مطابق / يجب التحقق). ثم اختر معاينتين مؤكدتين للتقرير.</p>")}
""")

add("S3", S_, "Corrigé · Ex.1 et Ex.2", f"""
{T(["Ex.1", "Réponse attendue"], [
 ["1", "<b>Utility</b> : le service fonctionne bien (warranty assurée : rapide, stable) mais ne fait pas ce dont l'utilisateur a besoin (annuler) → pas « fit for purpose »."],
 ["2", "<b>Start where you are</b> : analyser l'existant et garder ce qui fonctionne (3 équipes satisfaites) au lieu de tout remplacer sans justification."],
 ["3", "<b>Partners & Suppliers</b> (responsabilités avec un tiers). Preuve : <b>contrat / SLA</b> de l'hébergeur (qui teste la restauration ?) ou matrice RACI, rapports de tests de restauration."],
 ["4", "<b>Output ≠ outcome</b> : l'output (connexion rétablie) est atteint, mais pas l'outcome (le parent a payé à temps) ; ITIL juge sur l'outcome, la valeur n'est pas délivrée."]], [6, 94], cls="t ct")}
{T(["Ex.2", "Réponse attendue"], [
 ["Q1", "(1) REQ302 : accès admin à la base des paiements accordé sans validation du propriétaire · (2) compte k.amrani actif 2 mois après le départ (<b>compte orphelin</b>) · (3) revue trimestrielle annoncée, dernier compte rendu 9 mois → 2 revues manquent (à confirmer) · (4) REQ301 et REQ303 conformes (<b>points forts</b>)"],
 ["Q2", "<b>REQ302</b> : risque = fraude / modification des paiements ; contrôle = blocage de l'octroi sans les 2 validations ; preuve = historique du workflow, journal des actions du compte · <b>k.amrani</b> : risque = accès d'un ancien employé aux données ; contrôle = désactivation le jour du départ (processus RH → IT) + revue trimestrielle ; preuve = journaux de connexion du compte depuis le départ, ticket de départ RH"],
 ["Q3", "<b>Constats confirmés</b> : « L'accès administrateur à la base des paiements (REQ302) a été accordé sans validation du propriétaire de l'application, contrairement à la règle de double validation. » et « Le compte administrateur k.amrani est toujours actif deux mois après le départ de l'employé. » · La revue des accès reste <b>à vérifier</b> (un entretien seul ; demander les autres comptes rendus)."],
 ["Q4", "Objectif : aucun compte à privilèges sans approbation ni compte orphelin · population : <b>100 %</b> des comptes admin (peu nombreux) · procédure : compte ↔ demande approuvée (2 validations) et comptes ↔ liste RH des départs · critère : 0 écart · preuve : extraction + rapprochement documenté."]], [6, 94], cls="t ct")}
""")

add("S4", S_, "Corrigé · Ex.3 Q1 pratiques et Q2 observations", f"""
{T(["Pratique (Q1)", "Élément du cas"], [["<b>Incident Management</b>", "INC901-905 : délais, réouverture, réaffectations"], ["<b>Service Desk</b>", "prise en charge et routage (3-4 réaffectations)"],
 ["<b>Service Level Management</b>", "objectifs 15 min / 2 h / 99,9 % vs résultats"], ["<b>Change Enablement</b>", "CHG211 sans test ni rollback"], ["<b>Monitoring & Event</b>", "alertes disque &gt; 90 % sans ticket"],
 ["<b>Capacity & Performance</b>", "disque de la base presque plein"], ["<b>Problem Management</b>", "alertes répétées sans Problem"], ["<b>Availability</b>", "50 min d'arrêt, 99,93 % annoncés"], ["<b>Service Continuity</b>", "test de reprise : RTO / RPO"]], [34, 66])}
{T(["#", "Observation (Q2)", "Statut"], [
 ["1", "<b>Incidents critiques hors délais</b> : 2 sur 3 (INC902 : 35 min / 3 h 10 ; INC904 : 25 min / 2 h 45) dépassent 15 min (+20, +10) et 2 h (+1 h 10, +45 min) ; INC901 conforme.", "<b>confirmé</b>"],
 ["2", "<b>CHG211 sans test ni rollback</b>, alors que la règle les exige ; autorisé (point positif). Mis en production la veille d'INC904.", "<b>confirmé</b> ; lien avec INC904 <b>à investiguer</b>"],
 ["3", "<b>RPO non atteint</b> : sauvegarde exploitable 2 h avant l'arrêt pour un RPO de 1 h (+1 h). RTO atteint : 3 h 30 ≤ 4 h (point fort).", "<b>confirmé</b>"],
 ["4", "<b>Alertes disque répétées sans ticket ni Problem</b> pendant 2 semaines.", "écart de <b>traçabilité</b> ; risque de capacité"],
 ["5", "<b>Disponibilité annoncée incohérente</b> : 50 min &gt; 43,2 min autorisées ; (43 200 − 50) ÷ 43 200 = 99,88 % &lt; 99,9 % ; annoncé 99,93 % ; panne le dernier jour de paiement.", "calcul <b>à vérifier</b> ; impact métier fort"]], [4, 72, 24], cls="t ct")}
<p class="sm"><b>À ne pas écrire</b> : « INC903 non conforme » (pas d'objectif pour « Haute ») · « CHG211 a causé INC904 » (non prouvé) · « disponibilité respectée ».</p>
{AR(f"<p>المؤكد: الحوادث الحرجة خارج الآجال، التغيير بدون اختبار ولا خطة رجوع، و{L('RPO')} غير محترم. يجب التحقق: علاقة التغيير بالحادث، وطريقة حساب نسبة التوفر.</p>")}
""")

add("S5", S_, "Corrigé · Ex.3 Q3 le rapport d'audit", f"""
<p class="sm"><b>1. Mission et objectif.</b> Une mission d'audit a été menée sur la plateforme EduPay de paiement des frais de scolarité, <b>service critique</b>. Objectif : évaluer si la gestion des incidents, des changements, de la supervision et de la continuité permet de respecter les exigences internes (15 min, 2 h, 99,9 %, RTO 4 h, RPO 1 h) et de maîtriser les risques d'interruption et de perte de données.</p>
<p class="sm"><b>2. Périmètre.</b> Incident Management et Service Desk (INC901-905), Change Enablement (CHG210-211), Monitoring, Availability et Continuity (alertes, interruption de 50 min, test de reprise). Méthode : analyse des tickets horodatés, des Change Records, des journaux de supervision et du rapport de test de reprise.</p>
{T(["", "Observation retenue 1 · incidents critiques", "Observation retenue 2 · sauvegarde (RPO)"], [
 ["<b>Critère</b>", "PEC ≤ 15 min, résolution ≤ 2 h", "perte de données maximale : 1 h (RPO)"],
 ["<b>Preuves</b>", "INC902 : 35 min / 3 h 10, 4 réaff. ; INC904 : 25 min / 2 h 45 ; INC901 : 12 min / 1 h 40", "test de reprise : dernière sauvegarde exploitable 2 h avant l'arrêt"],
 ["<b>Constat</b>", "Sur 3 incidents critiques, 2 dépassent à la fois le délai de PEC (+20 et +10 min) et de résolution (+1 h 10 et +45 min).", "La dernière sauvegarde exploitable date de 2 h avant l'arrêt, soit le double du RPO de 1 h."],
 ["<b>Risques</b>", "paiements bloqués, retards des familles, perte de confiance, résolutions instables", "perte de paiements enregistrés, litiges, non-conformité"],
 ["<b>Recommandation</b>", "R1 : escalade automatique après 15 min ; revoir les règles d'affectation ; revue mensuelle des incidents hors délai", "R2 : sauvegardes au moins toutes les heures (ou réplication) ; test de restauration trimestriel"]], [14, 43, 43], cls="t ct")}
{T(["Action prioritaire", "Priorité", "Responsable", "Échéance"], [["Sauvegardes horaires + test de restauration", "Critique", "Responsable continuité / DBA", "Immédiat"], ["Escalade automatique des incidents critiques", "Haute", "Incident Manager", "≤ 1 mois"],
 ["Test et rollback obligatoires (blocage de CHG sans test)", "Haute", "Change Manager", "≤ 1 mois"], ["Problem pour les alertes disque + plan de capacité", "Haute", "Problem Manager / Infra", "Court terme"], ["Vérifier le calcul de la disponibilité", "Moyenne", "Service Level Manager", "Prochain rapport"]], [46, 12, 26, 16])}
<p class="sm"><b>Conclusion.</b> EduPay dispose d'exigences formalisées et de contrôles en place (INC901, CHG210 complet, RTO atteint). Toutefois, le niveau de maîtrise reste <b>insuffisant</b> pour un service critique : délais des incidents critiques non respectés et RPO non atteint. La mise en œuvre prioritaire de R1 et R2 est recommandée, avec un suivi formalisé. Le lien entre CHG211 et INC904 et le calcul de la disponibilité <b>restent à vérifier</b>.</p>
""")

# =================================================================== X réussir
X_ = "X · Réussir l'examen"

add("X1", X_, "Méthode pour chaque exercice + gestion du temps", f"""
{T(["Exercice", "Méthode en 3 gestes"], [
 ["<b>Ex.1</b> (20 min)", "① souligner le mot-signal (« mais », « tout remplacer », « fournisseur »…) ② nommer le concept ③ 1 phrase de définition + 1 élément de la situation. Gabarit : « [Concept]. Justification : [définition] + [élément du texte]. »"],
 ["<b>Ex.2</b> (35 min)", "① pour chaque ligne du tableau : critère ? écart ? preuve ? ② trier en <b>confirmé</b> / <b>à vérifier</b> / <b>point fort</b> ③ le constat = seulement le confirmé ; le test = objectif, échantillon, procédure, critère, preuve"],
 ["<b>Ex.3</b> (55 min)", "① brouillon : tableau ticket par ticket (écarts en minutes) + chaque bloc ② Q1 et Q2 rapides (20 min) ③ <b>rapport en 35 min</b> avec le plan B5"],
 ["<b>Relecture</b> (10 min)", "chiffres, ratios « x sur n », mots « à vérifier » là où il faut, points forts cités"]], [18, 82])}
{H("Décodeur express : mot de l'énoncé → réponse")}
{T(["Mot", "Réponse"], [["« toutes les fonctions… mais pannes / lenteurs »", "Warranty"], ["« ne permet pas de… »", "Utility"], ["« automatiser immédiatement »", "Optimize and automate"], ["« tout remplacer »", "Start where you are"],
 ["« fournisseur, contrat, Cloud »", "Partners & Suppliers"], ["« rôles, compétences, pas consultés »", "Organizations & People"], ["« besoins recueillis tard »", "Engage"], ["« mêmes erreurs »", "Improve"]], [60, 40])}
{AR(f"<p>الوقت: التمرين 1 = {L('20')} دقيقة، التمرين 2 = {L('35')}، التمرين 3 = {L('55')} (منها {L('35')} للتقرير)، المراجعة = {L('10')}. ابدأ بالمسودة: قارن كل رقم بهدفه.</p>")}
""")

add("X2", X_, "Phrases toutes faites à recopier", T(["Phrase en français", "معناها بالعربية"], [
 ["Sur l'échantillon examiné, x incidents critiques sur n dépassent le délai de prise en charge de 15 minutes.", a("في العينة المدروسة، x حوادث حرجة من n تجاوزت أجل التكفل.")],
 ["Ce point ne peut pas être retenu comme constat : aucun objectif n'est défini pour cette priorité.", a("لا يمكن اعتبار هذه النقطة معاينة لعدم وجود هدف لهذه الأولوية.")],
 ["Le lien entre les alertes et l'interruption est plausible mais doit être investigué.", a("العلاقة بين التنبيهات والانقطاع محتملة لكن يجب التحقق منها.")],
 ["Le mode de calcul de la disponibilité (période, plages, exclusions) doit être vérifié.", a("يجب التحقق من طريقة حساب نسبة التوفر.")],
 ["Le changement est autorisé, mais aucun test ni plan de retour arrière n'est documenté.", a("التغيير مرخص لكن لا يوجد اختبار ولا خطة رجوع موثقة.")],
 ["La version enregistrée dans la CMDB ne correspond pas à la version installée en production.", a("النسخة المسجلة في قاعدة التهيئة لا تطابق النسخة المثبتة.")],
 ["L'accès privilégié a été accordé sans la validation du propriétaire, contrairement à la règle interne.", a("مُنحت الصلاحية دون موافقة المالك خلافًا للقاعدة الداخلية.")],
 ["Cette situation expose l'organisation à un risque d'interruption prolongée et de perte de données.", a("هذا الوضع يعرض المؤسسة لخطر انقطاع طويل وفقدان البيانات.")],
 ["Nous recommandons de mettre en place une escalade automatique au-delà de 15 minutes.", a("نوصي بوضع تصعيد آلي بعد 15 دقيقة.")],
 ["Points forts : exigences formalisées, supervision en place, demande REQ052 conforme.", a("نقاط القوة: متطلبات مكتوبة، مراقبة موجودة، طلب مطابق.")],
 ["Le niveau de maîtrise reste insuffisant pour un service critique ; un suivi formalisé du plan d'action est recommandé.", a("مستوى التحكم غير كافٍ لخدمة حرجة، ونوصي بتتبع خطة العمل.")]], [58, 42], cls="t vo"))

add("X3", X_, "Formules, listes par cœur et checklist du matin", f"""
<div class="calc">Dispo (%) = (43 200 − arrêt) ÷ 43 200 × 100          99,9 % → 43,2 min · 99,95 % → 21,6 min<br>MTBF = fonctionnement ÷ pannes (↑)    MTRS = arrêt total ÷ interruptions (↓)<br>RTO : durée de reprise réelle ≤ RTO ?    RPO : âge de la dernière sauvegarde ≤ RPO ?<br>Priorité = impact × urgence    Risque = probabilité × impact</div>
{T(["Liste", "À réciter"], [["<b>7 principes</b> (VSPCHSO)", "Focus on value · Start where you are · Progress iteratively with feedback · Collaborate and promote visibility · Think and work holistically · Keep it simple and practical · Optimize and automate"],
 ["<b>4 dimensions</b>", "Organizations & People · Information & Technology · Partners & Suppliers · Value Streams & Processes"], ["<b>6 activités</b> (PIE-DOD)", "Plan · Improve · Engage · Design & Transition · Obtain/Build · Deliver & Support"],
 ["<b>5 composantes SVS</b>", "principes · gouvernance · chaîne de valeur · pratiques · amélioration continue"], ["<b>Warranty</b> (DCCS)", "disponibilité · capacité · continuité · sécurité"], ["<b>Gouvernance</b>", "Evaluate · Direct · Monitor"],
 ["<b>Chaîne d'audit</b>", "critère → preuve → observation → constat → risque → recommandation → plan"], ["<b>Contrôles</b>", "préventif · détectif · correctif"], ["<b>Events</b>", "informational · warning · exception"], ["<b>Changes</b>", "standard · normal · emergency"]], [22, 78])}
{H("Checklist")}
{UL(["☐ Je récite les 7 principes, 4 dimensions, 6 activités.", "☐ Je sais dire observation ≠ constat avec un exemple.", "☐ Je sais recalculer une disponibilité et comparer RTO / RPO.", "☐ Je connais le plan du rapport en 6 parties.", "☐ J'ai fait l'Ex.3 de l'examen blanc.", "☐ Stylos, montre (gérer les 55 min de l'Ex.3), pièce d'identité."])}
{AR(f"<p>صباح الامتحان: راجع هذه الصفحة و{L('M1')} فقط. في الامتحان: ابدأ بالمسودة، اكتب الأرقام، ميّز بين المؤكد وما يجب التحقق منه، واترك {L('35')} دقيقة للتقرير.</p>")}
""")

# =================================================================== M résumés
M_ = "M · Résumés"

add("M1", M_, "Tout le module sur une page", T(["Thème", "L'essentiel"], [
 ["<b>Audit</b>", "structuré, indépendant, objectif · assurance raisonnable · 4 types : organisationnel, technique, applicatif, conformité · COBIT, ISO 27001, ISO 20000, ITIL"],
 ["<b>Bases audit</b>", "risque (proba × impact) · contrôle P / D / C · preuve objective et suffisante · conformité = attendu vs observé"],
 ["<b>Démarche</b>", "planifier → réaliser → rapporter → suivre · techniques : documents, entretien, observation, traces, test, rapprochement"],
 ["<b>Constat</b>", "critère + preuve + écart confirmé ; sinon « à vérifier » · factuel, chiffré, sans juger"],
 ["<b>Rapport</b>", "mission/objectif · périmètre · 2 × (critère, preuves, constat, risques, reco) · actions (priorité, responsable, échéance) · conclusion"],
 ["<b>ITIL bases</b>", "service, valeur co-créée · output ≠ outcome · customer / user / sponsor · utility (quoi) + warranty (comment : DCCS)"],
 ["<b>Modèle</b>", "4 dimensions · PESTLE · 7 principes · SVS (5) · EDM · 6 activités SVC · amélioration continue (7 questions)"],
 ["<b>Pratiques</b>", "Service Desk · Incident (rétablir, impact × urgence, escalade) · Problem (cause, workaround, known error) · Request · Change (standard / normal / emergency, test, rollback) · CMDB · Monitoring (I / W / E) · SLM · Availability · Capacity · Continuity (RTO / RPO) · Security · Supplier"],
 ["<b>Calculs</b>", "43 200 min/mois · 99,9 % → 43,2 min · 99,95 % → 21,6 min · MTBF ↑ · MTRS ↓"],
 ["<b>Pièges</b>", "point conforme = point fort · « Haute » sans objectif · % trompeur · « ensuite » ≠ cause · preuve absente · SLA respecté ≠ service maîtrisé"]], [16, 84], cls="t ct"))

add("M2", M_, "La carte mentale à redessiner de mémoire", f"""
{_mindmap()}
{AR(f"<p>ارسم هذه الخريطة من الذاكرة على ورقة بيضاء. إذا نسيت فرعًا، ارجع إلى صفحته. عندما تستطيع رسمها كاملة، فأنت جاهز.</p>")}
{KEY("Pour les corrigés détaillés (rapports rédigés mot à mot, fiches de toutes les pratiques), ouvre aussi le PDF « 6 - ITIL ».")}
""")

# ------------------------------------------------------------------ index
DOC.index = [
    ("4 dimensions", "C3"), ("7 principes", "C4"), ("Accès privilégiés", "D3 D6 S3"), ("Assurance raisonnable", "B1"), ("Chaîne d'audit", "B4"),
    ("CMDB / CI", "D4 Q1"), ("Change Enablement", "D3 D2"), ("Constat vs observation", "B4 P2"), ("Contrôles P/D/C", "B2"), ("Continuité RTO/RPO", "D6 E1"),
    ("Disponibilité (calcul)", "E1 J3"), ("Examen blanc", "S1-S5"), ("Incident", "D1 D2"), ("MTBF / MTRS", "E1 D5"), ("Monitoring / events", "D4"),
    ("NeoMarket (2026-27)", "Q1 Q2"), ("Output / outcome", "C1"), ("Pièges", "P1 P2"), ("Priorité impact × urgence", "D1"), ("Problem", "D2"),
    ("Rapport d'audit", "B5 S5"), ("Service Desk", "D1"), ("Service Level / SLA", "D5"), ("Service Request", "D3"), ("SVC 6 activités", "C5"),
    ("Test d'audit", "B3 S3"), ("TravelNow", "Q3 D2"), ("Utility / warranty", "C2"), ("Vocabulaire", "V1-V3"),
]
