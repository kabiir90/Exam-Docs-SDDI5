# -*- coding: utf-8 -*-
"""Aide-mémoire Test Logiciel et DevOps (Pr Khalid El Fahssi). Build: py make_pdf.py tld

Sources : supports du prof dans TestLogicielDevOps/ (cours1testlogiciel, cours pqp, cours 1 devops,
TD1, TD PQP et plan de test « MediShop », étude de cas « réservation de train » + solution,
TP JUnit / Selenium, TD3 mini-projet, TP CI/CD GitLab full stack). Parties P (TP corrigés) et
K (3 études de cas d'application rédigées sur le modèle du prof). Partie R : sujet réel 2026-27
« Qualité logiciel et WorkFlow » (Pr Marah, autre intitulé, même contenu) corrigé, photo dans
TestLogicielDevOps/Examens/. Partie T : les 2 sujets réels 2025-26 du Pr El Fahssi (DS + examen final, photos
dans TestLogicielDevOps/Examens/) corrigés ; ils montrent un examen PRATIQUE (cas de test + JUnit + Selenium,
documents autorisés). La stratégie A et le sujet probable V ont été déduits des supports avant ces photos.
"""
from pdfgen import BOX, CALC, COVER, Doc, FLOW, GLOSS, H, KEY, METHODE, OL, PIEGES, PR, REF, RESUME, SUJET, T, UL

DOC = Doc(
    title="Test Logiciel et DevOps · aide-mémoire",
    footer="Test Logiciel et DevOps · aide-mémoire",
    pdf="TLD_Test_Logiciel_DevOps_Aide_Examen.pdf",
    toc_panels=3,
    flow=True,
    cover=COVER(
        kicker="Révision · examen théorique", year="2026 – 2027",
        title="TEST<br>LOGICIEL<br>&amp; DEVOPS", badge="TLD", title_size="40", title_lh=".95", title_ls="-.03", badge_ls="-.02",
        subtitle="Stratégie du prof · cours expliqué pas à pas · TD et TP corrigés · 4 études de cas d'application corrigées · examen probable corrigé",
        boxes=("<b>5e année SDDI · parcours GL</b><br>Pr. Khalid EL FAHSSI", "<b>Sam. 19/12/2026 · 19h – 21h</b><br>Sujets 2025-26 : cas de test + JUnit + Selenium"),
        howto_title="MODE D'EMPLOI (RÉVISION)",
        howto="<b>x0</b> = résumé de la partie (schéma, points clés, pièges) · <b>xS1, xS2…</b> = sujet sans réponse + méthode : <b>fais-le seul avant le corrigé</b>. (1) <b>A0</b> + <b>A</b> → (2) cours <b>E</b> (calculs <b>E12</b>) et <b>D</b>, lexique <b>L</b> → (3) chaque sujet <b>XS</b>, <b>PS</b> est suivi de son corrigé <b>X</b>, <b>P</b> → (4) <b>CS1</b>, <b>KS1-KS3</b> → (5) vrais sujets <b>TS1-TS3</b>, <b>RS1</b> en temps réel, puis <b>V</b> → (6) veille : <b>M</b>.",
        legend="<b>A</b> Stratégie · <b>E</b> Test logiciel expliqué · <b>D</b> DevOps expliqué · <b>X</b> TD corrigés · <b>P</b> TP corrigés · <b>C</b> Étude de cas du prof · <b>K</b> Études de cas d'application · <b>T</b> Examens réels 2025-26 du prof corrigés · <b>R</b> Examen réel 2026-27 corrigé · <b>L</b> Lexique · <b>V</b> Examen probable + corrigé · <b>M</b> Mémo · <b>x0</b> résumé de la partie · <b>xS</b> sujet sans réponse (à faire avant le corrigé)",
    ),
    extra_css="""
svg.dg{display:block;width:100%;height:auto;margin:.4mm 0 1.4mm}
svg.dg text{font-family:"Segoe UI",Arial,sans-serif}
.ans p{margin:.3mm 0}
.idx{column-count:2;column-gap:4mm;line-height:1.22}
.calc{font-family:Consolas,"Courier New",monospace;font-size:7.1pt;background:#efefef;padding:1mm 1.6mm;margin:0 0 1.6mm;line-height:1.28}
pre.code{font-family:Consolas,"Courier New",monospace;font-size:7.1pt;line-height:1.17;background:#efefef;padding:1mm 1.4mm;margin:0 0 1.4mm;white-space:pre-wrap}
table.ct td{font-size:7.1pt;line-height:1.2;padding:.35mm .9mm}
.xs{font-size:7.1pt}
table.t th{font-size:7.1pt}
table.gl td{font-size:7.1pt}
.prac th{font-size:7.1pt}
.flow .st{font-size:7.1pt}
.flow .dec{font-size:7.1pt}
.clc th,.clc td{font-size:7.1pt}
.rt,.ref,.sujet .sf{font-size:7.1pt}
""",
)
add = DOC.add


# ------------------------------------------------------------------ helpers
ARROW = '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#000"/></marker></defs>'


def _txt(cx, cy, lines, fs=9, bold_first=False, fg="#000"):
    out, n = [], len(lines)
    for i, t in enumerate(lines):
        y = cy + (i - (n - 1) / 2) * (fs + 2) + fs / 3
        fw = "800" if (bold_first and i == 0) else "400"
        out.append(f'<text x="{cx}" y="{y:.1f}" text-anchor="middle" font-size="{fs}" font-weight="{fw}" fill="{fg}">{t}</text>')
    return "".join(out)


def _rect(cx, cy, w, h, lines, fill="#fff", fg="#000", bold_first=True, fs=8.8, dash=False):
    d = ' stroke-dasharray="4 3"' if dash else ""
    return (f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" fill="{fill}" stroke="#000" stroke-width="1.3"{d}/>'
            + _txt(cx, cy, lines, fs, bold_first, fg))


def _ar(d, label="", lx=0, ly=0, anchor="middle", dash=False):
    ds = ' stroke-dasharray="4 3"' if dash else ""
    s = f'<path d="{d}" fill="none" stroke="#000" stroke-width="1.3"{ds} marker-end="url(#ah)"/>'
    if label:
        s += f'<text x="{lx}" y="{ly}" font-size="8.4" font-weight="700" text-anchor="{anchor}">{label}</text>'
    return s


def _svg(w, h, body):
    return f'<svg class="dg" viewBox="0 0 {w} {h}">{ARROW}{body}</svg>'


def _processus():
    """Pilote / module / souches / oracle / verdict."""
    b = _rect(60, 30, 96, 30, ["Données de test", "DT : [1,0,12,4]"], "#e6e6e6")
    b += _rect(200, 30, 100, 30, ["PILOTE", "script de test"], "#000", "#fff")
    b += _rect(345, 30, 96, 30, ["Résultat obtenu", "[0,1,4,12]"])
    b += _rect(460, 30, 100, 30, ["ORACLE", "résultat attendu"], "#e6e6e6", dash=True)
    b += _ar("M108,30 L148,30") + _ar("M250,30 L295,30")
    b += _rect(402, 76, 120, 26, ["VERDICT", "obtenu = attendu ?"], "#fff")
    b += _ar("M345,45 L380,62") + _ar("M460,45 L425,62")
    b += _txt(402, 101, ["succès / échec → rapport"], 9)
    b += _rect(200, 82, 120, 24, ["Interface", "int[] mon_tri(int[] v)"], "#fff", fs=8.8)
    b += _ar("M200,45 L200,69")
    b += _rect(200, 124, 130, 24, ["MODULE À TESTER"], "#000", "#fff")
    b += _ar("M200,94 L200,111")
    for x in (80, 200, 320):
        b += _rect(x, 168, 112, 26, ["Souche (stub)", "renvoie une valeur fixe"], "#fff", fs=8.8, dash=True)
    b += _ar("M170,136 L95,154") + _ar("M200,136 L200,154") + _ar("M230,136 L305,154")
    b += _txt(462, 150, ["Souches = remplacent", "les modules appelés", "pas encore prêts"], 9)
    return _svg(520, 186, b)


def _cycle_v():
    """Cycle en V : plans de test produits à gauche, exécutés à droite."""
    L = [("Analyse des besoins", 20), ("Spécifications", 60), ("Conception architecture", 100), ("Conception détaillée", 140)]
    R = [("Maintenance / recette", 20), ("Tests de validation", 60), ("Tests d'intégration", 100), ("Tests unitaires", 140)]
    plans = ["Tests d'acceptation (client)", "Plan de test de validation", "Plan de test d'intégration", "Plan de test unitaire"]
    b = ""
    for i, ((l, y), (r, _)) in enumerate(zip(L, R)):
        xl, xr = 70 + i * 22, 450 - i * 22
        b += _rect(xl, y, 120, 24, [l], "#e6e6e6", fs=8.4)
        b += _rect(xr, y, 120, 24, [r], "#fff", fs=8.4)
        b += _ar(f"M{xl + 62},{y} L{xr - 62},{y}", plans[i], 260, y - 4, dash=True)
        if i < 3:
            b += _ar(f"M{xl + 6},{y + 12} L{xl + 20},{y + 28}") + _ar(f"M{xr - 6},{y + 28} L{xr - 20},{y + 12}")
    b += _rect(260, 178, 120, 24, ["CODAGE"], "#000", "#fff")
    b += _ar("M150,152 L210,166") + _ar("M310,166 L370,152")
    b += _txt(60, 196, ["← descente : on SPÉCIFIE"], 8.2) + _txt(460, 196, ["remontée : on TESTE →"], 8.2)
    return _svg(520, 204, b)


def _devops_loop():
    steps = [("PLAN", "planifier"), ("CODE", "coder, Git"), ("BUILD", "compiler"), ("TEST", "tests auto"),
             ("RELEASE", "version prête"), ("DEPLOY", "mettre en prod"), ("OPERATE", "exploiter"), ("MONITOR", "surveiller")]
    b = ""
    for i, (s, c) in enumerate(steps):
        x = 34 + i * 64
        fill, fg = ("#000", "#fff") if i < 4 else ("#e6e6e6", "#000")
        b += _rect(x, 34, 56, 32, [s, c], fill, fg, fs=8)
        if i < 7:
            b += _ar(f"M{x + 28},34 L{x + 36},34")
    b += _ar("M482,52 L482,80 L34,80 L34,54", "feedback : mesures et incidents → nouvelle planification (amélioration continue)", 258, 93)
    b += _txt(130, 9, ["DEV (développement)"], 8.6, True) + _txt(386, 9, ["OPS (exploitation)"], 8.6, True)
    return _svg(520, 100, b)


def _ci_arch():
    b = _rect(70, 40, 120, 50, ["gitlab-vm", "GitLab : code,", "pipelines, interface"], "#e6e6e6", fs=9)
    b += _rect(260, 40, 120, 50, ["build-vm", "GitLab Runner", "(shell / docker)"], "#000", "#fff", fs=9)
    b += _rect(450, 40, 120, 50, ["prod-vm", "JAR · Nginx · APK", "service systemd"], "#fff", fs=9)
    b += _ar("M130,32 L200,32", "1. push → job", 165, 26) + _ar("M200,50 L130,50", "", 0, 0)
    b += _txt(165, 64, ["statut / artefacts"], 8.6)
    b += _ar("M320,40 L390,40", "3. scp + ssh", 355, 34)
    b += _txt(355, 56, ["(clé SSH)"], 8.6)
    b += _txt(260, 82, ["2. build → test → artefacts (.jar, dist/, .apk)"], 9)
    return _svg(520, 92, b)


def Q(n, title, pts=""):
    p = f'<span class="pts">{pts}</span>' if pts else ""
    return f'<div class="q">{n}. {title}{p}</div>'


def A(html):
    return f'<div class="ans">{html}</div>'


def CLAIR(t):
    """Encadré « En clair » : l'idée en une phrase simple."""
    return BOX("En clair", t, "k")


def SJ(head, body):
    """Cadre « copie d'examen » : l'en-tête est groupé dans un seul bloc."""
    return SUJET(f"<div>{head}</div>", body)


def REFS(*codes, label="voir"):
    """Ligne de renvois vers des pages (numéros calculés au montage)."""
    return '<p class="sm">' + " ".join(REF(c, label) for c in codes) + "</p>"


def _pyramide():
    """Pyramide des niveaux de test : beaucoup de tests rapides en bas, peu de tests lents en haut."""
    rows = [("ACCEPTATION", "le client valide (recette)", 150, "#fff", "#000"),
            ("SYSTÈME", "performance, stress, utilisabilité", 230, "#e6e6e6", "#000"),
            ("INTÉGRATION", "les modules ensemble", 310, "#fff", "#000"),
            ("UNITAIRE", "une fonction · JUnit · boîte blanche", 390, "#000", "#fff")]
    b = ""
    for i, (t, c, w, fill, fg) in enumerate(rows):
        b += _rect(200, 18 + i * 30, w, 27, [t, c], fill, fg, fs=9)
    b += _ar("M420,108 L420,14", "", 0, 0)
    b += _txt(470, 22, ["peu de tests", "lents, coûteux"], 9) + _txt(470, 100, ["beaucoup de tests", "rapides, automatisés"], 9)
    b += _txt(470, 61, ["+ RÉGRESSION", "rejouée à chaque", "modification"], 9, True)
    return _svg(520, 124, b)


# =================================================================== A stratégie
S = "A · Stratégie du prof"
add("A0", S, "Résumé A : l'examen du 19/12 en un coup d'œil", f"""
{CLAIR("Les 2 vrais sujets du prof (2025-26) sont <b>pratiques</b> : un <b>tableau de cas de test</b>, une <b>classe JUnit</b>, et en final un test <b>Selenium</b>. 2 h, documents autorisés. Une seule méthode suffit pour tout.")}
{H("La méthode unique (à appliquer à chaque exercice)")}
{FLOW([("1. Lire", "surligner chaque règle et chaque NOMBRE"), ("2. Classes", "valides / invalides pour chaque champ"), ("3. Limites", "min−1 · min · max · max+1"), ("4. Tableau", "ID · données · attendu · type"), ("5. Code", "JUnit puis Selenium")], dark=(2,))}
{RESUME(["Un cas de test = <b>7 colonnes</b> : ID · description · préconditions · données · étapes · résultat attendu · type.",
 "Chaque nombre de l'énoncé (1 à 6, ≥ 300, 8 caractères, 16 chiffres) donne des <b>valeurs limites des deux côtés</b>.",
 "Un cas invalide ne teste <b>qu'une seule erreur</b> ; les autres champs restent valides.",
 "JUnit : <b>@BeforeEach</b>, un test par cas, assertTrue / assertFalse / assertEquals (+ delta) / <b>assertThrows</b>, et le cas <b>null</b>.",
 "Calcul : toujours <b>formule → remplacement → résultat</b> (2 × 200 × 0,80 = 320 DH).",
 "Taux de réussite = conformes ÷ exécutés × 100 ; priorité d'anomalie 1-6 ; décision go / no-go justifiée.",
 "Écrire ses <b>hypothèses</b> (date du jour, règle floue) rapporte des points."])}
{PIEGES(["Écrire « &gt; » au lieu de « ≥ » : vérifier si la borne est <b>incluse</b> ou <b>exclue</b>.",
 "Comparer des double sans <b>delta</b> (98.60000000000001 ≠ 98.6).",
 "Oublier les cas <b>vide</b>, <b>null</b>, texte, négatif, décimal.",
 "Un script Selenium <b>sans assertion</b> n'est pas un test."])}
{REFS("A1", "A2", "T1", "E12", "M1")}
{KEY("Règle → classes → limites → tableau → code. Si tu bloques, reviens à cette ligne.")}
""")

add("A1", S, "Analyse des supports : ce que le prof a vraiment enseigné", f"""
{T(["Support", "Contenu", "Poids pour l'examen théorique"], [
 ["<b>Cours 1 Test logiciel</b> (42 diapos)", "Bugs célèbres · 3 définitions (IEEE, AFCIQ, Myers) · chaîne erreur → défaut → défaillance · classes de défaut · objectifs · processus (pilote, souche, oracle) · 5 classifications · niveaux · principes · 2 exercices", "<b>Très fort</b> : cœur des questions de cours"],
 ["<b>Cours PQP</b> (10 diapos)", "PQP (5 rôles) · plan de tests (cycle en V, contenu, critères d'arrêt) · priorisation 1-6 · rapport de test · exercice Tachegest", "<b>Fort</b> : définitions + exercice « plan de test »"],
 ["<b>Cours 1 DevOps</b> (12 diapos)", "Définition · Dev vs Ops · CAMS · boucle 8 phases · CI / livraison / déploiement continu · 6 étapes de livraison · avantages", "<b>Fort</b> : questions de cours DevOps"],
 ["<b>TD1</b>", "Cas de test connexion · erreur/défaut/défaillance · boîte noire/blanche · cas de test calculer_prix · type de test", "<b>Modèle direct</b> d'exercices d'examen"],
 ["<b>TD PQP « MediShop »</b>", "Rôle PQP, responsabilités, type de test, outils, priorités, données, environnement, taux de réussite, priorité d'anomalie, critères d'arrêt, go/no-go", "<b>Modèle direct</b> d'étude de cas"],
 ["<b>Étude de cas « train »</b> + solution", "Cas de test : nominal, limite, erreur, combinaison, régression · calcul des prix", "<b>Très probable</b> en partie finale"],
 ["TP JUnit · Selenium · CI/CD GitLab", "Pratique (projet + rapport)", "Seulement la <b>théorie</b> : annotations, assertions, attentes, runner, pipeline"]], [24, 50, 26])}
{KEY("Aucun ancien examen fourni : cette stratégie est déduite des supports. Le prof répète 3 choses : la chaîne de l'erreur, les niveaux/types de test, et les cas de test avec VALEURS LIMITES.")}
""")

add("A2", S, "Forme probable de l'examen · barème · méthode de réponse", f"""
{T(["Partie probable", "Contenu attendu", "Points estimés", "Temps"], [
 ["I. QCM / vrai-faux", "Définitions, niveaux, boîte noire/blanche, CI/CD (le cours contient une diapo « QCM »)", "≈ 3", "10 min"],
 ["II. Questions de cours", "Définir test, erreur/défaut/défaillance, oracle, régression, PQP, plan de test, DevOps, CI vs CD", "≈ 4", "20 min"],
 ["III. Exercices type TD1", "Erreur/défaut/défaillance d'un code · classer des situations · type de test", "≈ 3", "15 min"],
 ["IV. <b>Étude de cas d'application</b>", "Une application (réservation, banque, e-commerce…) : <b>scénarios de test</b>, cas de test avec <b>limites</b>, plan de test, tests JUnit / Selenium écrits, résultats → taux, priorités, livraison", "<b>≈ 8</b>", "55 min"],
 ["V. DevOps", "Boucle, CI/CD, pipeline, rôle du runner, avantages", "≈ 2", "10 min · relecture 10 min"]], [22, 50, 13, 15])}
{BOX("Formes possibles de l'étude de cas (à préparer avec C, K, P)", UL(["Écrire des <b>scénarios</b> (étapes + résultat attendu) · des <b>cas de test</b> (7 colonnes) · un <b>plan de test</b>", "Des tests <b>JUnit</b> sur papier (assertEquals / assertThrows) · un scénario <b>Selenium</b> (locators = façon de trouver un élément, + vérification)", "Analyser une <b>campagne</b> (taux, priorité 1-6, fiche d'anomalie, go / no-go)"]), "d")}
{H("Ses règles fixes (vues dans les TD et la solution)")}
{OL(["<b>Tableau de cas de test</b> toujours avec : ID · description · préconditions · données de test · étapes · résultat attendu · type.",
 "<b>Valeurs limites</b> : pour une règle « 1 à 9 », tester 0, 1, 2, 8, 9, 10 ; pour « 18 à 25 inclus », 17, 18, 25, 26 ; pour « ≥ 300 », 299/300/301.",
 "<b>Types de cas</b> : nominal · limite · erreur (invalide) · combinaison de règles · régression · bout-en-bout.",
 "<b>Champs vides</b> : chaque champ vide seul, puis tous vides (exercice connexion : CT4, CT5, CT6).",
 "<b>Calculs</b> : écrire la formule (2 × 200 × 0,80 = 320 DH), pas seulement le résultat.",
 "<b>Taux de réussite</b> = tests conformes ÷ tests exécutés × 100 ; priorité d'anomalie sur l'échelle 1-6.",
 "<b>Ambiguïtés</b> : la solution du prof finit par « points à clarifier » ; écrire ses <b>hypothèses</b> (date de référence, âge connu) rapporte des points."])}
{H("Gabarit d'une question de cours (4-6 lignes)")}
{T(["Ligne", "Contenu"], [["1", "<b>Définition</b> (citer la source si possible : IEEE, Myers)"], ["2", "<b>But / rôle</b>"], ["3", "<b>Exemple</b> (connexion, calcul de prix, train)"], ["4", "<b>Lien</b> avec un autre concept (niveau, plan de test, CI)"]], [10, 90])}
""")

# =================================================================== E test logiciel expliqué
E = "E · Test logiciel expliqué pas à pas"

add("E0", E, "Résumé E : le test logiciel sur une page", f"""
{H("Schéma 1 — d'où vient un bug, et qui le trouve")}
{FLOW([("Erreur", "un humain se trompe"), ("Défaut", "le code est faux"), ("Défaillance", "l'utilisateur voit un mauvais résultat"), ("Test", "révèle la défaillance"), ("Débogage", "remonte au défaut")], dark=(1,))}
{H("Schéma 2 — les niveaux de test (pyramide)")}
{_pyramide()}
{H("Schéma 3 — concevoir des cas de test")}
{FLOW([("Règle", "lire la spécification"), ("Classes", "groupes de valeurs traitées pareil"), ("Limites", "les bords de chaque groupe"), ("Cas de test", "tableau 7 colonnes"), ("Code", "JUnit / Selenium")], dark=(2,))}
{RESUME(["<b>Tester</b> = exécuter pour trouver des défauts (Myers) et comparer <b>attendu / obtenu</b> (IEEE).",
 "<b>Erreur</b> (humain) → <b>défaut</b> (code) → <b>défaillance</b> (visible). Jamais dans l'autre sens.",
 "<b>Pilote</b> appelle le module, <b>souche</b> remplace un module appelé, <b>oracle</b> donne l'attendu → <b>verdict</b>.",
 "Boîte <b>noire</b> = spécification ; boîte <b>blanche</b> = code (if, boucles, couverture).",
 "Niveaux : unitaire → intégration → système (non fonctionnel) → acceptation ; <b>régression</b> après chaque modification.",
 "PQP = stratégie du projet · plan de tests = une campagne · rapport = résultats · priorité <b>1-6</b>.",
 "JUnit teste le code ; Selenium pilote le navigateur ; un scénario = étapes + résultat attendu à chaque étape."])}
{PIEGES(["Test <b>système</b> = non fonctionnel (performance, stress), pas « tout le système fonctionne ».", "Pilote ≠ souche : le pilote <b>appelle</b>, la souche <b>est appelée</b>."])}
{REFS("E2", "E5", "E7", "E12")}
""")

add("E1", E, "Pourquoi tester ? Définitions officielles", f"""
{CLAIR("<b>Tester</b>, c'est faire tourner (ou relire) le logiciel pour vérifier qu'il fait ce qui est écrit dans les spécifications, et surtout pour <b>trouver les erreurs avant l'utilisateur</b>.")}
{H("Les 3 définitions du cours (à réciter)")}
{T(["Source", "Définition"], [
 ["<b>IEEE</b> (Standard Glossary)", "Le test est l'exécution ou l'évaluation d'un système ou d'un composant, par des moyens automatiques ou manuels, pour vérifier qu'il répond à ses spécifications ou identifier les différences entre résultats <b>attendus</b> et <b>obtenus</b>."],
 ["<b>AFCIQ</b>", "Technique de contrôle consistant à s'assurer, au moyen de son exécution, que le comportement d'un programme est conforme à des données préétablies."],
 ["<b>G. Myers</b> (The Art of Software Testing)", "Tester, c'est exécuter le programme <b>dans l'intention d'y trouver des anomalies</b>. « Un test réussi n'est pas un test qui n'a pas trouvé de défauts, mais un test qui a effectivement trouvé un défaut. »"]], [24, 76])}
{H("Bugs célèbres (exemples d'introduction)")}
{T(["Année", "Bug", "Conséquence"], [["1992", "Ambulances de Londres mal orientées", "Pertes humaines"], ["1996", "Ariane 5 : erreur de conversion numérique", "Explosion après 30 s de vol"],
 ["2004", "Système d'alarme d'une centrale", "Coupure d'électricité USA / Canada"], ["2006", "Deux banques françaises", "Double débit de 400 000 transactions"]], [12, 50, 38])}
{H("Pourquoi c'est essentiel · objectifs")}
<div class="two"><div>{UL(["Garantir la <b>qualité</b>", "Réduire les <b>risques de bugs en production</b>", "Assurer la <b>satisfaction</b> des utilisateurs", "Éviter la perte d'information"])}</div>
<div>{UL(["<b>Détecter</b> les défauts", "<b>Vérifier</b> les fonctionnalités", "<b>Valider</b> les performances (rapidité, charge)", "<b>Réduire les coûts</b> à long terme (corriger tôt coûte moins cher)"])}</div></div>
{KEY("Piège Myers : un test « qui passe » n'est pas un bon test en soi ; un bon test est celui qui a de grandes chances de trouver un défaut.")}
""")

add("E2", E, "La chaîne de l'erreur : erreur → défaut → défaillance", f"""
{CLAIR("Un <b>humain</b> se trompe (erreur) → cela laisse un <b>mauvais morceau</b> dans le logiciel (défaut) → quand ce morceau s'exécute, l'utilisateur <b>voit</b> un mauvais résultat (défaillance / anomalie).")}
<div class="flow"><div class="st"><b>Erreur</b>commise par le développeur (programmation ou logique)</div><div class="ar">→</div><div class="st"><b>Défaut</b>état interne invalide du logiciel (le code faux)</div><div class="ar">→</div><div class="st"><b>Défaillance</b>manifestation externe : comportement observé ≠ attendu</div></div>
<p class="sm">Phrase du cours : « On constate une ANOMALIE due à un DÉFAUT du logiciel lui-même dû à une ERREUR de programmeur. »</p>
{T(["Exemple", "Erreur", "Défaut", "Défaillance"], [
 ["<b>Train</b> (cours)", "Mauvaise configuration des rails", "Le chauffeur constate le problème, alarme", "Les passagers n'arrivent pas (ou sont blessés)"],
 ["<b>Nombre pair</b> (TD1)", "Le développeur écrit <b>% 2 == 1</b> au lieu de <b>== 0</b>", "La condition fausse dans le code", "3 est affiché « Nombre pair »"],
 ["<b>Ariane 5</b>", "Conversion 64 → 16 bits non protégée", "Variable qui déborde", "Explosion du lanceur"]], [18, 28, 26, 28])}
{H("Les classes de défaut (avec l'exemple du cours)")}
{T(["Classe", "Exemple"], [
 ["Calcul", "0.1 + 0.2 donne 0.30000000000000004 (arrondi)"], ["Logique", "est_pair : return nombre % 2 == 1"], ["Entrée / sortie", "open(\"fichier_inexistant.txt\")"],
 ["Traitement des données", "liste[5] sur une liste de 3 éléments (dépassement de tableau)"], ["Interface", "JSON mal formaté envoyé à une API"], ["Définition des données", "age = \"vingt\" (mauvais type)"]], [28, 72])}
{KEY("Ordre à ne jamais inverser : ERREUR (humain) → DÉFAUT (code) → DÉFAILLANCE (visible). Le test révèle la défaillance ; le débogage remonte au défaut.")}
""")

add("E3", E, "Le processus de test : cas, données, pilote, souche, oracle", f"""
{CLAIR("Pour tester un module seul, on l'entoure d'un petit « faux environnement » : un <b>pilote</b> qui l'appelle, des <b>souches</b> qui remplacent ce qu'il appelle, et un <b>oracle</b> qui dit ce qu'on doit obtenir.")}
{_processus()}
{T(["Élément", "Rôle"], [
 ["<b>Cas de test (CT)</b>", "Scénario à exécuter (ex. « tableau sans doublon »)"], ["<b>Données de test (DT)</b>", "Valeurs concrètes du cas (ex. [1,0,12,4,43,5,21])"],
 ["<b>Pilote</b> (driver)", "Lit les DT, les passe au module, compare le résultat à l'oracle"], ["<b>Souche</b> (stub)", "Simule un module appelé ; renvoie en général une valeur fixe"],
 ["<b>Oracle</b>", "Présente le <b>résultat attendu</b> → permet le <b>verdict</b>"], ["<b>Verdict</b>", "Succès si obtenu = attendu, sinon échec"]], [26, 74])}
{H("Les 6 étapes (exemple « trier un tableau sans doublon »)")}
{OL(["Choisir un <b>cas de test</b> : tableau non vide de N entiers sans doublon.", "Le concrétiser par des <b>données de test</b> : [1,0,12,4,43,5,21].", "Indiquer la <b>prédiction de l'oracle</b> : [0,1,4,5,12,21,43].",
 "Exécuter le <b>pilote</b>.", "Comparer obtenu / attendu (<b>verdict</b>).", "Rapporter : <b>succès / échec</b>."])}
{KEY("Pilote et souches demandent du développement en plus : il faut les PLANIFIER, et ils ne font pas partie de la livraison.")}
""")

add("E4", E, "Classer les tests : les 5 façons du cours", f"""
{CLAIR("Un même test peut être rangé de 5 façons : <b>qui l'exécute</b> (humain ou outil), <b>s'il exécute le code</b>, <b>si on regarde le code</b>, <b>à quel niveau</b>, et <b>quelle qualité</b> il vérifie.")}
{T(["Critère", "Catégories", "Explication simple"], [
 ["<b>Mode d'exécution</b>", "Manuel · Automatique", "Manuel : le testeur saisit et compare (fastidieux, erreurs humaines). Automatique : un logiciel exécute (JUnit, Selenium)."],
 ["<b>Modalité</b>", "Statique · Dynamique", "Statique : <b>sans exécuter</b> (inspection, revue de code en réunion). Dynamique : on <b>exécute</b> et on compare."],
 ["<b>Méthode</b>", "Boîte blanche · Boîte noire", "Blanche (structurel) : basé sur le <b>code source</b>. Noire (fonctionnel) : basé sur la <b>spécification</b>, peut s'écrire avant le codage."],
 ["<b>Niveau</b>", "Unitaire · intégration · système · acceptation · régression · bêta", "À quelle échelle on teste (voir E5)"],
 ["<b>Caractéristique</b>", "Fonctionnel · performance · stress · utilisabilité · sécurité", "Quelle qualité on vérifie"]], [18, 26, 56])}
{H("Boîte noire ou blanche ? (TD1 ex. 3)")}
{T(["Situation", "Réponse", "Pourquoi"], [
 ["A. Message correct si mot de passe incorrect", "<b>Noire</b>", "On regarde seulement entrée → sortie"], ["B. Toutes les instructions if exécutées au moins une fois", "<b>Blanche</b>", "Couverture du code"],
 ["C. Moteur de recherche sans regarder le code", "<b>Noire</b>", "Spécification seule"], ["D. Analyse des boucles et conditions", "<b>Blanche</b>", "Structure du code"]], [52, 14, 34])}
{KEY("Mot-clé « code / if / boucle / couverture » → BLANCHE. Mot-clé « spécification / message affiché / sans le code » → NOIRE. On peut combiner les deux.")}
""")

add("E5", E, "Les niveaux de test et le cycle en V", f"""
{CLAIR("On teste <b>du plus petit au plus grand</b> : une fonction, puis les fonctions ensemble, puis l'application entière, puis le client l'accepte. Chaque niveau vérifie une étape de conception.")}
{_cycle_v()}
{T(["Niveau", "Boîte", "Ce qu'il vérifie", "Exemple"], [
 ["<b>Unitaire</b>", "Blanche", "Une portion de code (classe, fonction) ; objectifs : <b>couverture de code</b> et <b>de données</b>", "calculerTotal()"],
 ["<b>Intégration</b>", "Noire ou blanche", "Les composants communiquent bien entre eux et avec l'environnement du client", "Paiement → commande"],
 ["<b>Fonctionnel</b>", "Noire", "Les fonctionnalités des spécifications fonctionnelles", "Achat complet"],
 ["<b>Système</b>", "Noire", "Les exigences <b>non fonctionnelles</b> : stress, performance, utilisabilité", "10 000 utilisateurs"],
 ["<b>Acceptation</b>", "Noire", "Tests formalisés et exigés <b>par le client</b> pour accepter le produit", "Recette client"],
 ["<b>Régression</b>", "—", "Une modification n'a pas d'effet de bord (sous-ensemble des tests)", "Après correction"],
 ["<b>Bêta-tests</b>", "—", "Produit quasi fini distribué à des utilisateurs qui remontent les problèmes", "Version bêta"]], [15, 13, 50, 22])}
{KEY("Cycle en V : la conception (à gauche) PRODUIT les plans de test, les tests (à droite) les EXÉCUTENT, au même niveau.")}
""")

add("E6", E, "Tests système, régression, bêta · principes", f"""
{CLAIR("Les tests système regardent <b>comment</b> le logiciel se comporte (vite ? sous charge ? facile ?). Les tests de régression vérifient qu'<b>une correction n'a rien cassé ailleurs</b>.")}
{T(["Test système", "Définition du cours", "Exemple du cours"], [
 ["<b>Stress</b>", "Tester <b>au-delà</b> des attentes non fonctionnelles du client", "Sauvegarde prévue 2 fois/jour → tester 3 fois/jour"],
 ["<b>Performance</b>", "Évaluer par rapport à des exigences de performance données", "Moteur de recherche : réponse < 30 ms"],
 ["<b>Utilisabilité</b>", "Effort d'apprentissage demandé à un utilisateur normal", "Prise en main sans formation"]], [18, 46, 36])}
{H("Régression et non-régression")}
{UL(["<b>Tests de régression</b> : sous-ensemble des tests originaux, rejoués pour vérifier qu'une modification n'a pas d'<b>effet de bord</b> ; utile car rejouer tous les tests coûte cher.",
 "<b>Test de non-régression</b> : vérifier que la <b>correction des erreurs</b> n'a pas affecté les parties déjà développées et testées.",
 "En DevOps, la suite de régression est <b>automatisée</b> et rejouée à chaque commit (CI)."])}
{H("Couverture (tests unitaires)")}
{T(["Couverture", "Ce qu'on vise"], [["<b>Du code</b>", "Chaque ligne : appels, boucles, décisions, décisions multiples"], ["<b>Des données</b>", "Données valides, invalides, peu de données, trop de données"]], [22, 78])}
{H("Les 4 principes du cours")}
{OL(["Si possible, faire tester par un <b>autre développeur</b>.", "Ne jamais partir du principe qu'un test ne trouvera pas d'erreur.", "Examiner et <b>mémoriser les rapports</b> de tests.", "À la moindre modification, <b>refaire les tests</b> (non-régression)."])}
""")

add("E7", E, "Concevoir des cas de test : classes et valeurs limites", f"""
{CLAIR("On ne peut pas tout tester. On découpe les entrées en <b>groupes qui se comportent pareil</b> (classes d'équivalence) et on teste <b>les bords</b> de chaque groupe, là où les bugs se cachent (valeurs limites).")}
{H("Méthode en 5 étapes (celle de la solution du prof)")}
{OL(["Lire chaque <b>règle métier</b> et noter ses bornes (min, max, inclus / exclu).", "Pour chaque règle : <b>1 cas nominal</b> (valeur normale).", "Ajouter les <b>limites</b> : min−1, min, min+1, max−1, max, max+1.",
 "Ajouter les <b>erreurs</b> : vide, négatif, décimal, texte, format faux, code inexistant.", "Ajouter les <b>combinaisons</b> de règles, la <b>régression</b> et le <b>bout-en-bout</b>."])}
{T(["Règle", "Valeurs à tester", "Attendu"], [
 ["Passagers 1 à 9", "0 · 1 · 2 · 8 · 9 · 10 · −1 · 2,5 · abc", "1-9 acceptés ; le reste refusé"],
 ["Étudiant 18-25 ans inclus", "17 · 18 · 25 · 26", "18 et 25 acceptés ; 17 et 26 refusés"],
 ["Senior ≥ 60 ans", "59 · 60 · 61", "60 et 61 acceptés"], ["Enfant < 12 ans", "11 · 12 · 1", "11 et 1 : −50 % ; 12 : plein tarif"],
 ["Date ≤ J+90, pas passée", "hier · aujourd'hui · J+1 · J+89 · J+90 · J+91 · vide", "hier, J+91, vide refusés"],
 ["Promo si montant ≥ 300 DH", "299 · 300 · 301", "300 et 301 : promo appliquée"],
 ["Âge ≥ 18 (TP JUnit)", "20 · 18 · 15 · 0 · −5", "true pour 20 et 18"]], [26, 44, 30])}
{H("Colonnes obligatoires d'un cas de test")}
<div class="calc">ID · Description · Préconditions · Données de test · Étapes · Résultat attendu · Type (nominal / limite / erreur / combinaison / régression)</div>
{KEY("Pourquoi tester 18 ? Parce que l'erreur la plus fréquente est « > » au lieu de « ≥ » : seule la valeur limite la révèle.")}
""")

add("E8", E, "Plan Qualité Projet (PQP) et plan de tests", f"""
{CLAIR("Le <b>PQP</b> dit <b>comment l'équipe garantit la qualité</b> de tout le projet (qui, quels tests, quels outils, quels moyens). Le <b>plan de tests</b> dit <b>comment se déroule une campagne de tests</b> précise.")}
{H("PQP : la stratégie de test y est détaillée. Il définit…")}
{OL(["l'<b>organisation</b> à mettre en place (équipe de tests) ;", "les <b>responsabilités</b> et relations entre intervenants ;", "les <b>types et objectifs de tests</b> pour chaque niveau (unitaire, intégration, validation) ;", "les <b>outils</b> utilisés ;", "les <b>moyens et délais</b> investis dans les tests."])}
{H("Plan de tests : document obligatoire")}
{UL(["Il existe <b>autant de plans de tests que de phases</b> de qualification ; on teste du <b>général au particulier</b>.", "But : un programme pour vérifier que le logiciel satisfait les <b>spécifications</b> et la <b>conception</b>."])}
{T(["Un plan de tests doit…", "Concrètement"], [
 ["Définir les éléments à tester et leur <b>ordre</b>", "Planifier les tests"], ["Décrire l'<b>environnement</b> de tests", "Préproduction, BDD de test, paiement simulé"],
 ["Définir les <b>procédures</b>", "Processus, historisation, traçabilité, reporting, suivi, contrôle"],
 ["Constituer les <b>fiches de tests</b>", "Actions, jeux de données, résultats attendus → ensemble = <b>dossier de tests</b>"],
 ["Fixer les <b>critères d'arrêt</b>", "Couverture atteinte · nombre d'erreurs trouvées · temps imparti"],
 ["Déterminer la <b>priorisation</b> des défaillances", "Échelle 1-6 (voir E9)"]], [42, 58])}
{KEY("PQP = niveau PROJET (stratégie, organisation). Plan de tests = niveau CAMPAGNE (quoi, comment, quand s'arrêter). Rapport de tests = RÉSULTATS.")}
""")

add("E9", E, "Priorisation des défaillances · rapport de tests · fiche d'anomalie", f"""
{CLAIR("Quand un test échoue, on ouvre une <b>fiche d'anomalie</b> et on lui donne une <b>priorité</b> pour savoir quoi corriger en premier. Le <b>rapport de tests</b> résume toute la campagne.")}
{H("Échelle de priorité 1-6 du cours (à savoir)")}
{T(["Priorité", "Description"], [
 ["<b>1 – Fatal</b>", "Impossible de continuer les tests à cause de la sévérité des défaillances"],
 ["<b>2 – Critique</b>", "Les tests peuvent continuer mais l'application <b>ne peut pas passer en production</b>"],
 ["<b>3 – Majeur</b>", "Peut passer en production mais des exigences fonctionnelles <b>importantes</b> ne sont pas satisfaites"],
 ["<b>4 – Medium</b>", "Peut passer en production ; exigences fonctionnelles sans très grand impact non satisfaites"],
 ["<b>5 – Mineur</b>", "Peut passer en production ; à corriger mais sans impact sur les exigences métier"],
 ["<b>6 – Cosmétique</b>", "Interface (couleurs, police…) sans relation avec les exigences du client"]], [20, 80])}
<p class="sm">Le TD MediShop utilise une variante : 1 Critique · 2 Majeure · 3 Moyenne · 4 Mineure · 5 Faible · 6 Cosmétique. Utiliser <b>celle de l'énoncé</b>.</p>
{H("Rapport de tests : synthèse de 5 actions")}
{OL(["<b>Exécuter</b> les fiches de tests.", "<b>Analyser</b> : comparer attendu / obtenu (les mesures sont très importantes).", "Émettre des <b>fiches de non-conformité</b> (fiches d'anomalie / de bug), liées à la gestion des corrections.", "<b>Consigner</b> tous les résultats.", "Rédiger les <b>comptes rendus</b> ; leur somme = le rapport de tests."])}
<div class="calc">Taux de réussite = tests conformes ÷ tests exécutés × 100   (ex. 5 ÷ 8 × 100 = 62,5 %)</div>
{T(["Fiche d'anomalie : champs", ""], [["ID · titre · date · testeur · version testée", "Étapes pour reproduire · attendu · obtenu"], ["Priorité / sévérité · statut (ouverte, corrigée, vérifiée, close)", "Cas de test lié · capture · développeur assigné"]], [50, 50])}
""")

add("E10", E, "Automatisation des tests : JUnit et Selenium (théorie)", f"""
{CLAIR("<b>Automatiser</b>, c'est utiliser un logiciel pour exécuter les tests et vérifier les résultats à notre place. <b>JUnit</b> teste le code (unitaire) ; <b>Selenium</b> pilote un navigateur comme un utilisateur (interface web).")}
<p class="sm">Définition du cours : l'automatisation des tests est « l'utilisation de logiciels pour exécuter ou supporter des activités de tests : gestion, conception, exécution des tests ou vérification des résultats ».</p>
{T(["JUnit 5", "Rôle"], [["@Test", "Déclare une méthode de test"], ["@BeforeEach / @AfterEach", "Préparer / nettoyer avant / après <b>chaque</b> test"], ["@ParameterizedTest", "Même test avec plusieurs jeux de données"],
 ["assertEquals(attendu, obtenu [, delta])", "Égalité (delta pour les décimaux)"], ["assertTrue / assertFalse", "Condition vraie / fausse"], ["assertThrows(Type.class, …)", "Une exception doit être levée (division par zéro)"]], [42, 58])}
{T(["Selenium WebDriver", "Rôle"], [["driver.get(url)", "Ouvrir une page"], ["findElement(By.id / name / cssSelector)", "Trouver un élément"], ["sendKeys · click · getText", "Saisir · cliquer · lire"],
 ["isSelected · isDisplayed · Select", "Case cochée ? visible ? liste déroulante"], ["WebDriverWait + ExpectedConditions", "<b>Attente explicite</b> d'un élément"], ["driver.quit()", "Fermer le navigateur"]], [42, 58])}
{H("Questions de bilan du TP (réponses courtes)")}
{T(["Question", "Réponse"], [
 ["Test unitaire vs test automatisé d'interface ?", "Unitaire : une fonction, en boîte blanche, rapide, sans navigateur. Interface (Selenium) : parcours utilisateur en boîte noire, plus lent et plus fragile."],
 ["Pourquoi tester limites et erreurs ?", "Les bugs se concentrent aux bornes (≥ au lieu de >) et sur les entrées invalides (null, vide)."],
 ["Pourquoi séparer préparation et nettoyage ?", "Chaque test part d'un état propre : tests <b>indépendants</b>, pas de navigateur resté ouvert."],
 ["Attente explicite plutôt que Thread.sleep() ?", "Elle attend juste le temps nécessaire (condition) : plus rapide et plus fiable qu'une pause fixe."]], [36, 64])}
""")

add("E11", E, "Écrire un scénario de test (cas, scénario, fiche)", f"""
{CLAIR("Un <b>cas de test</b> vérifie <b>une règle</b> avec <b>une donnée</b>. Un <b>scénario de test</b> enchaîne les actions d'un utilisateur <b>du début à la fin</b> d'un parcours, avec un <b>résultat attendu à chaque étape</b>.")}
{T(["Terme", "Définition", "Exemple"], [
 ["<b>Cas de test</b>", "Une condition à vérifier : données + résultat attendu", "Étudiant 26 ans → billet refusé"],
 ["<b>Scénario de test</b>", "Suite ordonnée d'étapes (action → résultat attendu) qui couvre un parcours", "Se connecter → réserver → payer → recevoir la confirmation"],
 ["<b>Fiche de test</b>", "Document qui décrit un test : actions, jeux de données, résultats attendus", "Fiche « Paiement par carte »"],
 ["<b>Suite / campagne</b>", "Ensemble de tests exécutés ensemble sur une version", "Campagne de recette v1.2"]], [18, 46, 36])}
{H("Modèle de scénario (à recopier à l'examen)")}
{T(["Rubrique", "Contenu"], [["ID · titre · type", "SC-01 · Achat d'un produit par carte · nominal (bout-en-bout)"], ["Objectif", "Vérifier qu'un client connecté peut acheter et payer"],
 ["Préconditions", "Compte client actif, produit en stock, paiement simulé disponible"], ["Données", "client.test / Test@2026 · produit A × 2 · carte 4111…"],
 ["Postconditions", "Commande enregistrée une seule fois, stock diminué de 2"]], [24, 76])}
{T(["N°", "Action de l'utilisateur", "Résultat attendu (vérifiable)"], [
 ["1", "Ouvrir l'application et se connecter", "Page d'accueil avec le nom du client"], ["2", "Ajouter le produit A (quantité 2) au panier", "Panier : 2 articles, 240 DH"],
 ["3", "Valider le panier et choisir « carte »", "Formulaire de paiement affiché"], ["4", "Saisir la carte et payer", "Message « Paiement accepté »"],
 ["5", "Ouvrir « Mes commandes »", "Une commande « confirmée » de 240 DH"]], [7, 46, 47])}
{H("Format « Étant donné / Quand / Alors » (Gherkin)")}
<div class="calc">Étant donné un client connecté avec 2 produits A (240 DH) dans son panier<br>Quand il paie par carte avec un solde suffisant<br>Alors la commande est confirmée une seule fois et le stock diminue de 2</div>
{T(["Type de scénario", "Ce qu'il couvre"], [["<b>Nominal</b>", "Le chemin normal, tout est valide"], ["<b>Alternatif</b>", "Une variante valide (PayPal au lieu de carte, code promo)"],
 ["<b>Erreur / exception</b>", "Donnée invalide, refus, panne d'un service"], ["<b>Limite</b>", "Valeurs aux bornes"], ["<b>Bout-en-bout</b>", "Tout le parcours, à travers tous les modules"]], [26, 74])}
{KEY("Chaque étape = UNE action + UN résultat observable. Pas de « vérifier que ça marche » : écrire CE QU'ON DOIT VOIR (message, montant, statut).")}
""")

add("E12", E, "Calculs du testeur : limites, nombre de cas, couverture", f"""
{CLAIR("Quatre calculs reviennent toujours. Écris-les <b>en entier</b> sur la copie : formule → remplacement → résultat → conclusion.")}
{CALC([("Règle", "passagers de 1 à 9 inclus → min = 1, max = 9"),
 ("Formule", "min−1 · min · min+1 · max−1 · max · max+1"),
 ("Remplacer", "1−1 · 1 · 1+1 · 9−1 · 9 · 9+1"),
 ("Résultat", "0 · 1 · 2 · 8 · 9 · 10 → valides : 1, 2, 8, 9 · invalides : 0, 10"),
 ("Borne d'un seul côté", "« ≥ 300 » → 299 (refus) · 300 (accepté) · 301 (accepté)")], "Calcul 1 — valeurs limites d'une plage [min ; max]")}
{CALC([("Classes", "calculer_prix : prix → 1 valide (&gt; 0) + 1 invalide (≤ 0) · quantité → 1 valide (1-100) + 2 invalides (&lt; 1, &gt; 100)"),
 ("Règle", "1 cas avec TOUTES les classes valides + 1 cas par classe invalide"),
 ("Calculer", "1 + (1 + 2) = 4 cas minimum"),
 ("+ limites", "quantité 1 et 100 (valides), prix −10 (erreur) → 7 cas, comme le corrigé X2")], "Calcul 2 — combien de cas de test ? (classes d'équivalence)")}
{H("Calcul 3 — table de décision : n conditions → 2<sup>n</sup> règles")}
<p class="sm">TRAIN20 a 3 conditions → 2<sup>3</sup> = <b>8</b> combinaisons. V = vrai, F = faux. Une seule colonne donne la promo.</p>
{T(["Condition", "R1", "R2", "R3", "R4", "R5", "R6", "R7", "R8"], [
 ["C1 : ≥ 2 passagers", "V", "V", "V", "V", "F", "F", "F", "F"],
 ["C2 : montant ≥ 300 DH", "V", "V", "F", "F", "V", "V", "F", "F"],
 ["C3 : ni étudiant ni senior", "V", "F", "V", "F", "V", "F", "V", "F"],
 ["<b>Action : −20 % ?</b>", "<b>OUI</b>", "non", "non", "non", "non", "non", "non", "non"]], [28, 9, 9, 9, 9, 9, 9, 9, 9], cls="t ct")}
{CALC([("Code", "boolean verifierAge(int age) { return age &gt;= 18; } → 1 décision = 2 branches (vrai / faux)"),
 ("Formule", "couverture = éléments exécutés ÷ éléments total × 100"),
 ("Test 20 seul", "instructions : 1 ÷ 1 = 100 % · branches : 1 ÷ 2 × 100 = 50 %"),
 ("+ test 15", "branches : 2 ÷ 2 × 100 = 100 %"),
 ("Conclure", "100 % des instructions ne suffit pas : viser 100 % des branches (boîte blanche)")], "Calcul 4 — couverture de code")}
{KEY("Le jour J : chaque nombre de l'énoncé → calcul 1 ; chaque champ → calcul 2 ; plusieurs conditions combinées → calcul 3.")}
""")

# =================================================================== D DevOps expliqué
D = "D · DevOps expliqué pas à pas"

add("D0", D, "Résumé D : DevOps et CI/CD sur une page", f"""
{H("Schéma — le chemin d'une modification jusqu'à la production")}
{FLOW([("1 Commit", "git push"), ("2 Unitaires", "build + tests (CI)"), ("3 Acceptation", "boîte noire"), ("4 Perf.", "charge"), ("5 Exploratoires", "experts, manuels"), ("6 Prod", "déploiement")], dark=(0, 5), per_row=6)}
{T(["", "Intégration continue", "Livraison continue", "Déploiement continu"], [
 ["Quoi ?", "Build + tests à <b>chaque</b> modification", "CI + tout prêt à partir", "Tout part seul en production"],
 ["Mise en prod", "Non", "<b>Bouton humain</b> (when: manual)", "<b>Automatique</b>"]], [16, 28, 28, 28])}
{H("GitLab CI en une ligne")}
{FLOW([("push", "le code arrive"), ("fichier CI", "<i>.gitlab-ci.yml</i> décrit le pipeline"), ("stages", "build → test → deploy"), ("runner", "exécute les jobs"), ("artefacts", ".jar · dist/ · .apk")], dark=(3,))}
{RESUME(["DevOps = <b>collaboration + automatisation + amélioration continue</b>.",
 "Dev veut <b>livrer vite</b>, Ops veut la <b>stabilité</b> → l'automatisation les réconcilie.",
 "4 piliers <b>CAMS</b> : Culture · Automatisation · Mesure · Partage.",
 "Boucle 8 phases : Plan · Code · Build · Test · Release · Deploy · Operate · Monitor (+ feedback).",
 "CI = 4 pratiques : build quotidien · tests quotidiens · commits quotidiens · observation des changements.",
 "Les tests du cours (unitaire, acceptation, performance, régression) sont les <b>filtres</b> du pipeline."])}
{PIEGES(["Livraison continue ≠ déploiement continu (le bouton humain fait la différence).", "<b>-DskipTests</b> : les tests ne tournent pas, la CI ne protège plus rien.", "Le <b>runner</b> n'est pas GitLab : c'est l'agent (build-vm) qui exécute les jobs."])}
{REFS("D2", "D3", "D4", "P6")}
""")

add("D1", D, "Culture DevOps : définition, Dev vs Ops, CAMS", f"""
{CLAIR("Avant, les <b>développeurs</b> (Dev) voulaient livrer vite et les <b>exploitants</b> (Ops) voulaient que rien ne bouge. <b>DevOps</b> les fait travailler ensemble et <b>automatise</b> le chemin du code jusqu'à la production.")}
{T(["Définition", "Texte du cours"], [
 ["Simple", "Ensemble de techniques et d'outils facilitant le passage du développement à la production."],
 ["Complète", "Ensemble de pratiques qui met l'emphase sur l'<b>automatisation des processus</b> entre les équipes de développement et celles en charge du maintien en conditions opérationnelles."],
 ["Bien plus que ça", "Un modèle de fonctionnement de l'entreprise, un modèle d'interactions entre équipes, l'intégration du retour d'expérience : une <b>culture</b>."],
 ["Formule", "<b>DevOps = collaboration + automatisation + amélioration continue</b>"]], [18, 82])}
{T(["", "Dev (développement)", "Ops (exploitation / production)"], [["Objectif", "Modifier au moindre coût, <b>le plus vite possible</b>", "<b>Stabilité</b> du système, qualité"], ["Conflit", "« Je veux livrer »", "« Je ne veux pas de panne »"]], [16, 42, 42])}
<p class="sm">Antagonisme fort → <b>l'automatisation est au cœur de l'approche DevOps</b>.</p>
{H("Les 4 piliers de la culture DevOps (schéma du cours)")}
{T(["Pilier", "Ce que ça apporte"], [
 ["<b>Culture</b>", "Mode projet, agilité, créativité, mise en avant des compétences de chacun"],
 ["<b>Automatisation</b>", "Moins de temps de cycle, de coûts de livraison, d'erreurs et de stress ; livraisons fiables et rapides"],
 ["<b>Mesure</b>", "Détecter les incidents de façon proactive, anticiper pour respecter coûts, délais, périmètre"],
 ["<b>Partage</b>", "Une même cible partagée entre business, développement et exploitation : le « tous ensemble »"]], [18, 82])}
{H("Gains cités")}
{UL(["Gain de confiance entre équipes", "Accélération des livraisons et déploiements", "Résolution plus rapide des tickets", "Gestion plus efficace des tâches non planifiées"])}
""")

add("D2", D, "Boucle DevOps · CI · livraison et déploiement continus", f"""
{CLAIR("La boucle DevOps tourne <b>sans fin</b> : on planifie, code, compile, teste, publie, déploie, exploite, surveille… et ce qu'on observe alimente la prochaine planification.")}
{_devops_loop()}
{T(["", "Intégration continue (CI)", "Livraison continue", "Déploiement continu"], [
 ["Définition du cours", "Le logiciel est <b>reconstruit et testé à chaque modification</b> apportée par un programmeur", "CI + déploiement automatique : mise en production <b>rapide et fiable</b>, prête à tout moment", "Chaque modification passe <b>automatiquement</b> toute la chaîne jusqu'à la production : <b>plus d'intervention humaine</b>"],
 ["Avantages", "Détection rapide · qualité du code · moins de conflits d'intégration", "Livraison sans délai excessif ni risque · réactivité · délais réduits", "Mise à jour en temps réel · pas de temps d'arrêt · agilité maximale"],
 ["Mise en prod", "Non", "<b>Sur décision</b> (bouton : when: manual)", "<b>Automatique</b>"]], [14, 28, 29, 29])}
{H("Les 4 pratiques de l'intégration continue")}
{OL(["Construire une <b>version fonctionnelle chaque jour</b> (une version testable est toujours disponible).", "Exécuter les <b>tests quotidiennement</b> (erreurs et incompatibilités détectées tôt).",
 "<b>Commiter</b> les changements quotidiennement (développement incrémental, collaboration).", "Un <b>système d'observation des changements</b> vérifie le dépôt et réagit automatiquement."])}
{KEY("Livraison continue = prêt à déployer, un humain appuie sur le bouton. Déploiement continu = personne n'appuie, tout part en production si les tests passent.")}
""")

add("D3", D, "Les 6 étapes de la livraison continue · avantages DevOps", f"""
{CLAIR("La livraison continue est une <b>suite de filtres</b> : chaque modification doit passer tous les tests, du plus rapide au plus coûteux, avant d'arriver en production.")}
<div class="flow"><div class="st"><b>1 Commit</b>modification</div><div class="ar">→</div><div class="st"><b>2 Unitaires</b>CI</div><div class="ar">→</div><div class="st"><b>3 Acceptation</b>boîte noire</div><div class="ar">→</div><div class="st"><b>4 Perf.</b>charge</div><div class="ar">→</div><div class="st"><b>5 Exploratoires</b>experts</div><div class="ar">→</div><div class="st"><b>6 Prod</b>déploiement</div></div>
{T(["Étape", "Explication du cours"], [["1. Commit", "Le développeur envoie une modification"], ["2. Tests unitaires", "= intégration continue"],
 ["3. Validation fonctionnelle", "Tests <b>boîte noire</b> : le logiciel répond-il au besoin du client ? peuvent être automatisés"],
 ["4. Performance", "Le logiciel tient-il la <b>charge</b> ? passage à l'échelle"], ["5. Tests exploratoires", "<b>Non automatisés</b>, faits par des experts"], ["6. Déploiement", "Mise en production"]], [26, 74])}
{H("Lien avec le cours de test")}
{T(["Niveau de test (E5)", "Où dans le pipeline"], [["Unitaire", "Étape 2, à chaque commit"], ["Intégration / fonctionnel / acceptation", "Étape 3"], ["Système (performance, stress)", "Étape 4"], ["Régression", "Rejouée automatiquement à chaque commit"]], [44, 56])}
{H("Avantages DevOps (liste du cours)")}
<div class="two"><div>{UL(["Fourniture des produits accélérée et améliorée", "Problèmes résolus plus vite, complexité réduite", "Environnements d'exploitation plus stables", "Meilleure utilisation des ressources"])}</div>
<div>{UL(["Automatisation accrue", "Meilleure visibilité sur les résultats du système", "Innovation renforcée"])}</div></div>
""")

add("D4", D, "Git et pipeline CI/CD GitLab : la théorie du TP", f"""
{CLAIR("<b>Git</b> garde l'historique du code et permet de travailler à plusieurs. <b>GitLab CI</b> lit le fichier <b>.gitlab-ci.yml</b> et, à chaque push, fait exécuter les étapes (build, test, deploy) par un <b>runner</b>.")}
{_ci_arch()}
{T(["Notion Git", "Définition"], [["Dépôt (repository)", "Projet versionné : fichiers + historique"], ["Commit", "Instantané enregistré des modifications, avec un message"], ["Branche", "Ligne de développement parallèle (main, feature/…)"],
 ["Merge", "Fusion d'une branche dans une autre ; conflit si les mêmes lignes ont changé"], ["clone · pull · push", "Copier le dépôt · récupérer · envoyer vers le serveur"]], [26, 74])}
{T(["Notion GitLab CI", "Définition"], [["Pipeline", "Ensemble des jobs déclenché par un push"], ["Stage", "Étape ordonnée (build → test → deploy) ; jobs d'un même stage en parallèle"],
 ["Job", "Tâche avec un <b>script</b> (ex. mvnw clean package, npm run build, flutter build apk)"], ["Runner", "Agent installé sur build-vm qui <b>exécute</b> les jobs ; executor shell ou docker ; choisi par <b>tags</b>"],
 ["Artefact", "Fichier produit et conservé pour les étapes suivantes (.jar, dist/, .apk)"], ["when: manual", "Job lancé au clic « Play » → <b>livraison</b> continue (pas déploiement continu)"],
 ["Clé SSH", "Connexion sans mot de passe build-vm → prod-vm (scp, ssh)"], ["Service systemd", "Lance et redémarre le backend (Restart=on-failure)"]], [26, 74])}
{KEY("Pourquoi 3 machines ? Séparer les rôles : le serveur de code, la machine qui construit, la production. Un build qui plante ne touche ni GitLab ni la prod.")}
""")

# =================================================================== X TD corrigés
X = "X · TD corrigés (théorie)"

add("X0", X, "Résumé X : les TD et la technique de chaque exercice", f"""
{CLAIR("Chaque exercice de TD correspond à <b>une technique</b>. Reconnais la technique, applique-la, et la réponse vient toute seule.")}
{T(["Exercice", "Technique à utiliser", "Cours", "Corrigé"], [
 ["TD1 ex. 1 connexion", "Un cas par message + chaque champ vide seul, puis tous vides", "E7", "X1"],
 ["TD1 ex. 2 nombre pair", "Chaîne erreur → défaut → défaillance", "E2", "X1"],
 ["TD1 ex. 3 noire / blanche", "Mots-clés : code / if / boucle → blanche ; spécification → noire", "E4", "X1"],
 ["TD1 ex. 4 calculer_prix", "Classes d'équivalence + valeurs limites", "E12", "X2"],
 ["TD1 ex. 5 type de test", "À quelle <b>échelle</b> ? fonction / modules / tout / charge / après correction", "E5", "X2"],
 ["Cours calculer_age", "Fixer une <b>date de référence</b>, puis limites (anniversaire)", "E7", "X2"],
 ["MediShop ex. 1-3", "PQP : rôle, objectifs, responsabilités, outils", "E8", "X3"],
 ["MediShop ex. 4-8", "Priorité par le risque · calcul · taux · priorité 1-6 · go / no-go", "E9", "X4"],
 ["Tachegest", "Plan de test : 9 rubriques + tableau de cas", "E8", "X5"]], [24, 52, 10, 14], cls="t ct")}
{CALC([("Formule", "taux de réussite = tests conformes ÷ tests exécutés × 100"),
 ("Remplacer", "mini-projet P5 : 13 conformes sur 15 exécutés → 13 ÷ 15 × 100"),
 ("Calculer", "13 ÷ 15 = 0,8667 → × 100 = 86,7 %"),
 ("Conclure", "comparer au seuil du PQP (ex. 95 %) + vérifier les anomalies critiques ouvertes")], "Calcul type — taux de réussite d'une campagne")}
{RESUME(["Erreur = humain · défaut = code · défaillance = visible.", "Cas de test toujours en <b>tableau</b> avec un <b>type</b> (nominal, limite, erreur).",
 "Livrable seulement si taux ≥ seuil <b>ET</b> 0 anomalie critique ouverte.", "Priorité : ce qui touche l'<b>argent</b> ou la <b>sécurité</b> passe en premier."])}
{KEY("Fais XS1, XS2 et XS3 seul (sujets sans réponse), PUIS corrige-toi avec X1 à X5.")}
""")

add("XS1", X, "Sujet TD1 — 5 exercices + calculer_age (sans réponse)", f"""
{SJ("TD1 Test logiciel · ≈ 45 min · documents autorisés", '''
<p><b>Exercice 1.</b> Une application possède une fonction de connexion avec : nom d'utilisateur, mot de passe. Règles :<br>(1) les deux informations sont correctes → « Connexion réussie » ;<br>(2) une information est incorrecte → « Identifiants incorrects » ;<br>(3) un champ est vide → « Champs obligatoires ».<br><i>Écrire les cas de test.</i></p>
<p><b>Exercice 2.</b> Un développeur doit programmer une fonction qui indique si un nombre est pair. Il écrit : <b>si nombre % 2 == 1 afficher "Nombre pair"</b>. Pour 4, le programme affiche « Nombre pair ». Pour 3, il affiche aussi « Nombre pair ».<br>(1) Quelle est l'erreur ? (2) Quel est le défaut ? (3) Quelle est la défaillance ?</p>
<p><b>Exercice 3.</b> Boîte noire ou boîte blanche ?<br>A. Le testeur vérifie qu'une page de connexion affiche le bon message si le mot de passe est incorrect.<br>B. Le développeur vérifie que toutes les instructions if d'une fonction ont été exécutées au moins une fois.<br>C. Le testeur vérifie qu'un moteur de recherche retourne les résultats attendus sans regarder le code source.<br>D. Le développeur analyse les boucles et les conditions du code.</p>
<p><b>Exercice 4.</b> Fonction <b>calculer_prix(prix, quantité)</b>. Spécification : prix &gt; 0 ; quantité entre 1 et 100 ; retourne prix × quantité. <i>Créer 5 cas de test.</i></p>
<p><b>Exercice 5.</b> Associer chaque situation à un type (unitaire, intégration, fonctionnel, performance, régression) :<br>1. tester une seule fonction calculerTotal()<br>2. le module de paiement communique avec le module de commande<br>3. l'application complète respecte les exigences fonctionnelles<br>4. le système supporte 10 000 utilisateurs simultanés<br>5. après une correction, les anciennes fonctionnalités marchent toujours.</p>
<p><b>Exercice du cours.</b> <b>calculer_age("YYYY-MM-DD")</b> renvoie l'âge en années. <i>Proposer les cas de test (valides, limites, erreurs).</i></p>''')}
{METHODE(["<b>Ex. 1</b> : croise « correct / incorrect » pour chaque champ, puis « vide » pour chaque champ seul et les deux ensemble. Mets une colonne <b>Type</b>.",
 "<b>Ex. 2</b> : erreur = ce que l'<b>humain</b> a mal pensé · défaut = la <b>ligne de code</b> fausse · défaillance = ce qu'on <b>voit</b> pour 3 (regarde aussi ce qui se passe pour 4).",
 "<b>Ex. 3</b> : le mot « code, if, boucle » → blanche ; « message, résultat, sans le code » → noire (E4).",
 "<b>Ex. 4</b> : calcul 1 et 2 de la page E12 : limites de la quantité (0, 1, 100, 101) et prix 0 / négatif. Écris le résultat calculé (prix × quantité).",
 "<b>Ex. 5</b> : demande-toi « à quelle échelle ? » : une fonction, deux modules, tout le logiciel, la charge, après une correction (E5).",
 "<b>calculer_age</b> : écris d'abord une <b>date de référence</b> ; teste l'anniversaire aujourd'hui / demain, né aujourd'hui, date future, mauvais format, 30 février, 29 février."])}
{REFS("X1", "X2", label="corrigé")}
""")

add("XS2", X, "Sujet TD PQP « MediShop » — exercices 1 à 5", f"""
{SJ("TD PQP et plan de test · ≈ 60 min (ex. 1-8) · documents autorisés", '''
<p>La société <b>MediShop</b> développe une application web de vente de produits pharmaceutiques et de parapharmacie. Les clients pourront créer un compte, consulter le catalogue, ajouter des produits au panier, calculer le montant de leur commande, payer en ligne et consulter leur historique. Une première version est disponible.</p>
<p>Avant la mise en production, le chef de projet demande à l'équipe qualité : un <b>PQP</b>, un <b>plan de tests</b> détaillé, des <b>fiches de tests</b>, des <b>critères</b> pour décider si l'application peut être livrée. Tests en <b>préproduction</b>, base de données de test, <b>paiement simulé</b>.</p>
<p><b>Exercice 1.</b><br>(1) Définir le rôle du PQP dans MediShop.<br>(2) Citer quatre objectifs du PQP.<br>(3) Préciser les responsabilités : chef de projet · responsable qualité · testeurs · développeurs · responsable métier.</p>
<p><b>Exercice 2.</b> Type de test le plus adapté (unitaire, intégration, validation, sécurité, non-régression) :<br>· le calcul de deux prix est correct<br>· le paiement transmet le résultat à la commande<br>· un client peut faire un achat complet<br>· un client ne peut pas consulter le compte d'un autre<br>· la suppression d'un produit fonctionne toujours après une correction.</p>
<p><b>Exercice 3.</b><br>(1) Proposer quatre outils de test et leur rôle.<br>(2) Citer trois critères de qualité à respecter avant la livraison.</p>
<p><b>Exercice 4.</b> Fonctionnalités : F1 création de compte · F2 connexion · F3 catalogue · F4 ajout / suppression au panier · F5 calcul du total · F6 paiement en ligne · F7 confirmation de commande · F8 historique.<br>(1) Classer par priorité avant la mise en production.<br>(2) Justifier les trois premières.</p>
<p><b>Exercice 5.</b> Produit A 120 DH · produit B 80 DH · produit C 50 DH. Le client achète <b>2 A et 1 B</b>.<br>(1) Calculer le montant total attendu (hors frais).<br>(2) Proposer les données pour une connexion réussie et une connexion échouée.<br>(3) Décrire l'environnement matériel et logiciel de la campagne.</p>''')}
{METHODE(["<b>Ex. 1</b> : PQP = niveau <b>projet</b>. Reprends les 5 points du cours (organisation, responsabilités, types de tests par niveau, outils, moyens et délais) et applique-les à MediShop (E8).",
 "<b>Ex. 2</b> : une fonction → unitaire ; deux modules → intégration ; tout le parcours → validation ; accès interdit → sécurité ; « après une correction » → non-régression.",
 "<b>Ex. 3</b> : un outil par besoin (unitaire, interface web, charge, API, suivi des bugs, CI).",
 "<b>Ex. 4</b> : classe par <b>risque</b> : argent du client, accès aux données de santé, puis le reste.",
 "<b>Ex. 5</b> : formule Σ (quantité × prix unitaire), écris chaque produit puis la somme ; pour la connexion, un cas valide + 3 cas d'échec."])}
{REFS("X3", "X4", label="corrigé")}
""")

add("XS3", X, "Sujet MediShop ex. 7-8 et plan « Tachegest »", f"""
{SJ("TD PQP (suite) + exercice du cours PQP · ≈ 35 min · documents autorisés", '''
<p><b>Exercice 7.</b> Après l'exécution des tests, le responsable qualité obtient :</p>''' + T(["ID", "Fonctionnalité", "Résultat attendu", "Résultat obtenu"], [
 ["T01", "Création de compte", "Compte créé", "Conforme"], ["T02", "Connexion", "Accès autorisé", "Conforme"], ["T03", "Ajout au panier", "Produit ajouté", "Produit non ajouté"],
 ["T04", "Calcul du total", "Total correct", "Total incorrect"], ["T05", "Paiement", "Paiement confirmé", "Conforme"], ["T06", "Confirmation de commande", "Une commande enregistrée", "Deux commandes enregistrées"],
 ["T07", "Historique", "Commandes affichées", "Conforme"], ["T08", "Suppression du panier", "Produit supprimé", "Conforme"]], [8, 30, 30, 32], cls="t") + '''
<p>(1) Identifier les tests réussis et échoués. (2) Calculer le taux de réussite. (3) Identifier les anomalies. (4) Attribuer une priorité : 1 Critique · 2 Majeure · 3 Moyenne · 4 Mineure · 5 Faible · 6 Cosmétique.</p>
<p><b>Exercice 8.</b> Proposer au moins <b>cinq critères</b> pour déclarer la campagne terminée. L'application peut-elle être livrée avec ces résultats ? Justifier.</p>
<p><b>Exercice du cours (PQP).</b> Rédiger un <b>plan de test</b> pour les fonctionnalités de base de l'application de gestion de tâches <b>« Tachegest »</b> : créer, modifier, supprimer une tâche, priorité, date limite, consultation et tri.</p>''')}
{METHODE(["<b>Ex. 7</b> : compte les « Conforme » ; taux = conformes ÷ exécutés × 100 (X0). Pour chaque échec : quel est le <b>risque</b> pour le client (achat bloqué ? mauvais montant ? double débit ?) → priorité.",
 "<b>Ex. 8</b> : critères d'arrêt du cours (E8) + seuil de taux + anomalies critiques. Décision = compare TES chiffres à TES critères.",
 "<b>Tachegest</b> : rubriques objectif · périmètre · approche · environnement · rôles · critères d'entrée · critères d'arrêt · livrables · risques, puis un tableau de cas (nominal, vide, date passée, tri, liste vide, régression)."])}
{REFS("X4", "X5", label="corrigé")}
""")

add("X1", X, "TD1 — exercices 1 à 3 corrigés", f"""
{Q("Ex. 1", "Cas de test de la connexion (2 champs ; 3 messages)")}
{T(["ID", "Description", "Données de test", "Résultat attendu", "Type"], [
 ["CT1", "Les deux corrects", "admin / 1234", "Connexion réussie", "Nominal"], ["CT2", "Mot de passe incorrect", "admin / 9999", "Identifiants incorrects", "Erreur"],
 ["CT3", "Utilisateur incorrect", "inconnu / 1234", "Identifiants incorrects", "Erreur"], ["CT4", "Les deux incorrects", "inconnu / 9999", "Identifiants incorrects", "Erreur"],
 ["CT5", "Utilisateur vide", "« » / 1234", "Champs obligatoires", "Erreur"], ["CT6", "Mot de passe vide", "admin / « »", "Champs obligatoires", "Erreur"],
 ["CT7", "Les deux vides", "« » / « »", "Champs obligatoires", "Limite"]], [8, 28, 22, 28, 14], cls="t ct")}
{Q("Ex. 2", "si nombre % 2 == 1 → « Nombre pair »")}
{A("<p><b>Erreur</b> (humaine) : le développeur s'est trompé de logique, il a écrit <b>== 1</b> au lieu de <b>== 0</b> (erreur de logique).</p><p><b>Défaut</b> (dans le code) : la condition <b>nombre % 2 == 1</b>, état interne invalide du programme.</p><p><b>Défaillance</b> (visible) : pour 3, le programme affiche « Nombre pair » : résultat observé ≠ attendu (« impair »). Remarque : avec ce code, 4 n'afficherait rien, ce qui est aussi une défaillance.</p>")}
{Q("Ex. 3", "Boîte noire ou blanche")}
{A("A <b>noire</b> · B <b>blanche</b> (couverture des if) · C <b>noire</b> (sans le code) · D <b>blanche</b> (boucles et conditions).")}
{KEY("Pour l'ex. 2, recopier la phrase du cours : « On constate une ANOMALIE due à un DÉFAUT du logiciel dû à une ERREUR du programmeur. »")}
""")

add("X2", X, "TD1 — exercices 4 et 5 · exercice du cours calculer_age", f"""
{Q("Ex. 4", "calculer_prix(prix, quantité) : prix > 0 ; 1 ≤ quantité ≤ 100 ; retour prix × quantité")}
{T(["ID", "Données", "Attendu", "Type"], [
 ["CT1", "prix 50, qté 3", "150", "Nominal"], ["CT2", "prix 50, qté 1", "50", "Limite basse"], ["CT3", "prix 50, qté 100", "5 000", "Limite haute"],
 ["CT4", "prix 50, qté 0", "Erreur : quantité invalide", "Limite (min−1)"], ["CT5", "prix 50, qté 101", "Erreur", "Limite (max+1)"],
 ["CT6", "prix 0, qté 3", "Erreur : prix > 0", "Limite"], ["CT7", "prix −10, qté 3", "Erreur", "Erreur"]], [10, 32, 34, 24], cls="t ct")}
{Q("Ex. 5", "Associer la situation au type de test")}
{T(["Situation", "Type"], [["1. Une seule fonction calculerTotal()", "<b>Unitaire</b>"], ["2. Paiement communique avec commande", "<b>Intégration</b>"], ["3. Application complète vs exigences fonctionnelles", "<b>Fonctionnel</b>"],
 ["4. 10 000 utilisateurs simultanés", "<b>Performance</b> (système)"], ["5. Anciennes fonctions après correction", "<b>Régression</b>"]], [70, 30])}
{Q("Cours", "calculer_age(\"YYYY-MM-DD\") → âge en années (référence : aujourd'hui = 2026-09-13)")}
{T(["Entrée", "Attendu", "Description / type"], [
 ["2000-01-15", "26", "Date valide · nominal"], ["2000-09-13", "26", "Anniversaire aujourd'hui · limite"], ["2000-09-14", "25", "Anniversaire demain · limite"],
 ["2026-09-13", "0", "Né aujourd'hui · limite"], ["2030-01-01", "Erreur : date future", "Erreur"], ["13/09/2000", "Erreur : format", "Format incorrect"],
 ["2000-02-30", "Erreur : date inexistante", "Format correct, date invalide"], ["2004-02-29", "22", "Année bissextile"], ["« » (vide)", "Erreur", "Erreur"]], [24, 30, 46], cls="t ct")}
{KEY("Toujours FIXER une date de référence dans les hypothèses : sinon le résultat attendu change chaque jour.")}
""")

add("X3", X, "TD PQP MediShop — exercices 1 à 3", f"""
{Q("1.1", "Rôle du PQP dans MediShop")}
{A("<p><b>Document de référence qui définit comment la qualité est garantie avant la mise en production.</b></p><p>Contenu : organisation de l'équipe de tests · responsabilités · types et objectifs de tests par niveau · outils · moyens et délais.</p><p>Pour MediShop (santé + paiement), il cadre les tests en préproduction et les critères de livraison.</p>")}
{Q("1.2", "Quatre objectifs du PQP")}
{A("Définir l'organisation (équipe de tests) · fixer les responsabilités · définir types et objectifs de tests par niveau · choisir les outils · fixer moyens et délais (en citer 4).")}
{Q("1.3", "Responsabilités")}
{T(["Intervenant", "Responsabilités"], [
 ["Chef de projet", "Planifie, alloue ressources et délais, suit l'avancement, décide de la livraison (go / no-go) avec le RQ"],
 ["Responsable qualité", "Rédige et fait valider le PQP, définit critères de qualité et d'arrêt, suit les indicateurs, valide le rapport de tests"],
 ["Testeurs", "Conçoivent les fiches de tests, exécutent, consignent les résultats, émettent les fiches d'anomalie, rejouent la non-régression"],
 ["Développeurs", "Tests unitaires, corrigent les anomalies, livrent les versions corrigées"],
 ["Responsable métier", "Exprime et valide les règles métier (prix, commande), participe à la recette (acceptation)"]], [24, 76])}
{Q("2", "Type de test le plus adapté")}
{T(["Situation", "Type"], [["Calcul de deux prix", "Unitaire"], ["Paiement transmet le résultat à la commande", "Intégration"], ["Achat complet", "Validation"],
 ["Pas d'accès au compte d'un autre client", "Sécurité"], ["Suppression d'un produit après une correction", "Non-régression"]], [70, 30])}
{Q("3", "Outils et critères de qualité")}
{T(["Outil", "Rôle"], [["JUnit", "Tests unitaires automatisés"], ["Selenium", "Tests d'interface web automatisés"], ["JMeter", "Tests de performance / charge"],
 ["Postman", "Tests d'API (intégration)"], ["Jira / Mantis", "Suivi des anomalies"], ["GitLab CI", "Exécution automatique à chaque commit"]], [24, 76])}
{A("Critères de qualité : <b>exactitude</b> des calculs · <b>sécurité</b> (données de santé, paiement) · <b>fiabilité / disponibilité</b> · performance · utilisabilité.")}
""")

add("X4", X, "TD PQP MediShop — exercices 4, 5, 7 et 8", f"""
{Q("4", "Priorité des fonctionnalités avant mise en production")}
{A("<p>1 <b>F6 Paiement</b> · 2 <b>F5 Calcul du total</b> · 3 <b>F2 Connexion</b> · 4 F7 Confirmation · 5 F4 Panier · 6 F1 Création de compte · 7 F3 Catalogue · 8 F8 Historique.</p><p>Justification : F6 et F5 touchent l'<b>argent</b> du client (risque financier et juridique) ; F2 protège l'<b>accès aux comptes</b> et aux données de santé. Tout ordre justifié par le risque est accepté.</p>")}
{Q("5", "Calcul, données de connexion, environnement")}
<div class="calc">Total = 2 × 120 + 1 × 80 = 240 + 80 = 320 DH</div>
{A("<p>Connexion réussie : compte existant en base de test (client.test@medishop.ma / Test@2026). Échouée : bon email + mauvais mot de passe ; email inexistant ; champs vides.</p><p>Environnement : serveur de <b>préproduction</b>, base de données de test (données fictives), <b>paiement simulé</b> (sandbox), navigateurs Chrome / Firefox / Edge + mobile, postes testeurs, outils (JUnit, Selenium, Jira).</p>")}
{Q("7", "Résultats de la campagne")}
{T(["Test", "Verdict", "Anomalie", "Priorité (1-6 du TD)"], [
 ["T01, T02, T05, T07, T08", "Réussis (5)", "—", "—"], ["T03 Ajout au panier", "Échec", "Produit non ajouté : achat impossible", "<b>1 Critique</b>"],
 ["T04 Calcul du total", "Échec", "Total incorrect : mauvais montant facturé", "<b>1 Critique</b>"], ["T06 Confirmation", "Échec", "Deux commandes enregistrées (double débit possible)", "<b>1 Critique</b> (au min. 2)"]], [24, 14, 42, 20], cls="t ct")}
<div class="calc">Taux de réussite = 5 ÷ 8 × 100 = 62,5 %</div>
{Q("8", "Critères d'arrêt et décision")}
{A("<p>Critères : 100 % des tests prioritaires exécutés · taux de réussite ≥ seuil du PQP (ex. 95 %) · <b>0 anomalie critique ou majeure ouverte</b> · 100 % des exigences couvertes · non-régression réussie après corrections · rapport validé par le RQ et le métier.</p><p><b>Décision : NON livrable.</b> 62,5 % et 3 anomalies critiques sur le parcours d'achat (panier, total, double commande, cf. double débit bancaire de 2006). Corriger → rejouer T03, T04, T06 + non-régression → nouvelle décision.</p>")}
""")

add("X5", X, "Exercice du cours : plan de test « Tachegest »", f"""
{Q("Ex.", "Rédiger un plan de test pour les fonctionnalités de base de Tachegest")}
{T(["Rubrique", "Contenu"], [
 ["1. Objectif", "Valider création, modification, suppression, priorités, dates limites, consultation et tri des tâches"],
 ["2. Périmètre", "<b>Inclus</b> : CRUD, priorité, date limite, tri. <b>Exclus</b> : performance avancée, version mobile"],
 ["3. Approche", "Unitaires (règles de validation) → intégration (API ↔ base) → fonctionnels boîte noire → non-régression"],
 ["4. Environnement", "Serveur de test, base de données de test, navigateurs Chrome / Firefox, comptes de test"],
 ["5. Rôles", "Chef de projet · responsable qualité · testeurs · développeurs"],
 ["6. Critères d'entrée", "Version installée, données de test chargées, fiches de tests validées"],
 ["7. Critères d'arrêt", "100 % des cas exécutés, 0 anomalie fatale / critique ouverte, taux ≥ 95 %"],
 ["8. Livrables", "Fiches de tests, fiches d'anomalie, rapport de tests"], ["9. Risques", "Environnement indisponible, spécifications floues, retard de livraison"]], [22, 78])}
{T(["ID", "Cas de test", "Données", "Attendu", "Type"], [
 ["TC01", "Créer une tâche complète", "Titre « Rapport », priorité haute, 20/12", "Tâche créée et listée", "Nominal"],
 ["TC02", "Créer sans titre", "Titre vide", "Message « titre obligatoire »", "Erreur"],
 ["TC03", "Date limite passée", "01/01/2020", "Refus ou avertissement", "Limite"], ["TC04", "Modifier la priorité", "haute → basse", "Priorité mise à jour", "Nominal"],
 ["TC05", "Supprimer une tâche", "Confirmer la suppression", "Tâche retirée de la liste", "Nominal"], ["TC06", "Trier par priorité", "3 tâches haute / moyenne / basse", "Ordre haute → basse", "Nominal"],
 ["TC07", "Trier par date", "3 dates différentes", "Ordre croissant", "Nominal"], ["TC08", "Liste vide", "Aucune tâche", "Message « aucune tâche »", "Limite"],
 ["TC09", "Modifier puis trier", "TC04 + TC06", "Le tri reflète la modification", "Régression"]], [9, 22, 27, 28, 14], cls="t ct")}
""")

# =================================================================== C étude de cas
C = "C · Étude de cas « réservation de train »"

add("C0", C, "Résumé C : l'étude de cas « train » en schéma", f"""
{CLAIR("Le sujet donne <b>7 règles</b>. Pour chaque règle on écrit les mêmes familles de cas, puis on <b>combine</b> les règles qui se touchent (prix + promo + type de billet).")}
{FLOW([("Nominal", "1 cas normal par règle"), ("Limites", "chaque borne, des 2 côtés"), ("Erreurs", "vide, texte, code faux"), ("Combinaisons", "promo × enfant / étudiant / senior"), ("Régression", "paiement, double clic, bout-en-bout")], dark=(1,))}
{T(["Règle", "Nombres à surligner", "Valeurs limites"], [
 ["Date", "aujourd'hui autorisé · max J+90", "hier · aujourd'hui · J+90 · J+91"], ["Passagers", "1 à 9", "0 · 1 · 2 · 8 · 9 · 10"],
 ["Étudiant · senior · enfant", "18-25 inclus · ≥ 60 · &lt; 12", "17/18/25/26 · 59/60/61 · 11/12"], ["TRAIN20", "≥ 2 passagers · ≥ 300 DH", "1/2 passagers · 299/300/301 DH"]], [26, 36, 38], cls="t ct")}
{CALC([("Ordre", "(1) prix de chaque passager → (2) somme → (3) TRAIN20 si ≥ 2 passagers, ≥ 300 DH, ni étudiant ni senior"),
 ("Données", "PR11 : 1 enfant + 1 adulte + TRAIN20"),
 ("(1) Par passager", "enfant 200 × 0,50 = 100 DH · adulte 200 DH"),
 ("(2) Somme", "100 + 200 = 300 DH → 300 ≥ 300 : seuil atteint"),
 ("(3) Promo", "2 passagers, pas d'étudiant ni de senior → 300 × 0,80 = 240 DH")], "Calcul type — prix d'une réservation")}
{RESUME(["Écrire une <b>date de référence</b> (13/09/2026) → J+90 = 12/12/2026.", "Réductions <b>par passager</b> ; TRAIN20 sur le total.",
 "TRAIN20 <b>non cumulable</b> avec étudiant / senior, mais cumulable avec enfant.", "Réservation confirmée <b>seulement</b> si le paiement est accepté.",
 "15-20 cas bien choisis suffisent ; finir par les <b>points à clarifier</b>."])}
{PIEGES(["Seuil « ≥ 300 » : 300 est <b>inclus</b>.", "Oublier que J+91 est refusé et aujourd'hui accepté.", "Cumuler TRAIN20 avec un billet étudiant ou senior."])}
{REFS("C1", "C2", "C3", "C4", "E12")}
""")

add("CS1", C, "Sujet « réservation de billets de train » (sans réponse)", f"""
{SJ("Étude de cas du prof · ≈ 55 min · documents autorisés", '''
<p>On doit tester une fonctionnalité de <b>réservation de billets de train</b>. L'utilisateur saisit : une gare de départ, une gare d'arrivée, une date de voyage, le nombre de passagers, un code promotionnel éventuel, le type de billet.</p>
<p><b>1. Gare</b> : départ et arrivée obligatoires et différentes.</p>
<p><b>2. Date</b> : obligatoire ; impossible de réserver pour une date passée ; au maximum <b>90 jours</b> à l'avance ; réservation pour aujourd'hui autorisée.</p>
<p><b>3. Passagers</b> : minimum <b>1</b>, maximum <b>9</b> ; au-delà de 9, réservation refusée.</p>
<p><b>4. Type de billet</b> : Standard (tout le monde) · Étudiant (entre <b>18 et 25 ans inclus</b>) · Senior (<b>60 ans</b> minimum).</p>
<p><b>5. Prix</b> : Standard <b>200 DH</b>.<br>Réductions : étudiant −30 % · senior −40 % · enfant de moins de 12 ans −50 %.<br>La réduction enfant peut être combinée avec le code promotionnel ; les réductions étudiant et senior ne le peuvent pas.</p>
<p><b>6. Code TRAIN20</b> : −20 %.<br>Valable uniquement pour au moins <b>2 passagers</b> et si le montant avant promotion est <b>≥ 300 DH</b> ; non cumulable avec étudiant / senior ; un code inexistant génère une erreur ; un code vide = aucune promotion.</p>
<p><b>7. Paiement</b> : carte bancaire acceptée · PayPal accepté · solde insuffisant : refusé. La réservation n'est confirmée que si le paiement est accepté.</p>
<p><b>Question.</b> Construis les cas de test de cette fonctionnalité.<br>Pour chaque cas : 1. ID · 2. description · 3. préconditions · 4. données de test · 5. étapes · 6. résultat attendu · 7. type (nominal, limite, erreur…).<br>Couvre : les cas nominaux, les valeurs limites, les valeurs invalides, les <b>combinaisons de règles</b>, les cas de <b>régression</b> potentiels.</p>''')}
{METHODE(["Commence par tes <b>hypothèses</b> : date du jour choisie, âge connu de chaque passager, deux gares d'exemple.",
 "Règle par règle : 1 nominal + les limites (tableau de C0) + les erreurs (vide, texte, décimal, négatif).",
 "Prix : pour chaque cas, écris le <b>calcul</b> dans la colonne « résultat attendu » (ordre de calcul de C0).",
 "TRAIN20 : 3 conditions → fais la <b>table de décision</b> (E12, calcul 3), puis teste le seuil 299 / 300 / 301.",
 "Paiement : accepté, refusé, refus puis réessai, double clic → combien de réservations ?",
 "Termine par 2 <b>ambiguïtés</b> du texte à clarifier avec le métier."])}
{REFS("C2", "C3", "C4", label="corrigé")}
""")

add("C1", C, "Énoncé condensé · hypothèses · méthode", f"""
{CLAIR("On doit écrire les cas de test d'un formulaire de réservation : gares, date, passagers, type de billet, prix, code promo, paiement. La clé : <b>chaque règle → nominal + limites + erreurs</b>, puis les <b>combinaisons</b>.")}
{T(["Règle", "Détail"], [
 ["Gares", "Départ et arrivée obligatoires et différentes"], ["Date", "Obligatoire · pas dans le passé · aujourd'hui autorisé · max <b>J+90</b>"],
 ["Passagers", "<b>1 à 9</b> ; > 9 refusé"], ["Types", "Standard (tous) · Étudiant <b>18-25 inclus</b> · Senior <b>≥ 60</b>"],
 ["Prix", "Standard 200 DH · Étudiant −30 % · Senior −40 % · Enfant < 12 ans −50 %"],
 ["TRAIN20 (−20 %)", "≥ 2 passagers · montant avant promo <b>≥ 300 DH</b> · non cumulable étudiant / senior · cumulable enfant · code inexistant = erreur · vide = pas de promo"],
 ["Paiement", "Carte ou PayPal acceptés · solde insuffisant refusé · réservation confirmée <b>seulement si paiement accepté</b>"]], [20, 80])}
{H("Hypothèses écrites par le prof (à imiter)")}
{UL(["Date de référence <b>13/09/2026</b> → J+90 = 12/12/2026, J+91 = 13/12/2026.", "L'âge de chaque passager est connu ; réductions appliquées <b>par passager</b>.", "Gares d'exemple : Casablanca Voyageurs, Rabat Agdal."])}
{H("Familles de cas de la solution (≈ 120 cas)")}
{T(["Préfixe", "Famille", "Préfixe", "Famille"], [["G", "Gares", "C", "Code promo et non-cumul"], ["D", "Dates", "PR", "Calcul du prix"], ["P", "Passagers", "PAY", "Paiement"],
 ["T", "Types de billet", "CB / V", "Combinés / validation globale"], ["E", "Enfant", "REG / E2E", "Régression / bout-en-bout"]], [12, 38, 14, 36])}
{KEY("À l'examen, pas besoin de 120 cas : 15-20 cas bien choisis (1 nominal + toutes les limites + 2 combinaisons + paiement) suffisent, avec un tableau propre.")}
""")

add("C2", C, "Cas de test essentiels : gares, dates, passagers, âges", f"""
{T(["ID", "Description", "Données de test", "Résultat attendu", "Type"], [
 ["G01", "Gares valides", "Casablanca → Rabat", "Acceptées", "Nominal"], ["G02", "Départ vide", "« » → Rabat", "« Gare de départ obligatoire »", "Erreur"],
 ["G04", "Gares identiques", "Casablanca → Casablanca", "« Départ et arrivée différents »", "Erreur"], ["G05", "Deux gares vides", "« » → « »", "Les 2 champs signalés", "Erreur"],
 ["D02", "Aujourd'hui", "13/09/2026", "Acceptée", "Limite"], ["D03", "Hier", "12/09/2026", "Refusée : date passée", "Erreur"],
 ["D05", "J+90", "12/12/2026", "Acceptée", "Limite"], ["D06", "J+91", "13/12/2026", "Refusée : max 90 jours", "Limite"], ["D07", "Date vide", "« »", "« Date obligatoire »", "Erreur"],
 ["P01", "1 passager", "1", "Acceptée", "Limite"], ["P04", "9 passagers", "9", "Acceptée", "Limite"], ["P05", "0 passager", "0", "Refusée", "Erreur"],
 ["P06", "10 passagers", "10", "Refusée : max 9", "Limite"], ["P08", "Décimal / texte", "2,5 · abc", "Valeur refusée", "Erreur"],
 ["T04", "Étudiant 18 ans", "18, Étudiant", "Accepté, 140 DH", "Limite"], ["T05", "Étudiant 25 ans", "25, Étudiant", "Accepté, 140 DH", "Limite"],
 ["T06", "Étudiant 17 ans", "17, Étudiant", "Refusé", "Limite"], ["T07", "Étudiant 26 ans", "26, Étudiant", "Refusé", "Limite"],
 ["T09", "Senior 60 ans", "60, Senior", "Accepté, 120 DH", "Limite"], ["T11", "Senior 59 ans", "59, Senior", "Refusé", "Limite"],
 ["E01", "Enfant 11 ans", "11", "100 DH", "Nominal"], ["E02", "Enfant 12 ans", "12", "Plus de réduction enfant : 200 DH", "Limite"],
 ["D10", "Date valide → J+91", "14/09 puis 13/12", "Refusée après modification", "Régression"]], [8, 22, 26, 30, 14], cls="t ct")}
<p class="sm">Préconditions communes : application disponible, autres champs valides. Étapes : saisir les données → valider.</p>
{KEY("Valeurs à retenir : 0/1/2/8/9/10 passagers · 17/18/25/26 étudiant · 59/60/61 senior · 11/12 enfant · hier/aujourd'hui/J+90/J+91.")}
""")

add("C3", C, "Calcul des prix et code TRAIN20", f"""
{CLAIR("Ordre de calcul : <b>(1)</b> prix de chaque passager selon son type / âge → <b>(2)</b> somme = montant avant promo → <b>(3)</b> TRAIN20 seulement si ≥ 2 passagers, ≥ 300 DH, et aucun étudiant / senior.")}
{T(["ID", "Données", "Calcul", "Attendu", "Type"], [
 ["PR01", "1 adulte", "200", "200 DH", "Nominal"], ["PR03", "1 étudiant", "200 × 0,70", "140 DH", "Nominal"], ["PR04", "1 senior", "200 × 0,60", "120 DH", "Nominal"],
 ["PR05", "1 enfant < 12", "200 × 0,50", "100 DH", "Nominal"], ["PR06 / C01", "2 adultes + TRAIN20", "400 × 0,80", "320 DH", "Nominal"],
 ["PR07", "9 adultes", "9 × 200", "1 800 DH", "Limite"], ["PR08", "9 adultes + TRAIN20", "1 800 × 0,80", "1 440 DH", "Limite"],
 ["PR11", "Enfant + adulte + TRAIN20", "(100 + 200) = 300 ≥ 300 → × 0,80", "240 DH", "Combinaison"],
 ["PR12 / C03", "2 enfants + TRAIN20", "200 < 300 → promo refusée", "200 DH", "Limite"],
 ["C02", "1 adulte + TRAIN20", "< 2 passagers", "Promo refusée, 200 DH", "Limite"],
 ["C11", "2 étudiants + TRAIN20", "400 × 0,70 ; non cumulable", "280 DH, TRAIN20 refusé", "Combinaison"],
 ["C12", "2 seniors + TRAIN20", "400 × 0,60 ; non cumulable", "240 DH, TRAIN20 refusé", "Combinaison"],
 ["C06", "Code vide", "aucune promo", "Prix normal", "Nominal"], ["C07", "Code ABC123", "code inexistant", "Erreur « code inexistant »", "Erreur"],
 ["C08", "Code TRAIN21", "proche mais faux", "Erreur", "Erreur"]], [12, 26, 30, 20, 12], cls="t ct")}
{H("Bornes du seuil 300 DH")}
<div class="calc">C04 : montant = 300 DH, 2 passagers → promo APPLIQUÉE (≥)   ·   C05 : 301 DH → appliquée   ·   299 DH → refusée</div>
{KEY("Piège n° 1 de la solution : cumuler TRAIN20 avec étudiant / senior. Piège n° 2 : oublier que le seuil est ≥ 300 (300 inclus).")}
""")

add("C4", C, "Paiement · régression · bout-en-bout · ambiguïtés", f"""
{T(["ID", "Description", "Données", "Résultat attendu", "Type"], [
 ["PAY01", "Carte acceptée", "Carte valide, solde suffisant", "Paiement accepté, réservation confirmée", "Nominal"],
 ["PAY02", "PayPal accepté", "Compte approvisionné", "Accepté, confirmée", "Nominal"],
 ["PAY03", "Solde insuffisant (carte)", "Carte sans provision", "Refusé, réservation <b>non</b> confirmée", "Erreur"],
 ["PAY06", "Paiement échoué", "Paiement refusé", "Aucune réservation créée", "Régression"],
 ["PAY07", "Refus puis réessai OK", "1er refus, 2e accepté", "Confirmée <b>une seule fois</b>", "Régression"],
 ["PAY08", "Double clic sur Payer", "Clic rapide × 2", "Un seul paiement, une seule réservation", "Régression"]], [11, 22, 24, 31, 12], cls="t ct")}
{H("Bout-en-bout prioritaires (si le temps est limité)")}
{T(["ID", "Scénario", "Attendu"], [
 ["E2E01", "Casablanca → Rabat, aujourd'hui, 1 adulte, sans code, carte OK", "Confirmée, 200 DH"], ["E2E02", "J+1, 2 adultes, TRAIN20, carte OK", "Confirmée, 320 DH"],
 ["E2E03", "J+90, 9 adultes, TRAIN20, PayPal OK", "Confirmée, 1 440 DH"], ["E2E10", "Enfant + adulte + TRAIN20", "300 → 240 DH"],
 ["E2E11", "2 étudiants + TRAIN20", "TRAIN20 non appliqué, 280 DH"], ["E2E15", "Solde insuffisant", "Refusé, non confirmée"]], [12, 58, 30], cls="t ct")}
{H("Suite de régression (à automatiser)")}
<p class="sm">On rejoue après chaque modification les cas limites et à risque : G01, D02, D05, D06, P01, P04, P06, T04, T05, T07, T09, T11, C01, C02, C04, C07, C10, C11, C12, PAY01-03, PAY08.</p>
{H("Ambiguïtés relevées par le prof (à écrire en fin de copie)")}
{OL(["<b>Passagers d'âges différents</b> : type de billet par passager ou commun à la réservation ? âge saisi où ?",
 "<b>Ordre des réductions</b> : enfant + TRAIN20 = 200 × 0,50 × 0,80 = 80 DH ? TRAIN20 interdit pour toute la réservation ou seulement le billet étudiant ?"])}
{KEY("Écrire « Points à clarifier avec le métier » montre qu'on teste les SPÉCIFICATIONS, pas seulement le code : c'est ainsi que la solution du prof se termine.")}
""")

# =================================================================== P TP corrigés
P = "P · TP corrigés (scénarios + tests écrits)"

J_CALC = """class CalculatriceTest {
    private final Calculatrice c = new Calculatrice();

    @Test void addition()       { assertEquals(8,  c.addition(5, 3)); }
    @Test void soustraction()   { assertEquals(6,  c.soustraction(10, 4)); }
    @Test void multiplication() { assertEquals(10, c.multiplication(5, 2)); }
    @Test void division()       { assertEquals(5,  c.division(10, 2)); }

    @Test void divisionParZero() {
        assertThrows(ArithmeticException.class, () -> c.division(10, 0));
    }

    @ParameterizedTest
    @CsvSource({"2,3,5", "0,0,0", "-4,4,0", "100,200,300"})
    void additions(int a, int b, int attendu) {
        assertEquals(attendu, c.addition(a, b));
    }
}"""

J_COMPTE = """class CompteBancaireTest {
    private CompteBancaire compte;

    @BeforeEach void init() { compte = new CompteBancaire(100); }

    @Test void creation()  { assertEquals(100, compte.getSolde(), 0.001); }
    @Test void depot() {
        compte.deposer(50);
        assertEquals(150, compte.getSolde(), 0.001);
    }
    @Test void retrait() {
        compte.retirer(30);
        assertEquals(70, compte.getSolde(), 0.001);
    }
    @Test void depotNegatif() {
        assertThrows(IllegalArgumentException.class, () -> compte.deposer(-10));
    }
    @Test void retraitTropGrand() {
        assertThrows(IllegalArgumentException.class, () -> compte.retirer(150));
    }
    @Test void retraitZero() {
        assertThrows(IllegalArgumentException.class, () -> compte.retirer(0));
    }
}"""

J_LOGIN_SEL = """@BeforeEach void setUp()    { driver = new ChromeDriver();
                              wait = new WebDriverWait(driver, Duration.ofSeconds(10)); }
@AfterEach  void tearDown() { if (driver != null) driver.quit(); }

@Test void loginValide() {
    driver.get("https://the-internet.herokuapp.com/login");
    driver.findElement(By.id("username")).sendKeys("tomsmith");
    driver.findElement(By.id("password")).sendKeys("SuperSecretPassword!");
    driver.findElement(By.cssSelector("button[type='submit']")).click();
    WebElement msg = wait.until(
            ExpectedConditions.visibilityOfElementLocated(By.id("flash")));
    assertTrue(msg.getText().contains("You logged into a secure area!"));
}"""


def CODE(s):
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return f'<pre class="code">{s}</pre>'


add("P0", P, "Résumé P : JUnit, Selenium et pipeline en schémas", f"""
{H("Schéma 1 — un test JUnit (Arrange · Act · Assert)")}
{FLOW([("@BeforeEach", "créer l'objet neuf"), ("Arrange", "préparer les données"), ("Act", "appeler la méthode"), ("Assert", "comparer à l'attendu"), ("Verdict", "vert ou rouge")], dark=(3,))}
{H("Schéma 2 — un test Selenium")}
{FLOW([("driver.get", "ouvrir la page"), ("findElement", "By.id / name / css"), ("Agir", "sendKeys · click"), ("Attendre", "WebDriverWait"), ("Vérifier", "assert sur texte / état"), ("quit", "@AfterEach")], dark=(4,), per_row=6)}
{T(["Je veux vérifier…", "Assertion JUnit 5"], [
 ["un résultat exact (int, String)", "assertEquals(attendu, obtenu)"], ["un résultat décimal (double)", "assertEquals(attendu, obtenu, <b>0.001</b>)"],
 ["une validation vrai / faux", "assertTrue(…) · assertFalse(…)"], ["qu'une erreur est levée", "assertThrows(IllegalArgumentException.class, () -&gt; …)"],
 ["plusieurs données d'un coup", '@ParameterizedTest + @CsvSource({"2,3,5", "0,0,0"})']], [40, 60], cls="t ct")}
{RESUME(["Un test = <b>un</b> comportement ; tests <b>indépendants</b> (objet neuf avant chaque test).", "Toujours tester : nominal · <b>limite</b> · invalide · <b>null</b> · exception.",
 "Selenium : locator stable (id &gt; name &gt; css &gt; xpath), <b>attente explicite</b>, assertion finale, driver.quit().",
 "Pipeline : build → test → deploy ; un test rouge <b>bloque</b> le déploiement."])}
{PIEGES(["Thread.sleep() au lieu de WebDriverWait (tests instables).", "double sans delta.", "Cliquer une case sans lire son état (click() l'inverse).", "-DskipTests dans le pipeline."])}
{REFS("P1", "P2", "P3", "P4", "P5", "P6")}
""")

add("PS1", P, "Sujet TP JUnit — 6 classes à tester (sans réponse)", f"""
{SJ("TP 1 JUnit 5 + TP « test unitaire » · à écrire sur papier · ≈ 60 min", T(["Classe et code donné", "Travail demandé"], [
 ["<b>Calculatrice</b> : int addition, soustraction, multiplication, division(int a, int b) ; division lève une exception si b == 0", "Tester addition(5, 3), soustraction(10, 4), multiplication(5, 2), division(10, 2) et la division par zéro (@Test, assertEquals, assertThrows). Ajouter un @ParameterizedTest pour plusieurs additions."],
 ["<b>Utilisateur</b> : boolean verifierAge(int age) { return age &gt;= 18; }", "Un test pour 20, 18, 15, 0, −5 (attendu true, true, false, false, false). Question : pourquoi tester la valeur limite 18 ?"],
 ["<b>Authentification</b> : login(username, password) { return username.equals(&quot;admin&quot;) &amp;&amp; password.equals(&quot;1234&quot;); }", "Tester admin / 1234 · utilisateur incorrect · mot de passe incorrect · les deux incorrects. Que se passe-t-il si username vaut <b>null</b> ? Corriger la classe."],
 ["<b>Etudiant</b> : double calculerMoyenne(n1, n2, n3) = (n1 + n2 + n3) / 3", "Tester 10, 15, 20 (→ 15) · trois 0 · trois 15 · des notes décimales. Proposer une règle (notes 0 à 20) et ses tests."],
 ["<b>CompteBancaire</b>(double soldeInitial) : deposer(m) et retirer(m) lèvent IllegalArgumentException si m ≤ 0 ; retirer aussi si m &gt; solde", "Création avec 100 · dépôt de 50 → 150 · retrait de 30 → 70 · dépôt négatif · retrait &gt; solde · retrait de 0."],
 ["<b>UserValidator</b> : isValidEmail = non null, contient « @ » et « . » ; isValidPassword = non null et longueur ≥ 8", "Email : test@gmail.com · abc.com · null. Mot de passe : &quot;password123&quot; · &quot;abc&quot; · null."]], [44, 56], cls="t"))}
{METHODE(["Pour chaque classe : @BeforeEach qui crée l'objet, puis <b>un @Test par ligne</b> du travail demandé.",
 "Choisis l'assertion avec le tableau de P0 : résultat exact, double (delta), vrai / faux, exception.",
 "verifierAge : imagine que le développeur écrit « &gt; » au lieu de « &gt;= » : quel test échoue ?",
 "login avec null : quelle méthode est appelée sur null ? Inverse l'appel (&quot;admin&quot;.equals(…)).",
 "CompteBancaire : l'exception se teste avec une lambda : () -&gt; compte.retirer(…).",
 "UserValidator : cherche aussi la <b>limite</b> 7 / 8 caractères et un email faux qui passe quand même."])}
{REFS("P1", "P2", label="corrigé")}
""")

add("PS2", P, "Sujet TP Selenium, TD3 et TP CI/CD (sans réponse)", f"""
{SJ("TP 2 Selenium · TD 3 mini-projet · TP CI/CD GitLab · ≈ 60 min", '''
<p><b>A. TP Selenium (the-internet.herokuapp.com).</b><br>Ex. 5 : page /login, se connecter avec tomsmith / SuperSecretPassword!, puis avec un mauvais mot de passe ; vérifier le message.<br>Ex. 6 : page des 2 cases à cocher : cocher la 1re, décocher la 2e.<br>Ex. 7 : liste déroulante : choisir Option 1 puis Option 2.<br>Ex. 8 : envoyer le fichier test.txt et vérifier son nom.<br>Questions : pourquoi lire l'état d'une case avant de cliquer ? pourquoi sendKeys pour l'upload ? pourquoi WebDriverWait ?</p>
<p><b>B. TP Selenium 2.</b> Remplir et soumettre le formulaire de testpages (basic-html-form) et de demoqa (automation-practice-form) et vérifier la confirmation. Sur duckduckgo : chercher « Selenium » et vérifier que les résultats contiennent le mot ; tester une recherche vide.</p>
<p><b>C. TD 3 mini-projet « gestion des étudiants ».</b> Formulaire : nom, prénom, email, âge.<br>Partie A : tests JUnit de verifierEmail, verifierAge, calculerMoyenne, ajouterEtudiant.<br>Partie B : scénarios Selenium (ajout valide, email invalide, champ vide, doublon, âge invalide).<br>Partie C : synthèse (taux, anomalies).</p>
<p><b>D. TP CI/CD GitLab.</b> 3 machines : gitlab-vm, build-vm (runner), prod-vm.<br>(1) Écrire les scénarios de vérification du pipeline (code correct, test en échec, erreur de compilation, runner absent, clé SSH absente, déploiement manuel, smoke test, panne en production).<br>(2) Que pose « mvnw clean package -DskipTests » ? (3) Rôle des artefacts ?<br>(4) Pourquoi when: manual ? (5) Pourquoi un utilisateur « deployer » limité ?<br>(6) Pourquoi séparer build-vm et prod-vm ?</p>''')}
{METHODE(["<b>A-B</b> : pour chaque page, écris le scénario en 4 temps : ouvrir → trouver (locator) → agir → <b>vérifier</b> (texte, isSelected, option choisie). Un nominal + un cas d'erreur.",
 "<b>A, questions</b> : pense à ce que fait click() sur une case <b>déjà</b> cochée, à la fenêtre de fichiers du système, au chargement asynchrone.",
 "<b>C</b> : limites de l'âge, email sans @, liste vide pour la moyenne, doublon d'email ; synthèse = taux (X0) + 1 ligne par anomalie avec priorité.",
 "<b>D</b> : pour chaque situation, écris ce que GitLab <b>affiche</b> (vert, rouge, pending, deploy non exécuté…). Questions : relis D4 (runner, artefact, when: manual, moindre privilège)."])}
{REFS("P3", "P4", "P5", "P6", label="corrigé")}
""")

add("P1", P, "TP JUnit — calculatrice et vérification de l'âge", f"""
{CLAIR("Un test JUnit = <b>préparer</b> l'objet → <b>appeler</b> la méthode → <b>vérifier</b> le résultat avec une assertion (schéma « Arrange · Act · Assert »). Un test = un comportement précis.")}
{H("Exercice 1 — Calculatrice : cas de test")}
{T(["Test", "Appel", "Attendu", "Assertion"], [["T1", "addition(5, 3)", "8", "assertEquals"], ["T2", "soustraction(10, 4)", "6", "assertEquals"], ["T3", "multiplication(5, 2)", "10", "assertEquals"],
 ["T4", "division(10, 2)", "5", "assertEquals"], ["T5", "division(10, 0)", "ArithmeticException", "assertThrows"]], [10, 34, 30, 26], cls="t ct")}
{CODE(J_CALC)}
<p class="sm">En Java, 10 / 0 sur des <b>int</b> lève déjà ArithmeticException. Dans le TP « test unitaire », division lève <b>IllegalArgumentException</b> → adapter assertThrows à l'exception <b>spécifiée</b>.</p>
{H("Exercice 2 — verifierAge(age) : return age &gt;= 18")}
{T(["Âge", "Attendu", "Obtenu", "Verdict", "Type"], [["20", "true", "true", "Succès", "Nominal"], ["18", "true", "true", "Succès", "<b>Limite</b>"], ["15", "false", "false", "Succès", "Nominal"],
 ["0", "false", "false", "Succès", "Limite"], ["−5", "false", "false", "Succès", "Invalide"]], [14, 16, 16, 16, 38], cls="t ct")}
{A("<p><b>Pourquoi tester 18 ? C'est la valeur limite.</b></p><p>Si le développeur écrit <b>&gt; 18</b> au lieu de <b>&gt;= 18</b>, seuls les tests à 18 échouent ; 20 et 15 passent quand même.</p><p><b>Remarque</b> : −5 renvoie false sans erreur ; un âge négatif est une donnée invalide → proposer de lever IllegalArgumentException.</p>")}
""")

add("P2", P, "TP JUnit — authentification, moyenne, compte, validateur", f"""
{H("Exercice 3 — login(username, password)")}
{T(["Cas", "Données", "Attendu", "Assertion"], [["Identifiants corrects", "admin / 1234", "true", "assertTrue"], ["Utilisateur incorrect", "user / 1234", "false", "assertFalse"],
 ["Mot de passe incorrect", "admin / 0000", "false", "assertFalse"], ["Deux incorrects", "user / 0000", "false", "assertFalse"], ["username null", "null / 1234", "false (pas de NPE)", "assertFalse"]], [28, 26, 26, 20], cls="t ct")}
{A("Défaut : <b>username.equals(…)</b> lève NullPointerException si username vaut null. Correction : <b>return \"admin\".equals(username) &amp;&amp; \"1234\".equals(password);</b>")}
{H("Exercice 4 — calculerMoyenne(n1, n2, n3)")}
{T(["Notes", "Attendu", "Remarque"], [["10, 15, 20", "15", "Nominal"], ["0, 0, 0", "0", "Limite basse"], ["15, 15, 15", "15", "Notes égales"], ["12,5 · 13,75 · 14", "13,4167", "assertEquals(13.4167, m, 0.001) : <b>delta</b> obligatoire"],
 ["−1 ou 20,5", "IllegalArgumentException", "Après la règle « notes entre 0 et 20 »"], ["0 et 20", "acceptées", "Bornes incluses"]], [26, 28, 46], cls="t ct")}
{H("UserValidator")}
{T(["Méthode", "Entrée", "Attendu"], [["isValidEmail", "test@gmail.com", "true"], ["isValidEmail", "abc.com · null", "false · false"], ["isValidPassword", "\"password123\"", "true"],
 ["isValidPassword", "\"abc\" · null", "false · false"], ["isValidPassword (limite)", "7 caractères · 8 caractères", "false · true"]], [30, 40, 30], cls="t ct")}
{KEY("Limite de la validation : « a@.b » passe aussi (contient @ et .). Un bon testeur le signale : tests et spécification à compléter.")}
""")

add("P2B", P, "TP JUnit (suite) — CompteBancaire", f"""
{H("TP « test unitaire » — CompteBancaire (solde initial 100)")}
{T(["Test", "Action", "Attendu", "Assertion"], [["creation", "nouveau compte (100)", "solde = 100", "assertEquals"], ["depot", "deposer(50)", "solde = 150", "assertEquals"],
 ["retrait", "retirer(30)", "solde = 70", "assertEquals"], ["depotNegatif", "deposer(−10)", "IllegalArgumentException", "assertThrows"],
 ["retraitTropGrand", "retirer(150) &gt; solde", "IllegalArgumentException", "assertThrows"], ["retraitZero", "retirer(0)", "IllegalArgumentException", "assertThrows"]], [24, 28, 28, 20], cls="t ct")}
{CODE(J_COMPTE)}
{KEY("@BeforeEach recrée un compte à 100 avant CHAQUE test : les tests sont indépendants. Un double se compare avec un delta (0.001).")}
""")

add("P3", P, "TP Selenium — connexion, cases à cocher, liste, upload", f"""
{CLAIR("Un test Selenium = un <b>scénario utilisateur automatisé</b> : ouvrir la page → trouver l'élément (locator) → agir → <b>attendre</b> → vérifier ce qui s'affiche.")}
{T(["Ex.", "Scénario (étapes)", "Locators", "Vérification attendue"], [
 ["5 Login OK", "Ouvrir /login → saisir tomsmith / SuperSecretPassword! → Login", "By.id(\"username\"), By.id(\"password\"), button[type='submit']", "#flash contient « You logged into a secure area! »"],
 ["5 Login KO", "Même chose avec un mauvais mot de passe", "idem", "#flash contient « Your password is invalid! »"],
 ["6 Cases", "Lire l'état des 2 cases → cocher la 1re si décochée → décocher la 2e si cochée", "#checkboxes input (liste de 2)", "isSelected() : case 1 true, case 2 false"],
 ["7 Liste", "new Select(By.id(\"dropdown\")) → option 1 → option 2 → défaut", "By.id(\"dropdown\")", "getFirstSelectedOption().getText() = « Option 1 », puis « Option 2 » ; défaut « Please select an option »"],
 ["8 Upload", "Créer test.txt → sendKeys(chemin absolu) sur l'input file → Upload", "By.id(\"file-upload\"), By.id(\"file-submit\")", "#uploaded-files affiche « test.txt »"]], [12, 34, 28, 26], cls="t ct")}
{CODE(J_LOGIN_SEL)}
{H("Réponses aux questions du TP")}
{T(["Question", "Réponse"], [
 ["Pourquoi vérifier l'état avant de cliquer (ex. 6) ?", "click() <b>inverse</b> l'état : cliquer une case déjà cochée la décoche. On vérifie pour obtenir un résultat <b>déterministe</b> (la 2e case est cochée au départ)."],
 ["Pourquoi sendKeys pour l'upload ?", "La fenêtre de fichiers du système n'est pas pilotable par Selenium ; on écrit le chemin directement dans l'input."],
 ["Pourquoi WebDriverWait ?", "La page charge en asynchrone ; l'attente explicite évite les échecs aléatoires (tests « flaky »)."]], [34, 66])}
""")

add("P4", P, "TP Selenium — formulaires, recherche · exemple du prof", f"""
{T(["Page", "Scénario nominal", "Scénario d'erreur", "Vérification"], [
 ["testpages basic-html-form", "username, password, comments, cases cb2 et cb3, radio rd1, multi-select, liste dd5 → submit", "Soumettre sans username", "Page résultat : _valueusername = « estem », _valuedropdown = « dd5 »…"],
 ["demoqa automation-practice-form", "Prénom, nom, genre, mobile 10 chiffres → Submit", "Mobile à 9 chiffres ou prénom vide", "Nominal : fenêtre « Thanks for submitting the form ». Erreur : champ en rouge, pas de fenêtre"],
 ["duckduckgo", "Rechercher « Selenium »", "Recherche vide", "Les titres des résultats contiennent « Selenium » ; vide : on reste sur l'accueil, aucun résultat"]], [18, 32, 22, 28], cls="t ct")}
{H("Ce que montre l'exemple du prof (formulaire testpages)")}
{T(["Technique", "Pourquoi"], [
 ["WebDriverManager.chromedriver().setup()", "Télécharge le bon pilote Chrome automatiquement"],
 ["wait.until(visibilityOfElementLocated / elementToBeClickable)", "Attente explicite avant d'agir"],
 ["JavascriptExecutor : scrollIntoView", "Amener l'élément à l'écran sinon le clic peut échouer"],
 ["if (!cb2.isSelected()) cb2.click()", "Cocher seulement si nécessaire (état déterministe)"],
 ["Select : selectByIndex / selectByValue(\"dd5\")", "Manipuler les listes simples et multiples"],
 ["assertAll(…)", "Vérifier toutes les valeurs et voir <b>toutes</b> les erreurs d'un coup"],
 ["try … finally driver.quit()", "Toujours fermer le navigateur (dans l'exemple, quit et les assertions sont <b>en commentaire</b> : sans assertion, le test ne vérifie rien)"]], [44, 56])}
{KEY("Un script Selenium sans assertion n'est PAS un test : il « clique » mais ne rend aucun verdict. Le prof peut demander de le repérer.")}
{H("Structure d'une classe de test Selenium (TP)")}
{OL(["@BeforeEach : créer le driver (et l'attente).", "@Test : un scénario = un test (nominal, erreur…).", "@AfterEach : driver.quit() même si le test échoue.", "Locators stables : id &gt; name &gt; cssSelector &gt; xpath."])}
""")

add("P5", P, "TD 3 — mini-projet « gestion des étudiants » corrigé", f"""
{CLAIR("Formulaire : nom, prénom, email, âge. On teste les <b>règles</b> en unitaire (JUnit), puis le <b>parcours</b> dans le navigateur (Selenium), et on écrit une <b>synthèse</b>.")}
{H("Partie A — tests unitaires (JUnit)")}
{T(["Méthode", "Entrée", "Attendu", "Type"], [
 ["verifierEmail", "ali@estem.ma", "true", "Nominal"], ["verifierEmail", "ali.estem.ma (sans @)", "false", "Erreur"], ["verifierEmail", "« » · null", "false · false", "Erreur"],
 ["verifierAge", "20", "true", "Nominal"], ["verifierAge", "0 · −3", "false · false", "Limite · erreur"], ["verifierAge (règle 16-99)", "15 · 16 · 99 · 100", "false · true · true · false", "Limite"],
 ["calculerMoyenne", "[10, 14, 18]", "14.0 (delta 0.001)", "Nominal"], ["calculerMoyenne", "[] (liste vide)", "exception ou 0 selon la spécification", "Limite"],
 ["ajouterEtudiant", "étudiant valide", "liste +1", "Nominal"], ["ajouterEtudiant", "email déjà utilisé", "refus (exception), liste inchangée", "Erreur"]], [26, 28, 30, 16], cls="t ct")}
{H("Partie B — scénarios Selenium")}
{T(["ID", "Étapes", "Résultat attendu"], [
 ["SB1", "Ouvrir l'appli → formulaire → Ali, Ben, ali@estem.ma, 20 → Ajouter", "Ali Ben apparaît dans la liste"],
 ["SB2", "Même chose avec email « ali.estem.ma »", "Message « email invalide », étudiant non ajouté"],
 ["SB3", "Laisser le nom vide → Ajouter", "Message « champ obligatoire », non ajouté"],
 ["SB4", "Ajouter deux fois le même email", "2e ajout refusé (doublon)"],
 ["SB5", "Âge −1 ou « abc »", "Message de validation compréhensible"]], [8, 56, 36], cls="t ct")}
{H("Synthèse (livrable) — exemple de rédaction")}
<div class="calc">15 tests exécutés : 13 réussis, 2 échoués → taux de réussite 86,7 %.<br>ANO-01 (3 Majeur) : un email sans « . » après @ est accepté.<br>ANO-02 (4 Medium) : moyenne d'une liste vide renvoie NaN au lieu d'une erreur claire.</div>
""")

add("P6", P, "TP CI/CD GitLab — scénarios de vérification du pipeline", f"""
{CLAIR("On peut aussi <b>tester le pipeline</b> lui-même : pour chaque situation (code correct, test qui échoue, runner absent…), on écrit ce que GitLab doit afficher.")}
{T(["ID", "Situation", "Résultat attendu"], [
 ["CI-01", "Push d'un code correct sur main", "Pipeline lancé ; build-backend, build-frontend, build-mobile verts ; deploy en attente (manual)"],
 ["CI-02", "Un test unitaire échoue (stage test)", "Pipeline <b>rouge</b>, stage deploy <b>non exécuté</b>, développeur notifié"],
 ["CI-03", "Erreur de compilation Angular", "Job build-frontend en échec, pas d'artefact dist/"],
 ["CI-04", "Aucun runner avec le tag « shell »", "Jobs bloqués en <b>pending</b> (stuck)"],
 ["CI-05", "Clé SSH absente sur prod-vm", "Job deploy en échec à l'étape scp (Permission denied)"],
 ["CI-06", "Clic « Play » sur deploy", "JAR copié, service redémarré, systemctl status = active (running)"],
 ["CI-07", "Smoke test après déploiement", "API répond HTTP 200, Nginx sert la page Angular, APK présent dans /home/deploy/flutter"],
 ["CI-08", "Le backend plante en production", "systemd le relance (Restart=on-failure, 5 s)"]], [10, 34, 56], cls="t ct")}
{H("Questions de compréhension du TP (corrigé)")}
{T(["Question", "Réponse"], [
 ["Que pose « mvnw clean package <b>-DskipTests</b> » ?", "Les tests ne sont <b>pas exécutés</b> : la CI perd son intérêt (un bug part en production). Ajouter un stage test : mvnw test, npm test, flutter test."],
 ["Rôle des artefacts ?", "Transmettre le .jar, dist/ et l'.apk du build au deploy sans recompiler."],
 ["Pourquoi when: manual ?", "Garder une décision humaine avant la production → livraison continue."],
 ["Pourquoi un utilisateur « deployer » et NOPASSWD limité ?", "Moindre privilège : il peut seulement redémarrer backend.service."],
 ["Pourquoi séparer build-vm et prod-vm ?", "Un build lourd ou en échec ne dégrade pas la production."]], [36, 64])}
""")

# =================================================================== K études de cas d'application
K = "K · Études de cas d'application corrigées"

J_BIBLIO = """class BibliothequeTest {
    private final Bibliotheque b = new Bibliotheque();

    @ParameterizedTest
    @CsvSource({"0,0", "1,2", "24,48", "25,50", "26,50", "100,50"})
    void penalite(int jours, int attendu) {
        assertEquals(attendu, b.calculerPenalite(jours));
    }

    @Test void retardNegatif() {
        assertThrows(IllegalArgumentException.class, () -> b.calculerPenalite(-1));
    }
}"""

add("K0", K, "Résumé K : 3 études de cas, une seule méthode", f"""
{CLAIR("BankEasy, FoodGo et BiblioNet ont la <b>même forme</b> que l'étude de cas « train » et le TD MediShop : règles avec des nombres → niveaux de test → scénarios → cas de test → résultats de campagne.")}
{FLOW([("Surligner", "chaque NOMBRE de l'énoncé"), ("Niveaux", "unitaire, intégration, système, sécurité, acceptation"), ("Scénarios", "étapes + état final"), ("Cas de test", "limites des 2 côtés"), ("Campagne", "taux · priorité · fiche · décision")], dark=(3,))}
{T(["Cas", "Nombres à surligner", "Piège caché"], [
 ["BankEasy (virement)", "10 · 20 000 · 50 000 DH · 24 h · 0,5 % · 5 / 50 DH · OTP 6 chiffres, 3 min, 3 erreurs · 35 caractères", "Frais <b>bornés</b> entre 5 et 50 DH ; solde ≥ montant <b>+ frais</b>"],
 ["FoodGo (repas)", "11:00-22:59 · 50 DH · 1-10 articles · 10 km · 15 DH · 200 DH · −10 % · 500 DH", "Gratuité calculée <b>après</b> le coupon"],
 ["BiblioNet (livres)", "3 emprunts · 14 + 7 jours · 2 DH / jour · plafond 50 DH · 30 jours", "Pénalité <b>plafonnée</b> ; retard négatif = erreur"]], [20, 50, 30], cls="t ct")}
{CALC([("Règle", "frais externes = 0,5 % du montant, minimum 5 DH, maximum 50 DH"),
 ("Formule", "frais = montant × 0,005, puis ramener entre 5 et 50"),
 ("Remplacer", "virement externe de 4 000 DH → 4 000 × 0,005"),
 ("Calculer", "= 20 DH ; 5 ≤ 20 ≤ 50 → on garde 20 DH"),
 ("Conclure", "total débité = 4 000 + 20 = 4 020 DH (le solde doit couvrir 4 020)")], "Calcul type — un pourcentage avec minimum et maximum")}
{RESUME(["Chaque nombre = au moins 2 cas limites (juste dedans, juste dehors).", "Un scénario finit par une vérification d'<b>état</b> (solde, statut, compteur).",
 "Argent faux, double débit, faille de sécurité → priorité <b>critique</b>.", "Décision : NON livrable s'il reste une anomalie critique, même avec un bon taux."])}
{KEY("Fais KS1, KS2, KS3 au brouillon avant d'ouvrir K2-K3, K5-K6, K7-K8.")}
""")

add("KS1", K, "Sujet « BankEasy » — virement en ligne (sans réponse)", f"""
{SJ("Étude de cas d'application · 50 min · 20 points", '''
<p>La banque <b>BankEasy</b> ajoute le <b>virement en ligne</b> à son application web et mobile. Avant la mise en production, l'équipe qualité doit concevoir les tests.</p>''' + T(["N°", "Règle métier"], [
 ["R1", "Montant d'un virement : de <b>10 DH à 20 000 DH</b> inclus"], ["R2", "Plafond journalier cumulé : <b>50 000 DH</b> par client"],
 ["R3", "Bénéficiaire enregistré et activé : utilisable <b>24 h</b> après son ajout"],
 ["R4", "Frais : interne gratuit ; externe <b>0,5 %</b> du montant, minimum <b>5 DH</b>, maximum <b>50 DH</b>"], ["R5", "Le solde doit couvrir <b>montant + frais</b>"],
 ["R6", "Code OTP de <b>6 chiffres</b> par SMS, valable <b>3 min</b> ; <b>3 erreurs</b> → virement annulé, accès bloqué 30 min"],
 ["R7", "Motif facultatif, <b>35 caractères</b> maximum"], ["R8", "Débit <b>une seule fois</b>, après validation de l'OTP ; reçu affiché"]], [8, 92], cls="t") + '''
<p><b>Q1 (3 pts)</b> Niveau ou type de test de : calcul des frais · échange application ↔ service SMS · 2 000 virements par minute · virement sans OTP · validation par la direction.<br>
<b>Q2 (5 pts)</b> 3 scénarios : nominal, alternatif (OTP erroné puis correct), erreur (solde insuffisant).<br>
<b>Q3 (7 pts)</b> Au moins 15 cas de test (ID, description, données, résultat attendu, type) : limites, erreurs, combinaisons.<br>
<b>Q4 (5 pts)</b> 30 tests, 24 conformes. Anomalies :<br>· frais de 100 DH sur 20 000 DH · pas de blocage après 3 OTP faux<br>· bénéficiaire ajouté il y a 2 h accepté · 10 DH refusé<br>· « Virment » sur le bouton · historique en 6 s (exigé 3 s).<br>Taux, priorités (1-6), fiche d'anomalie, décision.</p>''')}
{METHODE(["<b>Q1</b> : une fonction → ? · deux composants → ? · charge → ? · contournement d'un contrôle → ? · le client valide → ? (E5, E6).",
 "<b>Q2</b> : préconditions (solde, bénéficiaire &gt; 24 h) puis étapes action → résultat ; calcule les frais (K0) ; finis par solde + historique.",
 "<b>Q3</b> : pour chaque nombre de R1-R7, la valeur pile et juste à côté (9,99 / 10 ; 23 h 59 / 24 h ; 3 min / 3 min 01 s ; 35 / 36 caractères).",
 "<b>Q4</b> : taux = conformes ÷ exécutés × 100 ; argent faux ou sécurité → critique ; libellé → cosmétique ; fiche = étapes, attendu, obtenu, cas lié."])}
{REFS("K2", "K3", label="corrigé")}
""")

add("KS2", K, "Sujet « FoodGo » — commande de repas (sans réponse)", f"""
{SJ("Étude de cas d'application · 50 min · 20 points", '''
<p><b>FoodGo</b> est une application mobile et web de commande de repas livrés à domicile. Elle communique avec les restaurants, un service de paiement et un service de cartographie (distance). Une version bêta est prête pour la recette.</p>''' + T(["N°", "Règle métier"], [
 ["R1", "Commandes acceptées de <b>11:00 à 22:59</b> (23:00 refusé)"], ["R2", "Panier minimum <b>50 DH</b> ; quantité de <b>1 à 10</b> par article"],
 ["R3", "Livraison si distance <b>≤ 10 km</b> ; frais <b>15 DH</b>, gratuits si panier <b>≥ 200 DH</b> (panier calculé <b>après</b> coupon)"],
 ["R4", "Coupon <b>BIENVENUE10</b> : −10 % sur le panier, 1re commande du compte uniquement ; code inconnu = erreur"],
 ["R5", "Paiement par carte (tout montant) ou <b>espèces si total ≤ 500 DH</b>"], ["R6", "Plat indisponible : impossible de l'ajouter au panier"],
 ["R7", "Après paiement accepté, commande envoyée au restaurant : statut « En préparation »"]], [8, 92], cls="t") + '''
<p><b>Q1 (4 pts)</b> Plan de test résumé : objectif, périmètre, niveaux de test, environnement, critères d'arrêt.<br>
<b>Q2 (4 pts)</b> 3 scénarios : nominal bout-en-bout, alternatif (coupon + espèces), erreur (paiement refusé).<br>
<b>Q3 (6 pts)</b> Cas de test des calculs et des limites (au moins 15).<br>
<b>Q4 (2 pts)</b> Tests d'intégration et suite de non-régression à prévoir.<br>
<b>Q5 (4 pts)</b> 40 tests, 33 conformes. Anomalies :<br>· frais facturés pour un panier de 200 DH · gratuité calculée avant le coupon<br>· commande acceptée à 23:00 · double débit sur double clic<br>· 11 articles acceptés · statut jamais « En préparation » · icône mal alignée.<br>Taux, priorités, décision.</p>''')}
{METHODE(["<b>Q1</b> : reprends les rubriques du plan Tachegest (X5) ; les niveaux vont de l'unitaire à l'acceptation (bêta).",
 "<b>Q2-Q3</b> : calcule dans l'ordre <b>panier → coupon → test du seuil 200 → frais</b>. Essaie un panier juste au-dessus de 200 avec le coupon : que devient-il ?",
 "<b>Q3</b> : limites de l'heure (10:59 / 11:00 / 22:59 / 23:00), du panier, des quantités, de la distance, des espèces (500 / 500,01).",
 "<b>Q4</b> : un test d'intégration par service externe (paiement, carte, restaurant). <b>Q5</b> : même méthode que KS1 Q4."])}
{REFS("K5", "K6", label="corrigé")}
""")

add("KS3", K, "Sujet « BiblioNet » — emprunts en ligne (sans réponse)", f"""
{SJ("Étude de cas d'application · ≈ 40 min · barème indicatif 20 points", '''
<p>La médiathèque <b>BiblioNet</b> gère les emprunts en ligne. Le développeur fournit les méthodes <b>calculerPenalite(joursRetard)</b>, <b>peutEmprunter(adherent)</b> et <b>dateRetour(dateEmprunt, prolonge)</b>.</p>''' + T(["N°", "Règle métier"], [
 ["R1", "Abonnement valide obligatoire (valable jusqu'au soir de sa date de fin)"], ["R2", "Au maximum <b>3 emprunts</b> en cours"],
 ["R3", "Durée <b>14 jours</b> ; <b>une</b> prolongation de 7 jours si le livre n'est pas réservé"],
 ["R4", "Pénalité <b>2 DH par jour</b> de retard, <b>plafonnée à 50 DH</b> ; retard négatif = erreur"],
 ["R5", "Un adhérent qui a un livre en retard ne peut plus emprunter ; retard &gt; 30 jours → compte suspendu"]], [8, 92], cls="t") + '''
<p><b>Q1 (6 pts)</b> Cas de test unitaires des 3 méthodes (entrée, attendu, type).<br>
<b>Q2 (5 pts)</b> Classe JUnit 5 de calculerPenalite (valeurs limites + exception).<br>
<b>Q3 (5 pts)</b> Scénarios d'interface (Selenium ou manuels).<br>
<b>Q4 (4 pts)</b> Tests d'intégration et suite de régression.</p>''')}
{CALC([("Formule", "pénalité = min(2 × jours, 50) ; jours &lt; 0 → exception"),
 ("Trouver la borne", "2 × jours = 50 → jours = 50 ÷ 2 = 25"),
 ("Valeurs à tester", "−1 · 0 · 1 · 24 · 25 · 26 · un grand nombre"),
 ("À toi", "calcule l'attendu de chaque valeur avec la formule, puis compare au corrigé")], "Méthode de calcul — trouver où le plafond commence")}
{METHODE(["<b>Q1</b> : peutEmprunter → limites 2 / 3 emprunts, abonnement fini hier / aujourd'hui, un livre en retard ; dateRetour → avec et sans prolongation (compte les jours sur un calendrier).",
 "<b>Q2</b> : @ParameterizedTest + @CsvSource pour les valeurs ci-dessus ; assertThrows pour −1.",
 "<b>Q3-Q4</b> : un scénario par règle (limite de 3, retard, prolongation, livre réservé) ; intégration = emprunts ↔ catalogue, réservations, e-mail, paiement."])}
{REFS("K7", "K8", label="corrigé")}
""")

# ---------------------------------------------------------------- cas 1 : virement bancaire
add("K1", K, "Cas 1 « BankEasy » — virement en ligne : énoncé", f"""
<p class="sm">Même forme que l'étude de cas « train » et le TD MediShop. Durée conseillée : 45-50 min.</p>
{BOX("Énoncé", "La banque BankEasy ajoute le <b>virement en ligne</b> à son application web et mobile. Avant la mise en production, l'équipe qualité doit concevoir les tests.", "g")}
{H("Règles métier")}
{T(["N°", "Règle"], [
 ["R1", "Montant d'un virement : <b>de 10 DH à 20 000 DH</b> inclus"],
 ["R2", "Plafond journalier cumulé : <b>50 000 DH</b> par client"],
 ["R3", "Bénéficiaire <b>enregistré</b> et activé : utilisable <b>24 h</b> après son ajout"],
 ["R4", "Frais : virement <b>interne</b> (même banque) gratuit ; <b>externe</b> : 0,5 % du montant, <b>minimum 5 DH, maximum 50 DH</b>"],
 ["R5", "Le solde doit couvrir <b>montant + frais</b>"],
 ["R6", "Code <b>OTP</b> de 6 chiffres envoyé par SMS, valable <b>3 minutes</b> ; <b>3 erreurs</b> → virement annulé et accès bloqué 30 min"],
 ["R7", "Motif facultatif, <b>35 caractères maximum</b>"],
 ["R8", "Le compte n'est débité qu'<b>une seule fois</b>, après validation de l'OTP ; un reçu est affiché"]], [8, 92])}
{H("Travail demandé")}
{OL(["Pour chaque élément, indiquer le niveau ou le type de test : calcul des frais · échange application ↔ service SMS · 2 000 virements par minute · tentative de virement sans OTP · validation par la direction. (3 pts)",
 "Rédiger 3 scénarios de test : nominal, alternatif (OTP erroné puis correct), erreur (solde insuffisant). (5 pts)",
 "Construire au moins 15 cas de test couvrant valeurs limites, erreurs et combinaisons (ID, description, données, résultat attendu, type). (7 pts)",
 "Campagne : 30 tests, 24 conformes. Anomalies :<br>· frais de 100 DH sur 20 000 DH · pas de blocage après 3 OTP faux<br>· bénéficiaire ajouté il y a 2 h accepté · 10 DH refusé<br>· « Virment » sur le bouton · historique en 6 s (exigé 3 s).<br>Calculer le taux, prioriser (1-6), rédiger une fiche d'anomalie, décider. (5 pts)"])}
{KEY("Lire l'énoncé en surlignant chaque NOMBRE : 10, 20 000, 50 000, 24 h, 0,5 %, 5, 50, 6 chiffres, 3 min, 3 erreurs, 35. Chaque nombre = au moins 2 cas limites.")}
""")

add("K2", K, "Cas 1 « BankEasy » — corrigé Q1 et Q2 (scénarios)", f"""
{Q("1", "Niveau / type de test", "3 pts")}
{T(["Élément", "Test", "Justification"], [["Calcul des frais", "<b>Unitaire</b> (boîte blanche)", "Une fonction isolée"], ["Application ↔ service SMS", "<b>Intégration</b>", "Communication entre composants"],
 ["2 000 virements / minute", "<b>Système : performance / charge</b>", "Exigence non fonctionnelle"], ["Virement sans OTP", "<b>Sécurité</b>", "Contournement d'un contrôle"],
 ["Validation par la direction", "<b>Acceptation</b> (recette)", "Exigée par le client"]], [30, 32, 38])}
{Q("2", "Scénarios de test", "5 pts")}
<p class="sm"><b>Préconditions communes</b> : client connecté, solde 10 000 DH, bénéficiaire externe « Sara » ajouté il y a plus de 24 h, plafond du jour non utilisé.</p>
{T(["SC-01 nominal — virement externe de 1 000 DH", "Résultat attendu"], [
 ["1. Ouvrir « Virement », choisir Sara, saisir 1 000 DH, motif « Loyer »", "Récapitulatif : 1 000 DH + frais 5 DH (0,5 % = 5) = 1 005 DH"],
 ["2. Confirmer", "SMS reçu, écran de saisie de l'OTP"], ["3. Saisir l'OTP correct dans les 3 min", "Reçu affiché, statut « exécuté »"],
 ["4. Consulter le solde et l'historique", "Solde 8 995 DH ; <b>une seule</b> ligne de débit"]], [56, 44], cls="t ct")}
{T(["SC-02 alternatif — OTP erroné puis correct", "Résultat attendu"], [
 ["1-2. Comme SC-01", "Écran OTP"], ["3. Saisir un OTP faux", "« Code incorrect, 2 essais restants », aucun débit"],
 ["4. Saisir l'OTP correct", "Virement exécuté, débit unique de 1 005 DH"]], [56, 44], cls="t ct")}
{T(["SC-03 erreur — solde insuffisant", "Résultat attendu"], [
 ["1. Solde 1 004 DH ; virement externe de 1 000 DH", "Total exigé 1 005 DH"], ["2. Confirmer", "Refus « solde insuffisant » <b>avant</b> l'envoi de l'OTP"],
 ["3. Vérifier solde et historique", "Solde inchangé, aucun virement créé"]], [56, 44], cls="t ct")}
{KEY("Un scénario se termine toujours par une vérification d'ÉTAT (solde, historique, statut), pas seulement par un message à l'écran.")}
""")

add("K3", K, "Cas 1 « BankEasy » — corrigé Q3 (cas de test) et Q4", f"""
{Q("3", "Cas de test", "7 pts")}
{T(["ID", "Description", "Données", "Attendu", "Type"], [
 ["V01", "Montant minimum", "10 DH interne", "Accepté, frais 0", "Limite"], ["V02", "Sous le minimum", "9,99 DH", "Refusé", "Limite"],
 ["V03", "Montant maximum", "20 000 DH externe", "Accepté, frais 50 (100 plafonné)", "Limite"], ["V04", "Au-dessus du max", "20 000,01 DH", "Refusé", "Limite"],
 ["V05", "Frais minimum", "500 DH externe", "0,5 % = 2,5 → 5 DH", "Limite"], ["V06", "Frais normaux", "4 000 DH externe", "20 DH", "Nominal"],
 ["V07", "Plafond atteint pile", "45 000 déjà + 5 000", "Accepté (50 000)", "Limite"], ["V08", "Plafond dépassé", "45 000 déjà + 5 000,01", "Refusé", "Limite"],
 ["V09", "Solde = montant + frais", "solde 1 005 ; 1 000 externe", "Accepté, solde 0", "Limite"], ["V10", "Solde juste insuffisant", "solde 1 004,99", "Refusé", "Limite"],
 ["V11", "Bénéficiaire récent", "ajouté il y a 23 h 59", "Refusé", "Limite"], ["V12", "Bénéficiaire activé", "ajouté il y a 24 h", "Accepté", "Limite"],
 ["V13", "OTP expiré", "saisi à 3 min 01 s", "Refusé, nouveau code proposé", "Limite"], ["V14", "3 OTP faux", "3 codes faux", "Annulé + accès bloqué 30 min", "Erreur"],
 ["V15", "OTP à 5 chiffres", "12345", "Format refusé", "Erreur"], ["V16", "Motif trop long", "36 caractères", "Refusé (35 accepté)", "Limite"],
 ["V17", "Double clic « Valider »", "2 clics rapides", "Un seul débit", "Régression"], ["V18", "Montant texte / négatif", "abc · −50", "Refusé", "Erreur"]], [8, 26, 26, 28, 12], cls="t ct")}
{Q("4", "Résultats", "5 pts")}
<div class="calc">Taux de réussite = 24 ÷ 30 × 100 = 80 %   ·   6 échecs = 6 anomalies</div>
{T(["Anomalie", "Priorité", "Raison"], [["Pas de blocage après 3 OTP faux", "<b>2 Critique</b>", "Faille de sécurité"], ["Bénéficiaire de 2 h accepté", "<b>2 Critique</b>", "Risque de fraude"],
 ["Frais de 100 DH (plafond ignoré)", "<b>2 Critique</b>", "Montant facturé faux"], ["10 DH refusé", "4 Medium", "Borne mal codée (&gt; au lieu de ≥)"],
 ["Historique en 6 s", "4 Medium", "Performance non conforme"], ["« Virment »", "6 Cosmétique", "Libellé"]], [38, 18, 44], cls="t ct")}
<div class="calc">FICHE ANO-02 · Titre : pas de blocage après 3 OTP erronés · Version 1.0-rc · Priorité 2 Critique<br>Étapes : virement 1 000 DH → saisir 3 OTP faux → saisir un 4e code<br>Attendu : annulation + blocage 30 min (R6) · Obtenu : 4e saisie possible, virement exécuté · Cas lié : V14</div>
{A("<b>Décision : NON livrable</b> (3 anomalies critiques, 80 %). Corriger → rejouer V03, V11-V14 + non-régression → nouvelle décision.")}
""")

# ---------------------------------------------------------------- cas 2 : livraison de repas
add("K4", K, "Cas 2 « FoodGo » — commande de repas : énoncé", f"""
{BOX("Énoncé", "FoodGo est une application mobile et web de commande de repas livrés à domicile. Elle communique avec les restaurants, un service de paiement et un service de cartographie (distance). Une version bêta est prête pour la recette.", "g")}
{H("Règles métier")}
{T(["N°", "Règle"], [
 ["R1", "Commandes acceptées de <b>11:00 à 22:59</b> (23:00 refusé)"],
 ["R2", "Panier minimum <b>50 DH</b> (somme des articles) ; quantité de <b>1 à 10</b> par article"],
 ["R3", "Livraison si distance <b>≤ 10 km</b> ; frais <b>15 DH</b>, <b>gratuits si panier ≥ 200 DH</b> (panier calculé <b>après</b> coupon)"],
 ["R4", "Coupon <b>BIENVENUE10</b> : −10 % sur le panier, <b>1re commande</b> du compte uniquement ; code inconnu = erreur"],
 ["R5", "Paiement par carte (tout montant) ou <b>espèces si total ≤ 500 DH</b>"],
 ["R6", "Plat indisponible : impossible de l'ajouter au panier"],
 ["R7", "Après paiement accepté, la commande est envoyée au restaurant : statut « En préparation »"]], [8, 92])}
{H("Travail demandé")}
{OL(["Rédiger un plan de test résumé : objectif, périmètre, niveaux de test, environnement, critères d'arrêt. (4 pts)",
 "Écrire 3 scénarios : nominal bout-en-bout, alternatif (coupon + espèces), erreur (paiement refusé). (4 pts)",
 "Construire les cas de test des calculs et des limites (au moins 15). (6 pts)",
 "Citer les tests d'intégration et la suite de non-régression à prévoir. (2 pts)",
 "Campagne : 40 tests, 33 conformes. Anomalies :<br>· frais facturés pour un panier de 200 DH · livraison gratuite calculée avant le coupon<br>· commande acceptée à 23:00 · double débit sur double clic<br>· 11 articles acceptés · statut jamais passé à « En préparation » · icône mal alignée.<br>Taux, priorités, décision. (4 pts)"])}
{KEY("Piège caché : R3 calcule la gratuité APRÈS le coupon. 220 DH avec coupon = 198 DH → frais payants. Le prof adore ce genre de combinaison (comme TRAIN20).")}
""")

add("K5", K, "Cas 2 « FoodGo » — corrigé Q1 (plan) et Q2 (scénarios)", f"""
{Q("1", "Plan de test résumé", "4 pts")}
{T(["Rubrique", "Contenu"], [
 ["Objectif", "Vérifier commande, calculs (panier, coupon, livraison), paiement et transmission au restaurant avant la mise en production"],
 ["Périmètre", "<b>Inclus</b> : R1-R7, web et mobile. <b>Exclus</b> : application des livreurs, back-office restaurant"],
 ["Niveaux", "Unitaires (calculs, horaires) → intégration (paiement, cartographie, restaurant) → système (charge à 12 h-14 h) → acceptation (bêta-testeurs)"],
 ["Environnement", "Préproduction, base de test (restaurants et plats fictifs), paiement simulé, service de distance bouchonné, Android / iOS / Chrome"],
 ["Critères d'arrêt", "100 % des cas prioritaires exécutés · 0 anomalie fatale / critique ouverte · taux ≥ 95 % · non-régression verte"]], [20, 80])}
{Q("2", "Scénarios", "4 pts")}
{T(["SC-01 nominal (1re commande, carte)", "Résultat attendu"], [
 ["1. Se connecter à 12:30, adresse à 4 km", "Restaurants ouverts affichés"], ["2. Ajouter 2 × pizza à 60 DH", "Panier 120 DH"],
 ["3. Valider sans coupon", "Total 120 + 15 = 135 DH"], ["4. Payer par carte", "« Paiement accepté », débit unique 135 DH"],
 ["5. Suivre la commande", "Statut « En préparation »"]], [52, 48], cls="t ct")}
{T(["SC-02 alternatif (coupon + espèces)", "Résultat attendu"], [
 ["1. 1re commande, panier 250 DH, code BIENVENUE10", "Panier 225 DH, livraison gratuite (≥ 200)"], ["2. Choisir « espèces »", "Accepté (225 ≤ 500)"],
 ["3. Valider", "Commande « En préparation », paiement à la livraison"]], [52, 48], cls="t ct")}
{T(["SC-03 erreur (paiement refusé)", "Résultat attendu"], [
 ["1. Panier 120 DH, carte sans provision", "Message « paiement refusé »"], ["2. Consulter « Mes commandes »", "Aucune commande envoyée au restaurant"],
 ["3. Réessayer avec une carte valide", "Commande créée <b>une seule fois</b>"]], [52, 48], cls="t ct")}
""")

add("K6", K, "Cas 2 « FoodGo » — corrigé Q3, Q4 et Q5", f"""
{Q("3", "Cas de test des calculs et limites", "6 pts")}
{T(["ID", "Données", "Calcul", "Attendu", "Type"], [
 ["F01", "Panier 49,99", "&lt; 50", "Refusé", "Limite"], ["F02", "Panier 50", "50 + 15", "65 DH", "Limite"], ["F03", "Panier 199,99", "+ 15", "214,99 DH", "Limite"],
 ["F04", "Panier 200", "≥ 200 → gratuit", "200 DH", "Limite"], ["F05", "200 + coupon", "180 &lt; 200 → + 15", "195 DH", "Combinaison"],
 ["F06", "220 + coupon", "198 → + 15", "213 DH", "Combinaison"], ["F07", "250 + coupon", "225 → gratuit", "225 DH", "Combinaison"],
 ["F08", "Coupon 2e commande", "non autorisé", "Coupon refusé", "Erreur"], ["F09", "Code BIENVENUE11", "inconnu", "Erreur « code invalide »", "Erreur"],
 ["F10", "Quantité 0 · 1 · 10 · 11", "R2", "Refus · OK · OK · refus", "Limite"], ["F11", "Distance 10 · 10,1 km", "R3", "Livrable · refusé", "Limite"],
 ["F12", "10:59 · 11:00 · 22:59 · 23:00", "R1", "Refus · OK · OK · refus", "Limite"], ["F13", "Espèces, total 500", "≤ 500", "Accepté", "Limite"],
 ["F14", "Espèces, total 500,01", "&gt; 500", "Refusé, carte proposée", "Limite"], ["F15", "Plat indisponible", "R6", "Bouton « ajouter » inactif", "Erreur"],
 ["F16", "Double clic « Payer »", "R7", "Un seul débit, une seule commande", "Régression"]], [8, 30, 24, 26, 12], cls="t ct")}
{Q("4", "Intégration et non-régression", "2 pts")}
{A("<p><b>Intégration</b> :</p>" + UL(["application ↔ paiement (accepté, refusé, délai dépassé)", "application ↔ cartographie (distance)", "application ↔ restaurant (statut « En préparation »)"]) + "<p><b>Non-régression</b> : F02, F04, F05, F08, F12, F14, F16 + SC-01, rejoués automatiquement à chaque version (CI).</p>")}
{Q("5", "Résultats", "4 pts")}
<div class="calc">Taux = 33 ÷ 40 × 100 = 82,5 %   ·   7 anomalies</div>
{T(["Anomalie", "Priorité"], [["Double débit sur double clic", "<b>2 Critique</b>"], ["Statut jamais « En préparation » (restaurant non notifié)", "<b>2 Critique</b>"],
 ["Frais facturés à 200 DH (&gt; au lieu de ≥)", "3 Majeur"], ["Gratuité calculée avant le coupon", "3 Majeur"], ["Commande acceptée à 23:00", "4 Medium"],
 ["11 articles acceptés", "4 Medium"], ["Icône mal alignée", "6 Cosmétique"]], [70, 30], cls="t ct")}
{A("<b>NON livrable</b> : 2 critiques ouvertes, 82,5 % &lt; 95 %. Corriger d'abord les 2 critiques puis les majeurs.")}
""")

# ---------------------------------------------------------------- cas 3 : bibliothèque
add("K7", K, "Cas 3 « BiblioNet » — emprunts : énoncé et tests unitaires", f"""
{BOX("Énoncé", "La médiathèque BiblioNet gère les emprunts en ligne. Le développeur fournit les méthodes <b>calculerPenalite(joursRetard)</b>, <b>peutEmprunter(adherent)</b> et <b>dateRetour(dateEmprunt, prolonge)</b>.", "g")}
{T(["N°", "Règle"], [["R1", "Abonnement valide obligatoire (valable jusqu'au soir de sa date de fin)"], ["R2", "Au maximum <b>3 emprunts</b> en cours"],
 ["R3", "Durée <b>14 jours</b> ; <b>une</b> prolongation de 7 jours si le livre n'est pas réservé"], ["R4", "Pénalité <b>2 DH par jour</b> de retard, <b>plafonnée à 50 DH</b> ; retard négatif = erreur"],
 ["R5", "Un adhérent qui a un livre en retard ne peut plus emprunter ; retard &gt; 30 jours → compte suspendu"]], [8, 92])}
<p class="sm"><b>Questions</b> : (1) cas de test unitaires · (2) classe JUnit de calculerPenalite · (3) scénarios d'interface · (4) intégration et régression.</p>
{Q("1", "Cas de test unitaires (corrigé)")}
{T(["Méthode", "Entrée", "Attendu", "Type"], [
 ["calculerPenalite", "−1", "IllegalArgumentException", "Erreur"], ["calculerPenalite", "0 · 1", "0 · 2", "Limite"], ["calculerPenalite", "24 · 25 · 26", "48 · 50 · 50", "Limite (plafond)"],
 ["calculerPenalite", "100", "50", "Nominal"], ["peutEmprunter", "0 ou 2 emprunts, abonné, sans retard", "true", "Nominal / limite"],
 ["peutEmprunter", "3 emprunts", "false", "Limite"], ["peutEmprunter", "abonnement fini hier · aujourd'hui", "false · true", "Limite"],
 ["peutEmprunter", "1 livre en retard d'1 jour", "false", "Erreur"], ["dateRetour", "01/12/2026, non prolongé", "15/12/2026", "Nominal"],
 ["dateRetour", "01/12/2026, prolongé", "22/12/2026", "Nominal"]], [22, 38, 26, 14], cls="t ct")}
{Q("2", "Classe JUnit (corrigé)")}
{CODE(J_BIBLIO)}
""")

add("K8", K, "Cas 3 « BiblioNet » — scénarios, intégration, régression", f"""
{Q("3", "Scénarios d'interface (Selenium ou manuels)")}
{T(["ID", "Étapes", "Résultat attendu", "Type"], [
 ["SB-01", "Se connecter (abonné, 1 emprunt) → rechercher « Le Petit Prince » → Emprunter", "Message « retour le 15/12/2026 », compteur 2/3", "Nominal"],
 ["SB-02", "Adhérent avec 3 emprunts → Emprunter", "« Limite de 3 emprunts atteinte », compteur inchangé", "Limite"],
 ["SB-03", "Adhérent avec un retard → Emprunter", "Refus + montant de la pénalité affiché", "Erreur"],
 ["SB-04", "Prolonger un livre non réservé", "Nouvelle date +7 jours ; bouton désactivé ensuite", "Nominal"],
 ["SB-05", "Prolonger un livre réservé par un autre", "« Prolongation impossible »", "Erreur"],
 ["SB-06", "Prolonger une 2e fois (appel direct)", "Refus côté serveur", "Sécurité"],
 ["SB-07", "Retour d'un livre avec 26 jours de retard", "Pénalité 50 DH, emprunt de nouveau possible après paiement", "Combinaison"]], [10, 40, 38, 12], cls="t ct")}
{Q("4", "Intégration et régression")}
{T(["Intégration", "Ce qu'on vérifie"], [["Emprunts ↔ catalogue", "Le livre emprunté passe « indisponible », puis « disponible » au retour"],
 ["Emprunts ↔ réservations", "Une réservation bloque la prolongation"], ["Emprunts ↔ e-mail", "Rappel envoyé 2 jours avant la date de retour"],
 ["Pénalités ↔ paiement", "Paiement de la pénalité → compte débloqué"]], [30, 70])}
{A("<b>Suite de régression</b> : calculerPenalite (0, 25, 26, −1), peutEmprunter (3 emprunts, retard), dateRetour (prolongé), SB-01, SB-02, SB-05. Exécutée automatiquement par la CI (stage test) à chaque commit.")}
{H("Ce que le prof évalue dans ce type de cas")}
{UL(["Les bornes (2 / 3 emprunts, 25 / 26 jours, hier / aujourd'hui).", "Une exception testée avec <b>assertThrows</b>.", "Des scénarios qui finissent par une vérification d'état (compteur, statut).",
 "La distinction <b>unitaire</b> (méthode) / <b>intégration</b> (modules) / <b>interface</b> (parcours)."])}
""")

# =================================================================== T examens réels 2025-26 du Pr El Fahssi
T_ = "T · Examens réels 2025-26 du Pr El Fahssi corrigés"

J_TEMP = """import static org.junit.jupiter.api.Assertions.*;
import org.junit.jupiter.api.*;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;

class TemperatureConverterTest {
    private static final double DELTA = 0.001;   // tolérance : calculs en double
    private TemperatureConverter conv;

    @BeforeEach void setUp() { conv = new TemperatureConverter(); }

    // ---- Celsius -> Fahrenheit : F = C * 9/5 + 32
    @Test void zeroCelsius()  { assertEquals(32.0,  conv.celsiusToFahrenheit(0),   DELTA); }
    @Test void eauBout()      { assertEquals(212.0, conv.celsiusToFahrenheit(100), DELTA); }
    @Test void corpsHumain()  { assertEquals(98.6,  conv.celsiusToFahrenheit(37),  DELTA); }
    @Test void moins40()      { assertEquals(-40.0, conv.celsiusToFahrenheit(-40), DELTA); }
    @Test void decimal()      { assertEquals(77.9,  conv.celsiusToFahrenheit(25.5),DELTA); }

    // ---- Fahrenheit -> Celsius : C = (F - 32) * 5/9
    @Test void trenteDeuxF()  { assertEquals(0.0,   conv.fahrenheitToCelsius(32),  DELTA); }
    @Test void deuxCentDouze(){ assertEquals(100.0, conv.fahrenheitToCelsius(212), DELTA); }
    @Test void zeroF()        { assertEquals(-17.778, conv.fahrenheitToCelsius(0), DELTA); }
    @Test void moins40F()     { assertEquals(-40.0, conv.fahrenheitToCelsius(-40), DELTA); }

    // ---- Aller-retour : C -> F -> C redonne la valeur de départ
    @Test void allerRetour() {
        double c = 21.3;
        assertEquals(c, conv.fahrenheitToCelsius(conv.celsiusToFahrenheit(c)), DELTA);
    }

    // ---- Version paramétrée (bonus) : une ligne = un cas de test
    @ParameterizedTest
    @CsvSource({"0,32", "100,212", "37,98.6", "-40,-40", "-273.15,-459.67"})
    void tableCtoF(double celsius, double attendu) {
        assertEquals(attendu, conv.celsiusToFahrenheit(celsius), DELTA);
    }
}"""

J_RESA = """import static org.junit.jupiter.api.Assertions.*;
import org.junit.jupiter.api.*;

class ReservationServiceTest {
    private ReservationService service;

    @BeforeEach void setUp() { service = new ReservationService(); }

    // 1. Valeurs limites du nombre de places (règle : 1 à 6)
    @Test void places1_limiteMin()  { assertTrue(service.isSeatNumberValid(1)); }
    @Test void places3_nominal()    { assertTrue(service.isSeatNumberValid(3)); }
    @Test void places6_limiteMax()  { assertTrue(service.isSeatNumberValid(6)); }
    @Test void places0_sousMin()    { assertFalse(service.isSeatNumberValid(0)); }
    @Test void places7_surMax()     { assertFalse(service.isSeatNumberValid(7)); }
    @Test void placesNegatif()      { assertFalse(service.isSeatNumberValid(-2)); }

    // 2. Numéro de carte : valide / invalide / null (règle : 16 chiffres)
    @Test void carte16Chiffres() {
        assertTrue(service.isCardNumberValid("4111111111111111")); }
    @Test void carte15Chiffres() {
        assertFalse(service.isCardNumberValid("411111111111111")); }
    @Test void carte17Chiffres() {
        assertFalse(service.isCardNumberValid("41111111111111112")); }
    @Test void carteAvecLettres() {
        assertFalse(service.isCardNumberValid("4111ABCD11111111")); }
    @Test void carteAvecEspaces() {
        assertFalse(service.isCardNumberValid("4111 1111 1111 1111")); }
    @Test void carteVide()        { assertFalse(service.isCardNumberValid("")); }
    @Test void carteNull()        { assertFalse(service.isCardNumberValid(null)); }

    // 3. Calcul du prix total = price * seats
    @Test void prixTotal() {
        assertEquals(150.0, service.calculateTotalPrice(50.0, 3), 0.001);
    }
    @Test void prixTotalUnePlace() {
        assertEquals(45.5, service.calculateTotalPrice(45.5, 1), 0.001);
    }
    @Test void prixTotalSixPlaces() {
        assertTrue(service.calculateTotalPrice(40.0, 6) == 240.0); // variante assertTrue
    }

    // 4. Cas d'erreur avec exception
    @Test void prixZero() {
        assertThrows(IllegalArgumentException.class,
                     () -> service.calculateTotalPrice(0, 2));
    }
    @Test void prixNegatif() {
        assertThrows(IllegalArgumentException.class,
                     () -> service.calculateTotalPrice(-10, 2));
    }
    @Test void zeroPlace() {
        assertThrows(IllegalArgumentException.class,
                     () -> service.calculateTotalPrice(50, 0));
    }
}"""

J_FORM = """import static org.junit.jupiter.api.Assertions.*;
import org.junit.jupiter.api.*;
import org.openqa.selenium.*;
import org.openqa.selenium.chrome.ChromeDriver;

class FormulaireTest {
    private static final String URL = "http://www.formulaire.local";
    private WebDriver driver;

    @BeforeEach void setUp()    { driver = new ChromeDriver(); driver.get(URL); }
    @AfterEach  void tearDown() { if (driver != null) driver.quit(); }

    private WebElement user()   { return driver.findElement(By.id("username")); }
    private WebElement pass()   { return driver.findElement(By.id("pass")); }
    private WebElement submit() {
        return driver.findElement(By.cssSelector("input[type='submit']"));
    }
    // validation HTML5 du navigateur : true si le champ respecte required / minlength
    private boolean valide(WebElement e) {
        return (Boolean) ((JavascriptExecutor) driver)
                .executeScript("return arguments[0].checkValidity();", e);
    }

    @Test void TF1_champsPresents() {
        assertTrue(user().isDisplayed());
        assertTrue(pass().isDisplayed());
        assertEquals("password", pass().getAttribute("type"));      // saisie masquée
        assertEquals("Sign in", submit().getAttribute("value"));
    }
    @Test void TF2_motDePasseVide_bloque() {
        user().sendKeys("ali");
        submit().click();
        assertFalse(valide(pass()));                                // required
        assertFalse(pass().getAttribute("validationMessage").isEmpty());
    }
    @Test void TF3_7caracteres_refuse() {                          // limite min - 1
        pass().sendKeys("Abc1234");
        assertFalse(valide(pass()));
    }
    @Test void TF4_8caracteres_accepte() {                         // limite min
        pass().sendKeys("Abc12345");
        assertTrue(valide(pass()));
    }
    @Test void TF6_formulaireValide() {
        user().sendKeys("ali");
        pass().sendKeys("Azerty@2026");
        assertTrue(valide(user()) && valide(pass()));            // prêt à l'envoi
        submit().click();
    }
    @Test void TF7_usernameVide_nonControle() {  // pas d'attribut required
        pass().sendKeys("Azerty@2026");
        assertTrue(valide(user()));   // passe → anomalie à signaler
    }
}"""

S_TEMP = """public class TemperatureConverter {
    // Convertit des degrés Celsius en Fahrenheit
    public double celsiusToFahrenheit(double celsius) {
        return (celsius * 9 / 5) + 32;
    }
    // Convertit des degrés Fahrenheit en Celsius
    public double fahrenheitToCelsius(double fahrenheit) {
        return (fahrenheit - 32) * 5 / 9;
    }
}"""

S_RESA = """public class ReservationService {
    public boolean isSeatNumberValid(int seats) {
        return seats >= 1 && seats <= 6;
    }
    public boolean isCardNumberValid(String cardNumber) {
        return cardNumber != null && cardNumber.matches("\\\\d{16}");
    }
    public double calculateTotalPrice(double price, int seats) {
        if (price <= 0 || seats < 1) {
            throw new IllegalArgumentException();
        }
        return price * seats;
    }
}"""

S_HTML = """<div>
  <label for="username">Username:</label>
  <input type="text" id="username" name="username" />
</div>
<div>
  <label for="pass">Password (8 characters minimum):</label>
  <input type="password" id="pass" name="password" minlength="8" required />
</div>
<input type="submit" value="Sign in" />"""

add("T0", T_, "Résumé T : les 2 vrais sujets du Pr El Fahssi", f"""
{CLAIR("DS et examen final 2025-26 : <b>même recette</b>. Un formulaire avec des règles → un tableau de cas de test ; une classe Java → une classe JUnit 5 ; (final) un formulaire HTML → des tests Selenium.")}
{FLOW([("Règles", "le tableau du sujet"), ("Classes", "valides / invalides"), ("Limites", "2 côtés de chaque borne"), ("Tableau", "ID · titre · données · attendu"), ("JUnit", "assertTrue / False / Equals / Throws"), ("Selenium", "By.id + vérification")], dark=(2,), per_row=6)}
{CALC([("Formule", "F = C × 9/5 + 32   ·   C = (F − 32) × 5/9"),
 ("Exemple C → F", "C = 20 → 20 × 9 = 180 → 180 ÷ 5 = 36 → 36 + 32 = <b>68 °F</b>"),
 ("Exemple F → C", "F = 50 → 50 − 32 = 18 → 18 × 5 = 90 → 90 ÷ 9 = <b>10 °C</b>"),
 ("Dans le test", "assertEquals(68.0, conv.celsiusToFahrenheit(20), 0.001) — l'attendu vient de TON calcul (oracle)")], "Calcul 1 — préparer l'oracle de TemperatureConverter")}
{CALC([("Code donné", "if (price &lt;= 0 || seats &lt; 1) throw … ; return price * seats;"),
 ("Appel", "calculateTotalPrice(50, 7)"),
 ("Tester le if", "50 &lt;= 0 ? non · 7 &lt; 1 ? non → pas d'exception"),
 ("Résultat", "50 × 7 = <b>350</b>"),
 ("Conclure", "7 places sont acceptées alors que la règle dit 1 à 6 → défaut à signaler")], "Calcul 2 — exécuter le code à la main pour trouver un défaut")}
{RESUME(["DS = recherche de vols (7 champs) + JUnit de TemperatureConverter.", "Final = cinéma (≥ 8 cas) + JUnit de ReservationService + Selenium d'un formulaire HTML.",
 "Un cas invalide = <b>une</b> erreur, les autres champs valides ; écrire la date du jour supposée.", "double → <b>delta 0.001</b> ; String → tester <b>null</b> et vide ; exception → assertThrows.",
 "HTML5 required / minlength : le navigateur bloque l'envoi → checkValidity()."])}
{KEY("Fais TS1 (DS) puis TS2-TS3 (final) en 2 h chacun, documents ouverts, AVANT de lire T2-T7.")}
""")

add("TS1", T_, "Sujet réel — Devoir surveillé S1 2025-26 (sans réponse)", f"""
{SJ("Devoir surveillé 1er semestre 2025-2026 · Test logiciel et DevOps · 2 h 00 · 5e année · Pr El Fahssi · <b>Documents autorisés</b>", '''
<p><b>Exercice I.</b> Une compagnie aérienne souhaite valider le <b>module de recherche de vols</b> avant sa mise en production. L'application web propose un formulaire avec les champs suivants :</p>''' + T(["Champ", "Type / règle fonctionnelle"], [
 ["Ville de départ", "Doit être choisie dans une liste déroulante (ex. Casablanca, Paris, Madrid, Londres…). Champ obligatoire."],
 ["Ville d'arrivée", "Doit être choisie dans la liste déroulante. Ne peut pas être identique à la ville de départ. Champ obligatoire."],
 ["Date de départ", "Format JJ/MM/AAAA. Doit être ≥ à la date du jour (pas de vol dans le passé). Champ obligatoire."],
 ["Date de retour", "Optionnelle. Si saisie, elle doit être <b>postérieure à la date de départ</b>."],
 ["Nombre de passagers", "Valeur entière comprise entre 1 et 9 inclus. Champ obligatoire."],
 ["Classe", "Choix obligatoire parmi : Economique, Affaires, Première."],
 ["Bouton « Rechercher »", "Actif seulement si tous les champs obligatoires sont remplis et valides."]], [24, 76], cls="t") + '''
<p><b>1.</b> Proposer un <b>jeu de cas de test</b> couvrant toutes les classes et les limites. Pour chaque cas, indiquer : <b>ID</b> du test (ex. TC01), le <b>titre</b>, les <b>données d'entrée</b>, le <b>résultat attendu</b>.</p>
<p><b>Exercice II.</b> Écrire des tests unitaires JUnit qui comparent les résultats d'une méthode de conversion à une valeur attendue, <b>de la classe TemperatureConverter.java</b>.</p>''' + CODE(S_TEMP))}
{METHODE(["<b>I</b> : fais d'abord le tableau <b>classes valides / invalides / limites</b> pour chaque champ, puis transforme chaque case en un TC.",
 "<b>I</b> : écris une hypothèse « date du jour J = … » ; limites : J−1 / J pour le départ, départ / départ + 1 pour le retour, 0 / 1 / 9 / 10 passagers.",
 "<b>I</b> : n'oublie pas le bouton (inactif si un champ obligatoire manque) et la ville d'arrivée = départ.",
 "<b>II</b> : calcule tes valeurs attendues avec les formules (calcul 1 de T0) : choisis 0, 100, une valeur décimale, un négatif ; pense à l'aller-retour C → F → C.",
 "<b>II</b> : @BeforeEach, delta pour les double, un @Test par valeur (ou @ParameterizedTest)."])}
{REFS("T2", "T3", "T4", label="corrigé")}
""")

add("TS2", T_, "Sujet réel — Examen final S1 2025-26, ex. 1 et 2", f"""
{SJ("Examen final 1er semestre 2025-2026 · Test logiciel et Devops · 2 h 00 · SDDI 5 · Pr El Fahssi · <b>Documents autorisés</b>", '''
<p><b>Exercice 1.</b> Une application de <b>réservation de billets de cinéma</b> permet à un utilisateur de réserver des places en ligne.</p>
<p><b>Fonctionnalités</b> : choix du film · choix de la séance (date + heure) · nombre de places (1 à 6) · paiement par carte bancaire.</p>
<p><b>Règles de gestion</b> : un film doit être sélectionné · une séance doit être disponible · le nombre de places doit être compris entre <b>1 et 6</b> · le paiement est accepté uniquement si la carte est valide · si une règle n'est pas respectée → message d'erreur · si tout est correct → confirmation de réservation.</p>
<p><b>1.</b> Identifier : les <b>cas nominaux</b> · les <b>cas d'erreur</b> · les <b>cas limites</b>.<br><b>2.</b> Rédiger <b>au moins 8 cas de test</b> dans le tableau : | ID | Scénario | Données d'entrée | Résultat attendu | Type de test |</p>
<p><b>Exercice 2.</b> On vous donne la classe suivante :</p>''' + CODE(S_RESA) + '''
<p><b>1.</b> Créer une classe de test <b>JUnit 5</b>.<br><b>2.</b> Tester : les valeurs limites pour le nombre de places · un numéro de carte valide / invalide / null · le calcul du prix total · les cas d'erreur avec exception. Utiliser : assertTrue, assertFalse · assertThrows.</p>''')}
{METHODE(["<b>Ex. 1</b> : fais 3 colonnes nominal / erreur / limite avant le tableau. Limites : places 0 · 1 · 6 · 7 ; carte 15 · 16 · 17 chiffres ; séance presque pleine.",
 "<b>Ex. 1</b> : chaque ligne du tableau ne change qu'une donnée ; colonne « type » toujours remplie.",
 "<b>Ex. 2</b> : lis chaque méthode et cherche sa <b>règle</b> (≥ 1 et ≤ 6 ; 16 chiffres ; prix &gt; 0 et places ≥ 1). Teste chaque côté de chaque règle.",
 "<b>Ex. 2</b> : isCardNumberValid(null) plante-t-il ? Regarde l'ordre des conditions avec &amp;&amp;. Exécute à la main calculateTotalPrice avec 7 places (T0)."])}
{REFS("T5", "T6", label="corrigé")}
""")

add("TS3", T_, "Sujet réel — Examen final, ex. 3 (tests du formulaire)", f"""
{SJ("Examen final 2025-26 (suite) · page 2", '''
<p><b>Exercice 3.</b></p>''' + CODE(S_HTML) + '''
<p><b>Écrire des tests automatisés pour valider ce formulaire.</b> (Lien : www.formulaire.local)</p>''')}
{METHODE(["Liste les règles cachées dans le HTML (id, type=password, minlength=8, required, value) ; pour chacune, un test. Limite : 7 et 8 caractères.",
 "Structure @BeforeEach (driver + get) · @Test · @AfterEach (quit). Ajoute <i>http://</i> devant l'adresse.",
 "Le champ username a-t-il un <b>required</b> ? Y a-t-il une balise &lt;form&gt; ? Que dois-tu signaler ?",
 "Le navigateur bloque l'envoi sans texte d'erreur dans la page : comment lire la validation HTML5 ? (checkValidity, E10 / P4)."])}
{REFS("T7", label="corrigé")}
""")

add("T1", T_, "Les 2 sujets réels 2025-26 · ce qu'ils nous apprennent", f"""
<p class="sm">Photos d'un camarade (<i>TestLogicielDevOps/Examens/</i>) : <b>notre</b> prof, Pr <b>El Fahssi</b>, SDDI 5, 2 h, <b>documents autorisés</b>.</p>
{T(["Sujet", "Exercices", "Corrigé"], [
 ["<b>Devoir surveillé</b> S1 2025-26", "I. Module de <b>recherche de vols</b> (formulaire de 7 champs) : proposer un <b>jeu de cas de test</b> couvrant toutes les classes et limites (ID, titre, données d'entrée, résultat attendu)<br>II. Tests unitaires <b>JUnit</b> de la classe <b>TemperatureConverter</b>", "T2-T4"],
 ["<b>Examen final</b> S1 2025-26", "1. <b>Réservation de billets de cinéma</b> : identifier cas nominaux, d'erreur, limites ; rédiger <b>≥ 8 cas de test</b> en tableau<br>2. Classe de test <b>JUnit 5</b> pour <b>ReservationService</b> (assertTrue, assertFalse, assertThrows)<br>3. Tests automatisés (<b>Selenium</b>) d'un formulaire de connexion HTML", "T5-T7B"]], [20, 68, 12])}
{H("Leçons pour le 19/12")}
{UL(["L'examen est <b>pratique</b> : 1 tableau de cas de test + 1 classe JUnit + (en final) 1 test Selenium. Pas de QCM, pas de question de DevOps dans ces deux sujets.",
 "Le schéma est <b>toujours le même</b> : règles de gestion → classes valides / invalides → <b>valeurs limites</b> → tableau → code de test.",
 "Les règles cachent des <b>bornes</b> à tester des deux côtés : « 1 à 6 », « 1 et 9 inclus », « ≥ date du jour », « postérieure à », « minlength 8 », « 16 chiffres ».",
 "En JUnit, il attend : <b>@BeforeEach</b>, un test par cas, <b>assertTrue / assertFalse</b> pour les validations, <b>assertEquals avec delta</b> pour les double, <b>assertThrows</b> pour les exceptions, et le cas <b>null</b>.",
 "Documents autorisés : imprime P1-P4 (code JUnit / Selenium) et T2-T7 ; le temps manque pour chercher, connais le gabarit par cœur."])}
{KEY("Ces deux sujets réels corrigent la partie A : la partie V « examen théorique » reste utile pour les questions de cours, mais entraîne-toi d'abord sur T, P et K.")}
""")

add("T2", T_, "DS — Ex. I recherche de vols : classes et valeurs limites", f"""
<div class="box"><b>Formulaire</b>{UL(["<b>ville de départ</b> (liste, obligatoire) · <b>ville d'arrivée</b> (liste, obligatoire, ≠ départ)", "<b>date de départ</b> (JJ/MM/AAAA, ≥ date du jour, obligatoire) · <b>date de retour</b> (optionnelle, <b>postérieure</b> au départ)", "<b>passagers</b> (entier 1 à 9 inclus, obligatoire) · <b>classe</b> (Économique, Affaires, Première, obligatoire)", "bouton <b>Rechercher</b> actif seulement si les champs obligatoires sont remplis et valides"])}</div>
<p class="sm"><b>Hypothèses à écrire</b> : date du jour J = 15/01/2026 ; « postérieure » = strictement après (le retour le même jour est refusé) ; un champ invalide laisse le bouton <b>inactif</b> et affiche un message.</p>
{T(["Champ", "Classes valides", "Classes invalides", "Valeurs limites à tester"], [
 ["Ville de départ", "Une ville de la liste", "Vide (non choisie)", "—"],
 ["Ville d'arrivée", "Une ville ≠ départ", "Vide · <b>identique</b> au départ", "départ = arrivée"],
 ["Date de départ", "Format JJ/MM/AAAA, ≥ J", "Vide · date passée · format faux · date inexistante", "<b>J−1</b> (refus) · <b>J</b> (accepté) · J+1"],
 ["Date de retour", "Vide (aller simple) · &gt; départ", "≤ départ · format faux", "<b>départ</b> (refus) · <b>départ + 1</b> (accepté)"],
 ["Passagers", "Entier de 1 à 9", "0 · 10 · négatif · décimal · texte · vide", "<b>0 · 1 · 2 · 8 · 9 · 10</b>"],
 ["Classe", "Économique · Affaires · Première", "Vide", "—"],
 ["Bouton", "Actif si tout est valide", "Inactif sinon", "—"]], [17, 27, 30, 26], cls="t ct")}
{KEY("Méthode du prof : 1 classe valide par champ + 1 cas par classe invalide + les deux côtés de chaque borne. Un cas invalide ne teste qu'UNE erreur à la fois (les autres champs restent valides).")}
""")

add("T3", T_, "DS — Ex. I jeu de cas de test · Ex. II JUnit TemperatureConverter", f"""
<p class="xs">Données valides par défaut : Casablanca → Paris, départ 20/01/2026, retour vide, 2 passagers, Économique. Chaque ligne ne change qu'une donnée.</p>
{T(["ID", "Titre", "Données d'entrée", "Résultat attendu"], [
 ["TC01", "Aller simple nominal", "valeurs par défaut", "Bouton actif, liste des vols"],
 ["TC02", "Aller-retour nominal", "retour 27/01/2026", "Vols aller et retour"],
 ["TC03", "Départ = aujourd'hui", "départ 15/01/2026 (J)", "Accepté (limite)"],
 ["TC04", "Départ dans le passé", "départ 14/01/2026 (J−1)", "Message d'erreur, bouton inactif"],
 ["TC05", "Format de date faux", "2026-01-20 · 31/02/2026", "« Format JJ/MM/AAAA / date invalide »"],
 ["TC06", "Retour le jour du départ", "retour = 20/01/2026", "Refus : doit être postérieure (limite)"],
 ["TC07", "Retour le lendemain", "retour 21/01/2026", "Accepté (limite)"],
 ["TC08", "Retour avant le départ", "retour 18/01/2026", "Message d'erreur"],
 ["TC09", "Arrivée = départ", "Casablanca → Casablanca", "Ville non proposée / erreur"],
 ["TC10", "Ville de départ vide", "départ non choisi", "Bouton inactif, champ signalé"],
 ["TC11", "Passagers mini", "1 · puis 9", "Acceptés (limites)"],
 ["TC12", "Passagers hors bornes", "0 · puis 10", "Refusés, bouton inactif"],
 ["TC13", "Passagers non entier", "2,5 · abc · −1 · vide", "Refusés"],
 ["TC14", "Classe non choisie", "classe vide", "Bouton inactif"],
 ["TC15", "Autres classes", "Affaires · Première", "Acceptées"]], [8, 26, 30, 36], cls="t ct")}
{H("Ex. II — tests JUnit de TemperatureConverter")}
{UL(["Formules : <b>F = C × 9/5 + 32</b> · <b>C = (F − 32) × 5/9</b>.", "Valeurs repères : 0 °C = 32 °F · 100 °C = 212 °F · 37 °C = 98,6 °F · <b>−40 = −40</b> (les deux échelles se croisent).", "Toujours un <b>delta</b> (marge de tolérance) avec des double : 37 × 9 / 5 + 32 donne 98.60000000000001."])}
{REFS("T4", label="classe de test complète")}
""")

add("T4", T_, "DS — Ex. II la classe de test complète (JUnit 5)", f"""
{CODE(J_TEMP)}
{T(["Choix", "Pourquoi"], [["<b>DELTA</b> = 0,001", "Comparer des double avec == échoue à cause des arrondis"], ["0 · 100 · 37", "Valeurs connues du cours de physique : oracle facile à justifier"],
 ["−40 · −273,15", "Négatifs et cas particulier (égalité des échelles, zéro absolu)"], ["Aller-retour", "Vérifie que les 2 méthodes sont <b>inverses</b> l'une de l'autre"]], [24, 76])}
""")

add("T5", T_, "Final — Ex. 1 réservation de cinéma : cas et tableau", f"""
<div class="box"><b>Fonctions</b> : choix du film · choix de la séance (date + heure) · nombre de places (1 à 6) · paiement par carte.<br><b>Règles</b> : film sélectionné · séance disponible · places entre <b>1 et 6</b> · paiement accepté seulement si la carte est valide.<br>Règle non respectée → message d'erreur · tout correct → confirmation.</div>
{T(["1. Cas nominaux", "Cas d'erreur", "Cas limites"], [[UL(["Film + séance dispo + 2 places + carte valide → confirmation", "Réserver 1 ou 6 places (bornes valides)"]),
 UL(["Aucun film · aucune séance", "Séance complète / passée", "0 ou 7 places, négatif, vide", "Carte invalide (15 chiffres, lettres) ou vide", "Paiement refusé par la banque"]),
 UL(["Places : <b>0 · 1 · 6 · 7</b>", "Carte : <b>15 · 16 · 17</b> chiffres", "Séance avec exactement <b>N</b> places restantes et demande de N / N+1"])]], [33, 34, 33])}
{T(["ID", "Scénario", "Données d'entrée", "Résultat attendu", "Type"], [
 ["CT01", "Réservation complète", "Film « Dune », 20/01 20 h, 2 places, carte 4111…1111 (16 chiffres)", "Paiement accepté, confirmation + récapitulatif", "Nominal"],
 ["CT02", "Une seule place", "idem, 1 place", "Confirmation", "Limite (min)"],
 ["CT03", "Six places", "idem, 6 places", "Confirmation", "Limite (max)"],
 ["CT04", "Zéro place", "0 place", "« Nombre de places entre 1 et 6 »", "Limite / erreur"],
 ["CT05", "Sept places", "7 places", "Même message, pas de paiement", "Limite / erreur"],
 ["CT06", "Pas de film", "film non sélectionné", "« Sélectionnez un film »", "Erreur"],
 ["CT07", "Séance indisponible", "séance complète ou passée", "« Séance non disponible »", "Erreur"],
 ["CT08", "Carte 15 chiffres", "411111111111111", "« Carte invalide », pas de débit", "Limite / erreur"],
 ["CT09", "Carte avec lettres", "4111ABCD11111111", "« Carte invalide »", "Erreur"],
 ["CT10", "Carte vide", "champ carte vide (null)", "« Carte obligatoire »", "Erreur"],
 ["CT11", "Places &gt; restantes", "3 places restantes, demande 4", "Refus, places restantes affichées", "Limite"],
 ["CT12", "Places non numériques", "« deux » · 2,5", "Saisie refusée", "Erreur"]], [8, 18, 30, 30, 14], cls="t ct")}
""")

add("T6", T_, "Final — Ex. 2 JUnit 5 de ReservationService", f"""
<div class="calc">isSeatNumberValid(int seats)       → seats &gt;= 1 &amp;&amp; seats &lt;= 6<br>isCardNumberValid(String cardNumber) → cardNumber != null &amp;&amp; cardNumber.matches("\\\\d{{16}}")<br>calculateTotalPrice(double price, int seats) → si price &lt;= 0 || seats &lt; 1 : IllegalArgumentException ; sinon price * seats</div>
{CODE(J_RESA)}
""")

add("T6B", T_, "Final — Ex. 2 JUnit 5 (suite) : remarques et assertions", f"""
{H("2 remarques qui rapportent des points")}
{A("<p><b>1. isCardNumberValid(null) ne plante pas → assertFalse suffit.</b></p><p>Le test <b>!= null &amp;&amp;</b> court-circuite (s'arrête avant la suite) : matches() n'est jamais appelé sur null.</p>")}
{A("<p><b>2. Défaut probable : calculateTotalPrice(50, 7) renvoie 350 sans exception.</b></p><p>La règle « 1 à 6 places » n'est pas vérifiée dans le calcul.</p><p>→ Le signaler (fiche d'anomalie) ou appeler isSeatNumberValid avant le calcul.</p>")}
{H("Quelle assertion pour quelle règle ?")}
{T(["Règle du sujet", "Assertion", "Tests de T6"], [
 ["Places 1 à 6 (vrai / faux)", "assertTrue · assertFalse", "places1, places3, places6 · places0, places7, placesNegatif"],
 ["Carte 16 chiffres (vrai / faux / null)", "assertTrue · assertFalse", "carte16Chiffres · 15, 17, lettres, espaces, vide, null"],
 ["Prix total = prix × places", "assertEquals (avec delta 0.001) · variante assertTrue(x == 240.0)", "prixTotal, prixTotalUnePlace · prixTotalSixPlaces (variante)"],
 ["Prix ≤ 0 ou places &lt; 1 → erreur", "assertThrows", "prixZero, prixNegatif, zeroPlace"]], [34, 26, 40])}
{KEY("Une règle = deux côtés à tester (valide ET invalide). Un double = toujours un delta.")}
""")

add("T7", T_, "Final — Ex. 3 tests automatisés du formulaire (Selenium)", f"""
{T(["ID", "Cas", "Donnée", "Attendu"], [["TF1", "Champs présents, mot de passe masqué", "—", "type = password, bouton « Sign in »"], ["TF2", "Mot de passe vide", "« »", "Bloqué (required)"],
 ["TF3 · TF4", "Limites minlength = 8", "7 · 8 caractères", "Refus · accepté"], ["TF6", "Formulaire valide", "ali / Azerty@2026", "Les 2 champs valides"], ["TF7", "Nom vide", "« »", "<b>Accepté</b> : pas de required → anomalie"]], [14, 34, 22, 30], cls="t ct")}
{H("À écrire sur la copie")}
{UL(["<b>checkValidity()</b> (vérifie la validation HTML5 du navigateur : required, minlength) : le navigateur bloque l'envoi <b>sans</b> message dans la page, donc on ne peut pas lire un texte d'erreur.",
 "Ajouter <i>http://</i> à l'adresse du sujet : driver.get(\"http://www.formulaire.local\").",
 "<b>À signaler</b> : le HTML donné n'a pas de balise <i>&lt;form&gt;</i>, donc « Sign in » n'envoie rien.",
 "Hypothèse à écrire : le code réel entoure les champs d'un formulaire."])}
{H("Lire le code Selenium (T7B)")}
{T(["Instruction", "En clair"], [
 ["new ChromeDriver() · driver.get(URL)", "ouvrir Chrome · aller à la page"],
 ["driver.findElement(By.id(\"pass\"))", "trouver le champ dont l'id est « pass »"],
 ["By.cssSelector(\"input[type='submit']\")", "trouver le bouton d'envoi"],
 ["sendKeys(\"Abc1234\") · click()", "taper le texte · cliquer"],
 ["isDisplayed() · getAttribute(\"type\")", "visible ? · lire un attribut HTML"],
 ["@BeforeEach · @AfterEach + driver.quit()", "avant chaque test : ouvrir · après : fermer Chrome"]], [46, 54])}
{REFS("T7B", label="code complet")}
""")

add("T7B", T_, "Final — Ex. 3 Selenium (suite) : la classe de test", f"""
{CODE(J_FORM)}
{KEY("TF7 passe alors que le nom est vide : ce n'est pas un échec du test, c'est une ANOMALIE du formulaire à signaler.")}
""")

# =================================================================== R examen réel « Qualité logiciel et WorkFlow »
R = "R · Examen réel 2026-27 « Qualité logiciel » corrigé"

add("R0", R, "Résumé R : qualité logicielle et cas de test", f"""
{CLAIR("Ce sujet (autre prof, même contenu) a 2 parties : relier des <b>problèmes</b> à des <b>caractéristiques de qualité</b> (ISO 25010) et proposer des solutions ; puis écrire des <b>cas de test de connexion</b>.")}
{H("Schéma — répondre à la Partie I (une ligne par problème)")}
{FLOW([("Symptôme", "la phrase de l'énoncé"), ("Problème", "lui donner un nom"), ("Caractéristique", "ISO 25010 + sous-caractéristique"), ("Solution", "action concrète"), ("Vérification", "quel test le prouve")], dark=(2,))}
{T(["Les 8 caractéristiques ISO 25010", "Question à se poser"], [
 ["Adéquation fonctionnelle", "Fait-il ce qui est demandé, juste ?"], ["Efficacité de performance", "Est-il assez rapide sous la charge ?"],
 ["Compatibilité", "Marche-t-il avec les autres systèmes ?"], ["Utilisabilité", "Est-il facile à utiliser ?"], ["Fiabilité", "Marche-t-il sans panne ?"],
 ["Sécurité", "Protège-t-il données et accès ?"], ["Maintenabilité", "Est-il facile à lire, modifier, tester ?"], ["Portabilité", "S'installe-t-il ailleurs ?"]], [40, 60], cls="t ct")}
{RESUME(["Toujours la chaîne <b>problème → caractéristique (+ sous-car.) → justification → solution</b>.", "Répondre en <b>tableau</b>, jamais en une ligne.",
 "Partie II = le cas de connexion du TD1 / R4 : plusieurs cas par situation, avec données et résultat attendu.", "Pour « tentatives répétées », poser une règle (N essais) et tester N−1, N, N+1."])}
{PIEGES(["Confondre <b>fiabilité</b> (pannes) et <b>maintenabilité</b> (facilité à modifier).", "Révéler qu'un e-mail n'existe pas : le message doit être le même que pour un mauvais mot de passe."])}
{REFS("R2", "R3", "R4")}
""")

add("RS1", R, "Sujet réel « Qualité logiciel et WorkFlow » 2026-27", f"""
{SJ("Examen 1er semestre 2026-27 · Qualité logiciel et WorkFlow · SDDI5 · 2 h · <b>documents non autorisés</b> · Pr Marah", '''
<p><b>Partie I.</b> Une société de services informatiques développe un logiciel de gestion de production. Après sa mise en place, les utilisateurs rencontrent les problèmes suivants :</p>
<ol><li>L'application est très lente lorsqu'il y a 200 utilisateurs connectés.</li><li>Certaines fonctionnalités ne fonctionnent pas correctement.</li><li>Le code contient beaucoup de variables non utilisées.</li><li>Chaque modification provoque parfois des erreurs dans d'autres fonctionnalités.</li></ol>
<p><b>A.</b> Identifier les problèmes de qualité. <b>B.</b> Associer chaque problème à une caractéristique de qualité logicielle. <b>C.</b> Proposer une solution pour chaque problème.</p>
<p><b>Partie II.</b> On développe une application de connexion avec : e-mail, mot de passe, bouton Connexion. Proposer des cas de test pour chaque situation :</p>
<ol><li>E-mail valide et mot de passe correct.</li><li>E-mail invalide.</li><li>Mot de passe incorrect.</li><li>Champs vides.</li><li>E-mail inexistant.</li><li>Tentatives de connexion répétées.</li></ol>''')}
{METHODE(["<b>I.A</b> : donne un <b>nom</b> à chaque problème (ex. « problème de … ») en reprenant les mots de l'énoncé.",
 "<b>I.B</b> : pour chaque symptôme, pose la question du tableau de R0 qui « répond non » ; ajoute la sous-caractéristique (R2).",
 "<b>I.C</b> : une solution = une <b>action</b> + l'<b>outil ou le test</b> qui la vérifie (test de charge, analyse statique, tests de non-régression en CI…).",
 "<b>II</b> : tableau ID · situation · données · étapes · résultat attendu · type. Plusieurs cas par situation (e-mail sans @, sans domaine ; chaque champ vide puis les deux).",
 "<b>II.6</b> : écris ta règle supposée (blocage après N échecs) et teste N−1, N, N+1. <b>II.5</b> : quel message, pour ne pas aider un pirate ?"])}
{REFS("R3", "R4", label="corrigé")}
""")

add("R1", R, "Le sujet réel (Pr Marah, S1 2026-27) · lecture · méthode", f"""
{UL(["Sujet photographié par un camarade : <b>« Qualité logiciel et WorkFlow »</b>, SDDI5, examen 1er semestre 2026-27, 2 h, documents non autorisés, Pr <b>MARAH</b>, 1 page.", "Le prof et l'intitulé diffèrent de notre module (Pr El Fahssi), mais le contenu est <b>exactement</b> le nôtre : qualité + cas de test.", "Photo : <i>TestLogicielDevOps/Examens/</i>."])}
{H("Partie I — qualité logicielle")}
<div class="box">Une société de services informatiques développe un logiciel de gestion de production. Après sa mise en place, les utilisateurs rencontrent les problèmes suivants :
{OL(["L'application est très lente lorsqu'il y a 200 utilisateurs connectés.", "Certaines fonctionnalités ne fonctionnent pas correctement.", "Le code contient beaucoup de variables non utilisées.", "Chaque modification provoque parfois des erreurs dans d'autres fonctionnalités."])}
<b>A.</b> Identifier les problèmes de qualité. <b>B.</b> Associer chaque problème à une caractéristique de qualité logicielle. <b>C.</b> Proposer une solution pour chaque problème.</div>
{H("Partie II — cas de test")}
<div class="box">On développe une application de connexion avec : e-mail, mot de passe, bouton Connexion. Proposer des cas de test pour chaque situation :
{OL(["E-mail valide et mot de passe correct.", "E-mail invalide.", "Mot de passe incorrect.", "Champs vides.", "E-mail inexistant.", "Tentatives de connexion répétées."])}</div>
{H("Ce que ce sujet nous apprend")}
{UL(["<b>Court et appliqué</b> : 2 exercices, pas de QCM. Chaque réponse doit être <b>structurée en tableau</b>.",
 "Partie I = le modèle <b>ISO 25010</b> (caractéristiques de qualité) → page R2. Toujours <b>problème → caractéristique (+ sous-caractéristique) → solution</b>.",
 "Partie II = exactement l'exercice de connexion du cours (CT1 à CT6) et du TP Selenium (P3) : tableau à 7 colonnes, <b>plusieurs cas par situation</b>."])}
{KEY("Barème non indiqué : compter ≈ 10 pts par partie. Ne jamais répondre en une ligne : définir la caractéristique, puis justifier avec le symptôme de l'énoncé.")}
""")

add("R2", R, "Les caractéristiques de qualité logicielle (ISO 25010)", f"""
{CLAIR("La <b>qualité logicielle</b> est l'aptitude d'un logiciel à satisfaire les besoins exprimés et implicites. La norme <b>ISO/IEC 25010</b> (qui remplace l'ISO 9126) la découpe en <b>8 caractéristiques</b>, chacune avec des sous-caractéristiques mesurables.")}
{T(["Caractéristique", "Définition simple", "Sous-caractéristiques", "Symptôme typique"], [
 ["<b>Adéquation fonctionnelle</b>", "Le logiciel fait <b>ce qui est demandé</b>, correctement", "Complétude, <b>exactitude</b>, pertinence", "Une fonction donne un mauvais résultat"],
 ["<b>Efficacité de performance</b> (rendement)", "Temps de réponse et ressources <b>raisonnables</b> sous la charge prévue", "Comportement temporel, utilisation des ressources, <b>capacité</b>", "Lent avec 200 utilisateurs"],
 ["<b>Compatibilité</b>", "Fonctionne avec d'autres systèmes", "Coexistence, <b>interopérabilité</b>", "Échange impossible avec l'ERP"],
 ["<b>Utilisabilité</b>", "Facile à apprendre et à utiliser", "Apprentissage, ergonomie, protection contre les erreurs, accessibilité", "Les utilisateurs se trompent de bouton"],
 ["<b>Fiabilité</b>", "Fonctionne <b>sans panne</b> dans le temps", "Maturité, <b>disponibilité</b>, tolérance aux pannes, récupérabilité", "Plantages fréquents"],
 ["<b>Sécurité</b>", "Protège les données et les accès", "Confidentialité, intégrité, non-répudiation, <b>authentification</b>, traçabilité", "Attaque par force brute"],
 ["<b>Maintenabilité</b>", "Facile à <b>comprendre, modifier et tester</b>", "<b>Modularité</b>, réutilisabilité, <b>analysabilité</b>, <b>modifiabilité</b>, <b>testabilité</b>", "Code mort ; une modification casse ailleurs"],
 ["<b>Portabilité</b>", "Facile à installer sur un autre environnement", "Adaptabilité, installabilité, remplaçabilité", "Ne tourne que sur un serveur précis"]], [20, 28, 30, 22], cls="t ct")}
{T(["Terme lié", "Définition"], [
 ["<b>Qualité externe</b>", "Vue par l'utilisateur à l'exécution (performance, fiabilité) → tests dynamiques"],
 ["<b>Qualité interne</b>", "Vue dans le code (lisibilité, code mort, couplage) → analyse statique, revue de code"],
 ["<b>Assurance qualité</b>", "Actions <b>préventives</b> sur le processus (PQP, normes de codage, revues)"],
 ["<b>Contrôle qualité</b>", "Vérifications <b>sur le produit</b> (tests, inspections)"],
 ["<b>Workflow</b> (flux de travail)", "Enchaînement automatisé des étapes et validations (ex. revue → tests CI → fusion → déploiement)"]], [24, 76])}
{KEY("Phrase type : « Ce problème relève de la [caractéristique] (sous-caractéristique : [x]) car [symptôme de l'énoncé]. Solution : [action] vérifiée par [type de test]. »")}
""")

add("R3", R, "Corrigé Partie I — problèmes, caractéristiques, solutions", f"""
{Q("A", "Identifier les problèmes de qualité")}
{A(OL(["<b>Problème de performance</b> : temps de réponse dégradé sous une charge de 200 utilisateurs (montée en charge non maîtrisée).",
 "<b>Problème de correction fonctionnelle</b> : des fonctions ne respectent pas leur spécification (défauts / défaillances).",
 "<b>Problème de qualité du code</b> : code mort (variables déclarées jamais utilisées), signe d'un code peu soigné et difficile à lire.",
 "<b>Problème de régression</b> : un changement casse d'autres fonctionnalités → fort <b>couplage</b> et absence de tests de non-régression."]))}
{Q("B + C", "Caractéristique associée et solution (une fiche par problème)")}
{PR("1. Lent à 200 utilisateurs", [
 ("Caractéristique", "<b>Efficacité de performance</b> (comportement temporel, capacité)"),
 ("Justification", "Le temps de réponse dépend de la charge : la capacité prévue n'est pas tenue."),
 ("Solutions", UL(["Tests de <b>charge et de montée en charge</b> (JMeter) pour trouver le goulot (le point qui ralentit)", "Optimiser les requêtes (index, pas de requête par ligne) · cache · pool de connexions", "Ajouter des serveurs (scalabilité)", "Fixer un objectif mesurable (ex. &lt; 2 s à 200 utilisateurs)"]))])}
{PR("2. Fonctionnalités incorrectes", [
 ("Caractéristique", "<b>Adéquation fonctionnelle</b> (exactitude / correction)"),
 ("Justification", "Le résultat produit n'est pas celui de la spécification."),
 ("Solutions", UL(["Revoir les <b>exigences</b> avec les utilisateurs", "<b>Tests fonctionnels</b> boîte noire (classes d'équivalence, valeurs limites)", "Tests d'<b>acceptation</b> (recette) · matrice exigences ↔ tests", "Fiches d'anomalie et corrections priorisées"]))])}
{REFS("R3B", label="problèmes 3 et 4")}
""")

add("R3B", R, "Corrigé Partie I (suite) — problèmes 3 et 4", f"""
{PR("3. Variables non utilisées", [
 ("Caractéristique", "<b>Maintenabilité</b> (analysabilité, modifiabilité)"),
 ("Justification", "Le code mort rend le code plus long et plus difficile à comprendre ; il peut cacher un oubli (variable calculée mais jamais utilisée)."),
 ("Solutions", UL(["<b>Analyse statique</b> (SonarQube, avertissements du compilateur, linter = outil qui lit le code sans l'exécuter)", "<b>Revue de code</b> · <b>refactoring</b> (supprimer le code mort)", "Règles de codage dans le PQP", "Contrôle bloquant dans le pipeline CI"]))])}
{PR("4. Une modification casse d'autres fonctions", [
 ("Caractéristique", "<b>Maintenabilité</b> (modularité, testabilité) ; effet visible sur la <b>fiabilité</b>"),
 ("Justification", "Modules trop couplés et aucun filet de sécurité de tests."),
 ("Solutions", UL(["<b>Tests de non-régression automatisés</b> (JUnit) lancés à chaque commit par l'<b>intégration continue</b>", "Tests unitaires sur chaque module", "<b>Analyse d'impact</b> avant modification", "Réduire le couplage (interfaces, modules)", "Gestion de versions et revue avant fusion"]))])}
{KEY("Le lien avec le « WorkFlow » : intégrer analyse statique + tests unitaires + tests de régression dans le pipeline (commit → build → tests → revue → fusion) corrige durablement les problèmes 3 et 4.")}
""")

add("R4", R, "Corrigé Partie II — cas de test de la connexion", f"""
<p class="sm"><b>Hypothèses à écrire</b> : compte existant <i>ali@estem.ma</i> / <i>Azerty@123</i> ; e-mail au format nom@domaine.ext ; blocage après <b>5 échecs</b> pendant 15 min (règle supposée, à confirmer).</p>
{T(["ID", "Situation", "Données de test", "Étapes", "Résultat attendu", "Type"], [
 ["CT1", "1. Valide + correct", "ali@estem.ma / Azerty@123", "Saisir, cliquer Connexion", "Accès à l'accueil, session ouverte, nom affiché", "Nominal"],
 ["CT2a", "2. E-mail invalide", "aliestem.ma (sans @)", "Saisir + mot de passe valide, valider", "Message « format d'e-mail invalide », pas de connexion", "Erreur"],
 ["CT2b", "2. E-mail invalide", "ali@ · @estem.ma · ali@estem", "Idem", "Même message ; aucun appel au serveur si contrôle côté client", "Erreur / limite"],
 ["CT3", "3. Mot de passe incorrect", "ali@estem.ma / azerty@123 (casse)", "Saisir, valider", "Message générique « identifiants incorrects », champ mot de passe vidé, compteur d'échecs + 1", "Erreur"],
 ["CT4a", "4. Champs vides", "e-mail vide / Azerty@123", "Valider", "« E-mail obligatoire », pas de connexion", "Erreur"],
 ["CT4b", "4. Champs vides", "ali@estem.ma / mot de passe vide", "Valider", "« Mot de passe obligatoire »", "Erreur"],
 ["CT4c", "4. Champs vides", "les deux vides (ou espaces seuls)", "Valider", "Les 2 messages ; bouton sans effet", "Erreur / limite"],
 ["CT5", "5. E-mail inexistant", "inconnu@estem.ma / Azerty@123", "Saisir, valider", "<b>Même</b> message générique que CT3 (ne pas révéler que le compte n'existe pas)", "Erreur / sécurité"],
 ["CT6a", "6. Tentatives répétées", "4 mauvais mots de passe puis le bon", "Valider 5 fois", "4 refus puis connexion réussie ; compteur remis à 0", "Limite (N−1)"],
 ["CT6b", "6. Tentatives répétées", "5 mauvais mots de passe", "Valider 5 fois", "Compte bloqué 15 min (ou CAPTCHA), message clair, alerte / journal", "Limite (N) / sécurité"],
 ["CT6c", "6. Tentatives répétées", "6e essai avec le bon mot de passe pendant le blocage", "Valider", "Refusé tant que le délai n'est pas écoulé ; accepté après 15 min", "Limite (N+1)"]], [7, 15, 21, 15, 31, 11], cls="t ct")}
{T(["Préconditions communes", "Bonus apprécié"], [[UL(["Application déployée, page de connexion ouverte", "Compte de test actif, compteur d'échecs à 0"]),
 UL(["Mot de passe masqué ; injection SQL <i>' OR 1=1 --</i> refusée", "Automatisable en Selenium (voir P3) ; taux de réussite = conformes ÷ exécutés"])]], [50, 50])}
""")

# =================================================================== L lexique
L = "L · Lexique — définitions clés"
add("L1", L, "Test logiciel (A → Z)", GLOSS([
 ("Anomalie / défaillance", "Manifestation <b>externe</b> d'un défaut : comportement observé différent de l'attendu ou du spécifié."),
 ("Assertion", "Instruction qui vérifie un résultat dans un test automatisé (assertEquals, assertTrue, assertThrows)."),
 ("Bêta-test", "Produit quasi terminé distribué à des utilisateurs (testeurs bêta) qui signalent les dysfonctionnements."),
 ("Boîte blanche", "Test <b>structurel</b> fondé sur l'analyse du <b>code source</b> (couverture, conditions, boucles)."),
 ("Boîte noire", "Test <b>fonctionnel</b> fondé sur la <b>spécification</b>, sans regarder le code ; peut s'écrire avant le codage."),
 ("Cas de test (CT)", "Scénario à exécuter avec ses préconditions, étapes et résultat attendu."),
 ("Classe d'équivalence", "Groupe de valeurs d'entrée que le logiciel doit traiter de la même façon ; on en teste une par groupe."),
 ("Couverture de code", "Part du code exécutée par les tests (lignes, appels, boucles, décisions)."),
 ("Couverture de données", "Tests orientés données : valides, invalides, peu de données, trop de données."),
 ("Défaut", "État interne invalide du logiciel après l'activation d'une erreur (le code faux)."),
 ("Données de test (DT)", "Valeurs concrètes utilisées pour exécuter un cas de test."),
 ("Erreur", "Faute <b>humaine</b> du développeur (programmation ou logique) à l'origine d'un défaut."),
 ("Oracle", "Ce qui fournit le <b>résultat attendu</b> et permet de rendre le verdict."),
 ("Pilote (driver)", "Programme qui lit les DT, appelle le module à tester et compare au résultat de l'oracle."),
 ("Souche (stub)", "Faux module qui remplace un module appelé ; renvoie en général une valeur fixe."),
 ("Test", "Exécution ou évaluation d'un système pour vérifier qu'il répond à ses spécifications ou identifier les écarts attendu / obtenu (IEEE)."),
 ("Test d'acceptation", "Tests formalisés et exigés par le <b>client</b> pour accepter le produit (recette)."),
 ("Test d'intégration", "Vérifie que les composants s'intègrent entre eux et avec l'environnement du client."),
 ("Test de performance", "Évalue le système par rapport à des exigences de rapidité ou de charge (ex. < 30 ms)."),
 ("Test de régression", "Sous-ensemble des tests rejoué pour vérifier qu'une modification n'a pas d'effet de bord."),
 ("Test de stress", "Test <b>au-delà</b> des attentes non fonctionnelles du client."),
 ("Test dynamique / statique", "<b>Dynamique</b> : on exécute le système · <b>statique</b> : relecture, inspection, revue de code sans exécution."),
 ("Test système", "Test en boîte noire des exigences <b>non fonctionnelles</b> (stress, performance, utilisabilité)."),
 ("Test unitaire", "Test en boîte blanche d'une portion de code (classe, fonction) ; vise couverture de code et de données."),
 ("Valeur limite", "Valeur à la frontière d'une règle (min, max, juste avant, juste après) ; là où se cachent les bugs."),
 ("Verdict", "Résultat d'un test : succès si obtenu = attendu, sinon échec."),
]))

add("L2", L, "Qualité, plans et DevOps (A → Z)", GLOSS([
 ("Artefact", "Fichier produit par un job CI et conservé (.jar, dist/, .apk) pour les étapes suivantes."),
 ("CAMS", "Piliers de la culture DevOps : <b>Culture, Automatisation, Mesure, Partage</b>."),
 ("Critère d'arrêt", "Condition qui termine une campagne : couverture atteinte, nombre d'erreurs, temps imparti."),
 ("Déploiement continu", "Chaque modification passe automatiquement toute la chaîne jusqu'à la production, <b>sans intervention humaine</b>."),
 ("DevOps", "Pratiques qui automatisent les processus entre Dev et Ops ; <b>collaboration + automatisation + amélioration continue</b>."),
 ("Dossier de tests", "Ensemble des fiches de tests d'une campagne."),
 ("Fiche d'anomalie", "Fiche de non-conformité (de bug) émise quand un test échoue ; liée à la gestion des corrections."),
 ("Fiche de test", "Actions, jeux de données, valeurs et comportements attendus d'un test."),
 ("Git", "Système de gestion de versions distribué : dépôt, commit, branche, merge, push / pull."),
 ("Intégration continue (CI)", "Le logiciel est reconstruit et testé <b>à chaque modification</b> ; build et tests quotidiens, commits fréquents."),
 ("Job / stage / pipeline", "Job = tâche scriptée · stage = étape ordonnée · pipeline = ensemble déclenché par un push."),
 ("Livraison continue", "CI + déploiement automatisé : le logiciel est <b>prêt</b> à partir en production, sur décision humaine."),
 ("Ops", "Équipes chargées de la mise en production et du maintien en conditions opérationnelles (stabilité)."),
 ("Plan de tests", "Document obligatoire qui définit quoi tester, dans quel ordre, l'environnement, les procédures, les fiches et les critères d'arrêt."),
 ("PQP", "Plan Qualité Projet : organisation, responsabilités, types et objectifs de tests, outils, moyens et délais."),
 ("Priorité 1-6", "Fatal · Critique · Majeur · Medium · Mineur · Cosmétique."),
 ("Rapport de tests", "Synthèse : exécution des fiches, analyse attendu / obtenu, fiches d'anomalie, résultats, comptes rendus."),
 ("Runner (GitLab)", "Agent qui exécute les jobs du pipeline (executor shell ou docker), choisi par tags."),
 ("Taux de réussite", "Tests conformes ÷ tests exécutés × 100."),
 ("Tests exploratoires", "Tests <b>non automatisés</b> menés par des experts, sans script préétabli."),
]))

# =================================================================== V examen probable
V = "V · Examen probable (théorique) + corrigé"
add("V0", V, "Résumé V : l'examen probable (théorique) en 2 h", f"""
{CLAIR("Ce sujet a été construit <b>avant</b> de voir les vrais sujets : il entraîne aux <b>questions de cours</b> (QCM, définitions, DevOps) qui peuvent tomber en plus de la pratique.")}
{H("Schéma — gestion du temps (20 points, 2 h)")}
{FLOW([("QCM", "4 pts · 10 min"), ("Cours", "5 pts · 20 min"), ("Exercice", "3 pts · 15 min"), ("Étude de cas", "6 pts · 50 min"), ("DevOps", "2 pts · 10 min"), ("Relecture", "15 min")], dark=(3,), per_row=6)}
{CALC([("Règles", "300 DH / jour · −10 % si ≥ 7 jours · AUTO15 −15 % si montant ≥ 1 000 DH, non cumulable avec −10 %"),
 ("Données", "exemple : 5 jours + code AUTO15"),
 ("Montant", "5 × 300 = 1 500 DH"),
 ("Tester les règles", "5 &lt; 7 → pas de −10 % · 1 500 ≥ 1 000 → AUTO15 possible"),
 ("Résultat", "1 500 × 0,85 = <b>1 275 DH</b>")], "Calcul type — location de voitures (méthode)")}
{RESUME(["QCM : relire les pièges du mémo M1 (blanche / noire, système = non fonctionnel, livraison ≠ déploiement).",
 "Question de cours = définition + rôle + exemple + lien (gabarit A2).", "Exercice « note &gt; 10 » = chaîne de l'erreur + valeurs limites.",
 "Étude de cas = tableau de cas + taux + priorités + décision justifiée."])}
{REFS("V1", "VS1", "V2", "V3")}
""")

add("V1", V, "Sujet probable — 2 h, documents non autorisés", f"""
<p class="sm">Sujet construit à partir des supports (aucun ancien examen fourni) : mêmes notions et même forme que le TD1, le TD PQP et l'étude de cas.</p>
{H("Partie I — QCM (4 pts, une seule bonne réponse)")}
{OL(["Selon Myers, un test réussi est un test qui : a) ne trouve aucun défaut b) trouve un défaut c) couvre 100 % du code",
 "La manifestation externe d'une faute s'appelle : a) erreur b) défaut c) défaillance", "Le composant qui simule un module appelé est : a) le pilote b) la souche c) l'oracle",
 "Un test fondé sur la spécification est : a) boîte blanche b) boîte noire c) statique", "Une revue de code en réunion est un test : a) dynamique b) statique c) de stress",
 "Vérifier qu'une correction n'a rien cassé : a) régression b) acceptation c) bêta", "Le document qui fixe organisation, outils, moyens et délais des tests : a) rapport b) PQP c) fiche d'anomalie",
 "Mise en production sans intervention humaine : a) intégration continue b) livraison continue c) déploiement continu"])}
{H("Partie II — Questions de cours (5 pts)")}
{OL(["Définir le test logiciel (IEEE). (1)", "Expliquer le rôle du pilote, de la souche et de l'oracle. (1,5)", "Citer et définir 4 niveaux de test. (1,5)", "Définir DevOps et ses 4 piliers. (1)"])}
{H("Partie III — Exercice (3 pts)")}
<p class="sm">Code : <b>si note &gt; 10 alors « Admis »</b>. Spécification : admis si note ≥ 10 (note de 0 à 20). Pour 10, le système affiche « Ajourné ».</p>
{OL(["Identifier l'erreur, le défaut et la défaillance. (1,5)", "Quelle technique de test aurait trouvé ce bug ? Proposer 6 valeurs de test. (1,5)"])}
{H("Partie IV — Étude de cas « location de voitures » (6 pts)")}
<p class="sm">Conducteur de <b>21 à 75 ans inclus</b>, permis depuis <b>≥ 2 ans</b> · durée <b>1 à 30 jours</b> · <b>300 DH / jour</b> · <b>−10 %</b> si durée ≥ 7 jours · code <b>AUTO15 (−15 %)</b> si montant ≥ 1 000 DH, non cumulable avec −10 %, code inconnu = erreur · réservation confirmée seulement si paiement accepté.</p>
{OL(["Construire 12 cas de test (ID, description, données, résultat attendu, type). (4)", "Résultats : 20 tests, 16 conformes ; 1 anomalie « total faux avec AUTO15 », 1 « bouton mal aligné ». Taux, priorités (1-6), livraison ? (2)"])}
{H("Partie V — DevOps (2 pts)")}
{OL(["Différence entre intégration, livraison et déploiement continus. (1)", "Rôle du runner GitLab et intérêt de <b>when: manual</b>. (1)"])}
""")

add("VS1", V, "Sujet probable — méthode question par question", f"""
{SJ("Sujet probable · 2 h · documents non autorisés · 20 points · énoncé complet : page V1", T(["Partie", "Points", "Temps conseillé", "Ce qu'on te demande"], [
 ["I. QCM", "4", "10 min", "8 questions, une seule bonne réponse"], ["II. Cours", "5", "20 min", "IEEE · pilote / souche / oracle · 4 niveaux · DevOps"],
 ["III. Exercice", "3", "15 min", "note &gt; 10 : erreur, défaut, défaillance + technique"], ["IV. Étude de cas", "6", "50 min", "location de voitures : 12 cas + campagne"],
 ["V. DevOps", "2", "10 min", "CI / livraison / déploiement · runner · when: manual"]], [20, 10, 18, 52], cls="t ct"))}
{METHODE(["<b>I</b> : pour chaque question, cherche le <b>mot-clé</b> (« externe » → visible ; « simule » → remplace ; « sans humain » → automatique).",
 "<b>II</b> : gabarit définition → rôle → exemple → lien (A2). Pour les niveaux : du plus petit au plus grand (E0, pyramide).",
 "<b>III</b> : compare le code (« &gt; ») et la spécification (« ≥ ») ; la donnée qui montre la différence est la <b>valeur limite</b>. Propose des valeurs juste avant, pile, juste après, et hors de 0-20.",
 "<b>IV.1</b> : surligne 21, 75, 2 ans, 1, 30, 7 jours, 1 000 DH ; limites des 2 côtés ; calcule chaque montant (calcul type de V0) ; ajoute la combinaison −10 % + AUTO15.",
 "<b>IV.2</b> : taux = conformes ÷ exécutés × 100 ; priorité selon l'impact (argent faux ? interface ?) ; décision = critères d'arrêt.",
 "<b>V</b> : qui appuie sur le bouton de mise en production ? personne / un humain → la différence entre les 2 « CD »."])}
{REFS("V2", "V3", label="corrigé")}
""")

add("V2", V, "Corrigé — QCM et questions de cours", f"""
{Q("I", "QCM", "4 pts")}
{A("1 <b>b</b> · 2 <b>c</b> · 3 <b>b</b> · 4 <b>b</b> · 5 <b>b</b> · 6 <b>a</b> · 7 <b>b</b> · 8 <b>c</b>")}
{Q("II.1", "Définition du test (IEEE)", "1 pt")}
{A("Exécution ou évaluation d'un système ou d'un composant, par des moyens automatiques ou manuels, pour vérifier qu'il répond à ses spécifications ou identifier les différences entre résultats attendus et obtenus.")}
{Q("II.2", "Pilote, souche, oracle", "1,5 pt")}
{A(UL(["<b>Pilote</b> : lit les données de test, appelle le module, compare le résultat à l'oracle.", "<b>Souche</b> : simule un module appelé non disponible en renvoyant une valeur fixe.", "<b>Oracle</b> : fournit le résultat attendu, permet le verdict succès / échec."]) + "<p>Ils forment l'environnement d'un test unitaire et ne sont pas livrés.</p>")}
{Q("II.3", "4 niveaux de test", "1,5 pt")}
{A(UL(["<b>Unitaire</b> (boîte blanche, une fonction)", "<b>Intégration</b> (composants entre eux)", "<b>Système</b> (non fonctionnel : performance, stress)", "<b>Acceptation</b> (exigé par le client)"]) + "<p>Aussi : régression et bêta.</p>")}
{Q("II.4", "DevOps et ses piliers", "1 pt")}
{A("<p><b>Ensemble de pratiques qui automatisent les processus entre développement et exploitation.</b></p><p>= collaboration + automatisation + amélioration continue.</p><p>Piliers (CAMS) : <b>Culture, Automatisation, Mesure, Partage</b>.</p>")}
{Q("III", "Exercice note > 10", "3 pts")}
{A(UL(["<b>Erreur</b> : le développeur a écrit <b>&gt;</b> au lieu de <b>≥</b> (erreur de logique).", "<b>Défaut</b> : la condition « note &gt; 10 » dans le code.", "<b>Défaillance</b> : pour 10, « Ajourné » est affiché au lieu de « Admis »."]) + "<p>Technique : <b>valeurs limites</b> (boîte noire). Valeurs : <b>9,99 · 10 · 10,01 · 0 · 20 · −1 / 21</b> (invalides), plus vide.</p>")}
{Q("V", "DevOps", "2 pts")}
{A(UL(["<b>CI</b> (intégration continue) : build + tests à chaque modification.", "<b>Livraison continue</b> : CI + déploiement automatisé, prêt à partir, mise en production sur décision humaine.", "<b>Déploiement continu</b> : tout part en production automatiquement, sans intervention humaine.", "<b>Runner</b> : agent (sur la build-vm) qui exécute les jobs du pipeline (chaîne d'étapes automatiques).", "<b>when: manual</b> : le déploiement attend un clic → contrôle humain avant la production (livraison continue)."]))}
""")

add("V3", V, "Corrigé — étude de cas « location de voitures »", f"""
{Q("IV.1", "12 cas de test", "4 pts")}
{T(["ID", "Description", "Données", "Résultat attendu", "Type"], [
 ["LV01", "Location standard", "Âge 30, permis 5 ans, 3 jours", "900 DH, acceptée", "Nominal"],
 ["LV02", "Âge minimum", "21 ans", "Accepté", "Limite"], ["LV03", "Âge sous le minimum", "20 ans", "Refusé", "Limite"],
 ["LV04", "Âge maximum / au-dessus", "75 · 76 ans", "75 accepté · 76 refusé", "Limite"],
 ["LV05", "Permis limite", "2 ans · 1 an 11 mois", "Accepté · refusé", "Limite"],
 ["LV06", "Durée min / invalide", "1 jour · 0 jour", "300 DH · refusé", "Limite"],
 ["LV07", "Durée max / au-dessus", "30 · 31 jours", "30 × 300 × 0,90 = 8 100 DH · refusé", "Limite"],
 ["LV08", "Seuil −10 %", "6 · 7 jours", "1 800 DH · 2 100 × 0,90 = 1 890 DH", "Limite"],
 ["LV09", "AUTO15 valide", "4 jours", "1 200 × 0,85 = 1 020 DH", "Nominal"],
 ["LV10", "AUTO15 sous le seuil", "3 jours (900 DH)", "Code refusé, 900 DH", "Limite"],
 ["LV11", "AUTO15 + longue durée", "7 jours + AUTO15", "Non cumulable : 1 890 DH, code refusé", "Combinaison"],
 ["LV12", "Code inconnu · paiement refusé", "XYZ · solde insuffisant", "Erreur code · réservation non confirmée", "Erreur"]], [9, 24, 25, 30, 12], cls="t ct")}
<div class="calc">Seuil AUTO15 (≥ 1 000 DH) : 3 jours = 900 DH → refusé ; 4 jours = 1 200 DH → accepté. Seuil −10 % : 6 jours non, 7 jours oui.</div>
{Q("IV.2", "Résultats de la campagne", "2 pts")}
<div class="calc">Taux de réussite = 16 ÷ 20 × 100 = 80 %</div>
{T(["Anomalie", "Priorité (cours)", "Justification"], [
 ["Total faux avec AUTO15", "<b>2 – Critique</b>", "Montant facturé faux : ne peut pas passer en production"],
 ["Bouton mal aligné", "<b>6 – Cosmétique</b>", "Interface uniquement, sans lien avec les exigences"]], [30, 22, 48])}
{A("<b>Non livrable</b> : 80 % et une anomalie critique ouverte. Corriger le calcul, rejouer LV09-LV11 + suite de non-régression, puis décider. 2 tests échoués restants à analyser (fiches d'anomalie).")}
{KEY("Ce qu'il note : bornes justes (≥ / >), formule du calcul écrite, type de chaque cas, et une décision de livraison JUSTIFIÉE par les critères d'arrêt.")}
""")

# =================================================================== M mémo
add("M0", "M · Mémo par cœur", "Résumé M : les 2 derniers jours et le jour J", f"""
{FLOW([("J−2 matin", "TS1 en 2 h, seul"), ("J−2 soir", "TS2-TS3 en 2 h"), ("J−1 matin", "CS1 + KS1-KS3"), ("J−1 soir", "M1 + E12 + A0"), ("Jour J", "imprimer T, P, E12")], dark=(4,))}
{RESUME(["Documents autorisés (sujets 2025-26) : avoir <b>imprimées</b> les pages JUnit / Selenium (P1-P4, T4, T6, T7) et les calculs E12.",
 "Lire <b>tout</b> le sujet 5 min ; surligner chaque nombre ; écrire les hypothèses en haut de la copie.",
 "Tableau de cas : commencer par le nominal, puis les limites, puis les erreurs ; colonne type toujours remplie.",
 "JUnit : squelette d'abord (@BeforeEach, imports), puis un @Test par ligne du tableau.",
 "Selenium : @BeforeEach driver + get · locators By.id · assertion · @AfterEach quit.",
 "Garder 10 min pour relire : ≥ ou &gt; ? null testé ? delta ? décision justifiée ?"])}
{REFS("M1", "A0", "T0", "E12")}
""")

add("M1", "M · Mémo par cœur", "Listes, formules, pièges", f"""
{T(["À savoir", "Contenu"], [
 ["Chaîne de l'erreur", "<b>Erreur</b> (humain) → <b>défaut</b> (code) → <b>défaillance</b> (visible)"],
 ["Processus", "CT → DT → oracle → pilote (+ souches) → verdict → rapport"],
 ["5 classifications", "Mode (manuel / auto) · modalité (statique / dynamique) · méthode (blanche / noire) · niveau · caractéristique"],
 ["Niveaux", "Unitaire · intégration · fonctionnel / système · acceptation · régression · bêta"],
 ["Classes de défaut", "Calcul · logique · entrée-sortie · traitement des données · interface · définition des données"],
 ["Objectifs des tests", "Détecter · vérifier · valider les performances · réduire les coûts"],
 ["PQP (5)", "Organisation · responsabilités · types / objectifs par niveau · outils · moyens et délais"],
 ["Plan de tests", "Éléments et ordre · environnement · procédures · fiches · critères d'arrêt · priorisation"],
 ["Priorités 1-6", "Fatal · Critique · Majeur · Medium · Mineur · Cosmétique"],
 ["Rapport (5)", "Exécuter · analyser · fiches d'anomalie · consigner · comptes rendus"],
 ["Taux de réussite", "conformes ÷ exécutés × 100"],
 ["Cas de test (7 col.)", "ID · description · préconditions · données · étapes · attendu · type"],
 ["Limites", "min−1 · min · min+1 · max−1 · max · max+1 + vide / négatif / texte"],
 ["DevOps", "Collaboration + automatisation + amélioration continue · CAMS"],
 ["Boucle", "Plan · Code · Build · Test · Release · Deploy · Operate · Monitor"],
 ["Livraison continue", "Commit → unitaires → acceptation → performance → exploratoires → production"],
 ["CI (4)", "Build quotidien · tests quotidiens · commits quotidiens · observation des changements"]], [24, 76])}
{H("Pièges")}
{UL(["Boîte <b>blanche</b> = code ; boîte <b>noire</b> = spécification.", "Test système = <b>non fonctionnel</b> ; test fonctionnel = fonctionnalités.", "Régression = rejouer d'<b>anciens</b> tests après une modification.",
 "Livraison continue ≠ déploiement continu (bouton humain ou pas).", "Toujours écrire la <b>date de référence</b> et les hypothèses.", "Valeurs limites : vérifier « inclus » (≥) ou « exclu » (&gt;)."])}
""")

DOC.index = [
 ("Acceptation (test)", "E5 L1"), ("Ambiguïtés de spécification", "C4"), ("Assertions JUnit", "E10"), ("Attente explicite", "E10"), ("Bêta-test", "E5"),
 ("Boîte blanche / noire", "E4 X1"), ("Boucle DevOps", "D2"), ("Bugs célèbres", "E1"), ("CAMS (4 piliers)", "D1"), ("Cas de test (méthode)", "E7 C1"),
 ("Chaîne de l'erreur", "E2 X1"), ("CI / CD", "D2 D3"), ("Classes de défaut", "E2"), ("Classifications (5)", "E4"), ("Couverture", "E6 E12"),
 ("Critères d'arrêt", "E8 X4"), ("Cycle en V", "E5"), ("Définitions du test", "E1"), ("Déploiement continu", "D2"), ("DevOps (définition)", "D1"),
 ("Erreur / défaut / défaillance", "E2"), ("Étude de cas train", "C1-C4"), ("Examen probable", "V1-V3"), ("Fiche d'anomalie", "E9"), ("Git", "D4"),
 ("GitLab CI (pipeline)", "D4"), ("Intégration (test)", "E5"), ("Lexique", "L1 L2"), ("Livraison continue", "D2 D3"), ("MediShop (TD)", "X3 X4"),
 ("Oracle", "E3"), ("Performance (test)", "E6 R3"), ("Pilote / souche", "E3"), ("Plan de tests", "E8 X5"), ("PQP", "E8 X3"),
 ("Priorité 1-6", "E9 X4"), ("Prix et TRAIN20", "C3"), ("Rapport de tests", "E9"), ("Régression", "E6 C4"), ("Runner", "D4"),
 ("Selenium", "E10 P3 P4"), ("Scénario de test (modèle)", "E11"), ("Gherkin (Étant donné…)", "E11"), ("JUnit (code corrigé)", "P1 P2 P2B K7"),
 ("TP corrigés", "P1-P6"), ("Mini-projet étudiants (TD3)", "P5"), ("Pipeline : scénarios", "P6"), ("Virement BankEasy", "K1-K3"), ("FoodGo (livraison)", "K4-K6"),
 ("BiblioNet (bibliothèque)", "K7 K8"), ("Études de cas d'application", "K1-K8 C1-C4"), ("Fiche d'anomalie rédigée", "K3"), ("Statique / dynamique", "E4"), ("Stratégie du prof", "A1 A2"), ("Stress (test)", "E6"), ("Tachegest (plan)", "X5"),
 ("Taux de réussite", "E9 X4"), ("TD1", "X1 X2"), ("Unitaire (test)", "E5 E10"), ("Valeurs limites", "E7 C2 E12"),
 ("ISO 25010 (qualité)", "R2"), ("Connexion : cas de test", "R4 P3"),
 ("Maintenabilité", "R2 R3 R3B"), ("Examens réels 2025-27", "T1-T7B R1-R4"),
 ("Cinéma / vols / TemperatureConverter", "T2-T7B"),
 ("Sujets sans réponse", "XS1-VS1"),
]

# ---- ordre d'impression : chaque sujet est suivi directement de son corrigé
DOC.arrange("XS1", "X1", "X2", "XS2", "X3", "XS3", "X4", "X5")
DOC.arrange("PS1", "P1", "P2", "P2B", "PS2", "P3", "P4", "P5", "P6")
DOC.arrange("KS1", "K1", "K2", "K3", "KS2", "K4", "K5", "K6", "KS3", "K7", "K8")
DOC.arrange("T1", "TS1", "T2", "T3", "T4", "TS2", "T5", "T6", "T6B", "TS3", "T7", "T7B")
