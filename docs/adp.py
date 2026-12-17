# -*- coding: utf-8 -*-
"""Aide-mémoire Architecture Logicielle et Design Patterns. Build: py make_pdf.py adp

Source : ArchitectureLogicielleDesignPatterns/Cours/SamDimcoursDpattern1.docx (types d'architectures :
monolithique, microservices, distribuée ; design pattern Singleton ; exercices Etudiant et connexion
Oracle avec corrections). Le nom du prof n'apparaît pas dans le support. Aucun ancien examen fourni :
stratégie, TP générés et 4 examens probables sont déduits du cours. La partie B (bases objet, UML,
SOLID) et la partie S (chaque pattern expliqué : fiche, analogie, UML, code) sont des compléments,
au cas où la suite du cours (« Dpattern2 ») les aborde.
"""
from pdfgen import BOX, CALC, COVER, Doc, FLOW, GLOSS, H, KEY, METHODE, OL, PIEGES, PR, REF, RESUME, SUJET, T, UL

DOC = Doc(
    title="Architecture Logicielle et Design Patterns · aide-mémoire",
    footer="Architecture Logicielle et Design Patterns · aide-mémoire",
    pdf="ADP_Architecture_Design_Patterns_Aide_Examen.pdf",
    toc_panels=3,
    flow=True,
    cover=COVER(
        kicker="Révision · examen final GL", year="2026 – 2027",
        title="ARCHITECTURE<br>LOGICIELLE<br>&amp; DESIGN<br>PATTERNS", badge="ADP", title_size="34", title_lh=".95", title_ls="-.03", badge_ls="-.02",
        subtitle="Stratégie · architectures et Singleton expliqués pas à pas · exercices du cours corrigés · 6 TP générés corrigés · 4 examens probables corrigés",
        boxes=("<b>5e année SDDI · parcours GL</b><br>Support : cours « Design Pattern 1 »", "<b>Dim. 20/12/2026 · 08h – 10h</b><br>UML + code Java + architectures"),
        howto_title="MODE D'EMPLOI (RÉVISION)",
        howto="Chaque partie commence par une page <b>x0</b> = résumé (schéma + points clés + pièges). Les pages <b>xS</b> (TS, GS, VS) = <b>sujet sans réponse</b> + méthode : fais-le seul, chrono en main, <b>avant</b> le corrigé. (1) Lis <b>A</b> et <b>B</b> → (2) comprends <b>E</b> (traces pas à pas en E10 – E12) avec le lexique <b>L</b> → (3) <b>TS</b> puis <b>T</b> → (4) <b>GS</b> puis <b>G</b> → (5) <b>VS</b> en 2 h puis corrigés <b>V</b> → (6) autres patterns : <b>S</b> → (7) la veille : <b>M</b>.",
        legend="<b>A</b> Stratégie · <b>B</b> Bases objet, UML, SOLID · <b>E</b> Cours expliqué · <b>T</b> Exercices du cours corrigés · <b>G</b> TP générés corrigés · <b>S</b> Patterns expliqués un par un · <b>L</b> Lexique · <b>V</b> 4 examens probables + corrigés · <b>M</b> Mémo · <b>x0</b> résumé de la partie · <b>xS</b> sujet sans réponse",
    ),
    extra_css="""
svg.dg{display:block;width:100%;height:auto;margin:.4mm 0 1.4mm}
svg.dg text{font-family:"Segoe UI",Arial,sans-serif}
.ans p{margin:.3mm 0}
.idx{column-count:2;column-gap:4mm}
.calc{font-family:Consolas,"Courier New",monospace;font-size:7.1pt;background:#efefef;padding:1mm 1.6mm;margin:0 0 1.6mm;line-height:1.3}
pre.code{font-family:Consolas,"Courier New",monospace;font-size:7.1pt;line-height:1.17;background:#efefef;padding:.9mm 1.4mm;margin:0 0 1.4mm;white-space:pre-wrap}
table.ct td{font-size:7.1pt;line-height:1.2;padding:.4mm 1mm}
table.t th,.prac th,.clc th,.clc td,table.gl td,.xs,.rt,.pts,.flow .st,.flow .dec,.chain div,.sujet .sf{font-size:7.1pt}
table.gl td{line-height:1.22}
""",
)
add = DOC.add


# ------------------------------------------------------------------ helpers
ARROW = ('<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#000"/></marker>'
         '<marker id="tri" viewBox="0 0 12 12" refX="11" refY="6" markerWidth="9" markerHeight="9" orient="auto"><path d="M0,0 L12,6 L0,12 z" fill="#fff" stroke="#000"/></marker>'
         '<marker id="dia" viewBox="0 0 16 10" refX="0" refY="5" markerWidth="12" markerHeight="7.5" orient="auto"><path d="M0,5 L8,0 L16,5 L8,10 z" fill="#fff" stroke="#000"/></marker>'
         '<marker id="diaf" viewBox="0 0 16 10" refX="0" refY="5" markerWidth="12" markerHeight="7.5" orient="auto"><path d="M0,5 L8,0 L16,5 L8,10 z" fill="#000" stroke="#000"/></marker></defs>')


# Tailles des textes SVG : le schéma (viewBox 520) est rendu sur 497 px → FS 9.8 ≈ 7 pt imprimés.
FS, FT = 9.8, 10.4


def _tw(t, fs=FS):
    """Largeur approximative d'un texte (unités SVG)."""
    return len(t) * fs * .53


def _txt(cx, cy, lines, fs=FS, bold_first=False, fg="#000"):
    out, n = [], len(lines)
    for i, t in enumerate(lines):
        y = cy + (i - (n - 1) / 2) * (fs + 2) + fs / 3
        fw = "800" if (bold_first and i == 0) else "400"
        out.append(f'<text x="{cx}" y="{y:.1f}" text-anchor="middle" font-size="{fs}" font-weight="{fw}" fill="{fg}">{t}</text>')
    return "".join(out)


def _rect(cx, cy, w, h, lines, fill="#fff", fg="#000", bold_first=True, fs=FS, dash=False):
    d = ' stroke-dasharray="4 3"' if dash else ""
    return (f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" fill="{fill}" stroke="#000" stroke-width="1.3"{d}/>'
            + _txt(cx, cy, lines, fs, bold_first, fg))


def _ar(d, label="", lx=0, ly=0, anchor="middle", dash=False, mk="ah"):
    ds = ' stroke-dasharray="4 3"' if dash else ""
    s = f'<path d="{d}" fill="none" stroke="#000" stroke-width="1.3"{ds} marker-end="url(#{mk})"/>'
    if label:
        s += f'<text x="{lx}" y="{ly}" font-size="{FS}" font-weight="700" text-anchor="{anchor}">{label}</text>'
    return s


def _svg(w, h, body):
    return f'<svg class="dg" viewBox="0 0 {w} {h}">{ARROW}{body}</svg>'


_LH, _H1 = 12.5, 17


def _clsh(attrs, meths):
    """Hauteur d'une classe UML."""
    return _H1 + (max(1, len(attrs)) * _LH + 5) + (max(1, len(meths)) * _LH + 5)


def _clsw(name, attrs, meths):
    """Largeur minimale d'une classe UML."""
    return max([_tw(name, FT) * 1.06] + [_tw(t.lstrip("_")) for t in list(attrs) + list(meths)]) + 10


def _cls(x, y, w, name, attrs, meths):
    """Classe UML (3 compartiments). Préfixe « _ » = membre static (souligné)."""
    lh, h1 = _LH, _H1
    h2, h3 = max(1, len(attrs)) * lh + 5, max(1, len(meths)) * lh + 5
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h1 + h2 + h3}" fill="#fff" stroke="#000" stroke-width="1.3"/>'
         f'<rect x="{x}" y="{y}" width="{w}" height="{h1}" fill="#000"/>'
         f'<text x="{x + w / 2}" y="{y + 12.4}" text-anchor="middle" font-size="{FT}" font-weight="800" fill="#fff">{name}</text>'
         f'<line x1="{x}" y1="{y + h1 + h2}" x2="{x + w}" y2="{y + h1 + h2}" stroke="#000" stroke-width="1"/>')
    for base, items in ((y + h1, attrs), (y + h1 + h2, meths)):
        for i, t in enumerate(items):
            u = ' text-decoration="underline"' if t.startswith("_") else ""
            s += f'<text x="{x + 4}" y="{base + lh * (i + 1) - 1}" font-size="{FS}"{u}>{t.lstrip("_")}</text>'
    return s


def CODE(s):
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return f'<pre class="code">{s}</pre>'


def Q(n, title, pts=""):
    p = f'<span class="pts">{pts}</span>' if pts else ""
    return f'<div class="q">{n}. {title}{p}</div>'


def A(html):
    return f'<div class="ans">{html}</div>'


def CLAIR(t):
    return BOX("En clair", t, "k")


def REP(ans, why=""):
    """Réponse de corrigé : la réponse d'abord (en gras, une ligne), puis la justification courte."""
    return A(f'<p><b>➜ {ans}</b></p>' + (f'<p>{why}</p>' if why else ""))


# ------------------------------------------------------------------ schémas
def _monolithe():
    b = ""
    for i, u in enumerate(("u1 · article", "u2 · entrée", "u3 · sortie")):
        y = 30 + i * 46
        b += f'<circle cx="38" cy="{y}" r="11" fill="#fff" stroke="#000" stroke-width="1.3"/>' + _txt(38, y + 22, [u])
        b += _ar(f"M50,{y} L158,{76 + (i - 1) * 32}")
    b += '<rect x="162" y="18" width="200" height="140" fill="#efefef" stroke="#000" stroke-width="1.6"/>'
    b += _txt(262, 31, ["UN SEUL PROJET · UN SEUL SERVEUR"], FS, True)
    for i, m in enumerate(("Article", "Entrée", "Sortie")):
        b += _rect(262, 62 + i * 32, 120, 24, [m], "#fff")
    b += _rect(440, 88, 76, 44, ["BD", "unique"], "#000", "#fff")
    b += _ar("M362,88 L400,88")
    b += _txt(440, 140, ["1 bug dans « Article »", "= les 3 utilisateurs", "bloqués"])
    return _svg(520, 172, b)


def _microservices():
    b = ""
    for i, u in enumerate(("u1 → /article", "u2 → /entree", "u3 → /sortie")):
        y = 52 + i * 42
        b += f'<circle cx="26" cy="{y}" r="10" fill="#fff" stroke="#000" stroke-width="1.3"/>' + _txt(40, y + 21, [u])
        b += _ar(f"M37,{y} L128,94")
    b += '<ellipse cx="172" cy="94" rx="44" ry="24" fill="#000"/>' + _txt(172, 94, ["GATEWAY", "point d'entrée"], FS, True, "#fff")
    b += _rect(262, 20, 160, 30, ["EUREKA (annuaire)", "IP + port + nom du service"], "#e6e6e6")
    b += _ar("M190,72 L228,36", "", 0, 0, dash=True)
    for i, (s, p) in enumerate((("Service Article", ":8081"), ("Service Entrée", ":8082"), ("Service Sortie", ":8083"))):
        y = 74 + i * 38
        b += _rect(328, y, 104, 30, [s, p], "#fff")
        b += _ar(f"M216,94 L274,{y}")
        b += _ar(f"M380,{y} L414,{y}") + _rect(456, y, 80, 24, ["BD " + s.split()[1]], "#fff", bold_first=False, dash=True)
    b += _ar("M328,59 L300,36", "", 0, 0, dash=True)
    b += _txt(260, 178, ["pointillés = enregistrement · traits pleins = appels · une BD par service (bonne pratique)"])
    return _svg(520, 186, b)


def _distribuee():
    b = _rect(80, 70, 140, 64, ["Site marchand (HP)", "Java / Oracle", "carte de crédit"], "#fff")
    b += _rect(286, 70, 140, 64, ["Banque centrale", "C++ / MySQL"], "#e6e6e6")
    b += _rect(440, 140, 150, 50, ["Banque du client", "J2EE / SQL Server"], "#fff")
    b += _ar("M150,58 L214,58", "SOAP", 182, 51) + _ar("M150,84 L214,84", "JSON", 182, 99)
    b += _ar("M356,84 L398,114", "REST", 396, 94, "start")
    b += _txt(185, 150, ["Langages et bases différents : ils se parlent", "grâce au middleware / aux API", "(SOAP, REST, JSON, RMI, RPC)"])
    return _svg(520, 172, b)


def _uml_singleton(name="Singleton", attrs=("_- instance : Singleton",), meths=("- Singleton()", "_+ getInstance() : Singleton", "+ afficher() : void"), extra=None):
    cm = ["_+ main(String[]) : void"]
    cw = _clsw("Client / prog", [], cm)
    w = max(190, _clsw(name, attrs, meths))
    x = 470 - w
    h = _clsh(attrs, meths)
    y0 = 24
    b = _cls(4, y0 + 6, cw, "Client / prog", [], cm)
    b += _cls(x, y0, w, name, list(attrs), list(meths))
    mid = (4 + cw + x) / 2
    b += _ar(f"M{4 + cw},{y0 + 28} L{x - 2},{y0 + 28}", "« utilise »", mid, y0 + 21, dash=True)
    b += f'<path d="M{x + w},{y0 + 18} L{x + w + 34},{y0 + 18} L{x + w + 34},8 L{x + w / 2 + 30},8 L{x + w / 2 + 30},{y0 - 2}" fill="none" stroke="#000" stroke-width="1.2" marker-end="url(#ah)"/>'
    b += f'<text x="{x + w / 2 + 24}" y="14" text-anchor="end" font-size="{FS}">1 seule instance</text>'
    if extra:
        b += extra(x, w, y0 + h)
    return _svg(520, max(y0 + h + 4, 90) + (84 if extra else 0), b)


# =================================================================== A stratégie
S = "A · Stratégie du prof"
add("A1", S, "Analyse du support : ce que le prof a enseigné", f"""
{T(["Partie du cours", "Contenu exact", "Ce qu'il peut demander"], [
 ["<b>1. Architecture monolithique</b>", "Gestion de stocks : Article, Entrée, Sortie dans <b>un seul projet</b> installé sur le serveur ; si user1 a un problème, user2 et user3 sont bloqués ; on appelle le développeur", "Définir · avantages / inconvénients · illustrer par l'exemple"],
 ["<b>2. Microservices</b>", "Projet découpé en <b>modules / services</b> ; schéma : u1 8081/article, u2 8082/entree, u3 8083/sortie → <b>gateway</b> → services ; <b>Eureka</b> garde IP + port + service", "Schéma · rôle de la gateway et d'Eureka · comparer au monolithe"],
 ["<b>3. Distribuée</b>", "Plusieurs serveurs distants communiquent via <b>middleware ou API</b> : SOAP, REST, JSON, RMI, RPC ; exemple paiement carte : site Java/Oracle ↔ banque centrale C++/MySQL ↔ banque J2EE/SQL Server", "Définir · citer les protocoles · expliquer l'exemple"],
 ["<b>4. Design pattern Singleton</b>", "Problème : un objet connexion par utilisateur en mémoire ; solution : une seule instance ; <b>schéma UML</b> ; code Singleton + classe client", "UML + code Java + affichage d'un programme"],
 ["<b>Exercice 1</b> (corrigé)", "Singleton <b>Etudiant</b> (mat, nom, adr, afficher())", "Même exercice avec une autre classe"],
 ["<b>Exercice 2</b> (corrigé)", "Singleton de <b>connexion Oracle</b> : TAF = schéma UML + code", "Connexion BD, logger, configuration…"]], [22, 50, 28])}
{KEY("Le fichier s'appelle « Dpattern1 » : c'est la 1re partie. Si d'autres patterns sont vus en séance (Factory, Observer, Strategy…), la partie S les couvre. Le cœur sûr de l'examen : 3 architectures + Singleton (UML + code).")}
{H("Le style du prof")}
{UL(["Il part d'un <b>exemple concret</b> (gestion de stocks, carte de crédit, connexion par utilisateur) avant la théorie.",
 "Ses exercices ont toujours la même consigne : <b>« TAF : schéma UML + le code »</b>, puis une <b>correction</b> en 3 classes (classe métier, Singleton, programme client).",
 "Ses programmes affichent des messages (« creation objet », « objet deja creer ») : il peut demander <b>ce qu'affiche le programme</b>."])}
""")

add("A2", S, "Forme probable de l'examen · barème · méthode", f"""
{T(["Partie probable", "Contenu", "Points estimés", "Temps"], [
 ["I. Questions de cours", "Définir les 3 architectures, comparer monolithe / microservices, rôle gateway / Eureka, protocoles, définition d'un design pattern", "≈ 6", "30 min"],
 ["II. Exercice Singleton", "Une classe métier en Singleton : <b>schéma UML</b> + <b>code Java</b> + programme client", "≈ 8", "45 min"],
 ["III. Analyse de code / étude de cas", "Que s'affiche-t-il ? combien d'objets ? corriger un code · ou proposer une architecture pour un cas", "≈ 6", "35 min · relecture 10 min"]], [26, 50, 12, 12])}
{H("Recette du Singleton (4 éléments, notés un par un)")}
{T(["Élément", "Code", "Pourquoi"], [
 ["1. Attribut <b>privé et static</b>", "private static Etudiant etd = null;", "Garde l'unique instance, partagée par toute la classe"],
 ["2. Constructeur <b>privé</b>", "private Etudiant(…) { … }", "Interdit new Etudiant(…) depuis l'extérieur"],
 ["3. Méthode <b>public static</b> getInstance()", "public static Etudiant getInstance(…)", "Seul point d'accès ; appelée sans objet : Etudiant.getInstance()"],
 ["4. Test <b>if (instance == null)</b>", "if (etd == null) etd = new Etudiant(…);", "Crée l'objet <b>une seule fois</b>, puis renvoie le même"]], [30, 38, 32])}
{H("Schéma UML attendu")}
{UL(["Classe en 3 compartiments : nom · attributs · méthodes.", "<b>−</b> privé, <b>+</b> public ; membres <b>static soulignés</b>.", "Flèche « utilise » du client vers le Singleton + flèche de la classe vers elle-même (elle contient sa propre instance)."])}
{H("Méthode pour une question de cours")}
{T(["Ligne", "Contenu"], [["1", "<b>Définition</b>"], ["2", "<b>Exemple du cours</b> (gestion de stocks, carte de crédit)"], ["3", "<b>Avantage / inconvénient</b>"], ["4", "<b>Comparaison</b> avec l'autre architecture ou un autre pattern"]], [10, 90])}
{KEY("Points faciles à ne pas perdre : écrire « private » devant le constructeur, souligner les static dans l'UML, et montrer l'affichage du programme client.")}
""")

# =================================================================== B bases
B = "B · Bases pour comprendre les patterns"

J_POO = """interface Forme { double aire(); }                 // INTERFACE : un contrat

class Carre implements Forme {                       // RÉALISATION de l'interface
    private final double cote;                       // ENCAPSULATION (private)
    Carre(double cote) { this.cote = cote; }         // CONSTRUCTEUR
    public double aire() { return cote * cote; }
}
class Cercle implements Forme {
    private final double r;
    Cercle(double r) { this.r = r; }
    public double aire() { return Math.PI * r * r; }
}
// POLYMORPHISME : le même appel f.aire() donne un comportement différent
for (Forme f : List.of(new Carre(2), new Cercle(1)))
    System.out.println(f.aire());                    // 4.0 puis 3.14159..."""

add("B1", B, "Les notions objet indispensables pour les patterns", f"""
{CLAIR("Les design patterns sont faits avec <b>quelques briques de la programmation objet</b> : interface, héritage, polymorphisme, composition. Si on comprend ces 4 briques, on comprend tous les patterns.")}
{T(["Notion", "Définition simple", "En Java"], [
 ["<b>Classe</b>", "Modèle (plan) qui décrit des objets : attributs + méthodes", "class Article { … }"],
 ["<b>Objet / instance</b>", "Exemplaire concret créé à partir d'une classe", "new Article()"],
 ["<b>Encapsulation</b>", "Cacher les données (private) et n'y accéder que par des méthodes", "private int stock; getStock()"],
 ["<b>Héritage</b>", "Une classe fille <b>reprend</b> une classe mère et la spécialise (« est un »)", "class Etudiant extends Personne"],
 ["<b>Interface</b>", "<b>Contrat</b> : liste de méthodes sans code, que des classes s'engagent à fournir", "interface Forme { double aire(); }"],
 ["<b>Classe abstraite</b>", "Classe incomplète (méthodes abstract), qu'on ne peut pas instancier", "abstract class Rapport"],
 ["<b>Polymorphisme</b>", "Le <b>même appel</b> produit un comportement différent selon l'objet réel", "f.aire() sur Carre ou Cercle"],
 ["<b>Composition</b>", "Un objet <b>contient</b> un autre objet et lui délègue du travail (« a un »)", "class Panier { private Remise r; }"],
 ["<b>Délégation</b>", "Confier une tâche à l'objet qu'on contient", "return r.appliquer(montant);"],
 ["<b>static</b>", "Membre qui appartient à la classe, pas aux objets", "Singleton.getInstance()"]], [18, 50, 32])}
{CODE(J_POO)}
{KEY("Presque tous les patterns = UNE INTERFACE + PLUSIEURS CLASSES qui la réalisent + un client qui ne connaît que l'interface (polymorphisme).")}
""")


def _relations():
    items = [("Association", "Commande → Client", "M{a},{y} L{b},{y}", "ah", "", False),
             ("Dépendance", "Prog ⇢ Singleton", "M{a},{y} L{b},{y}", "ah", "", True),
             ("Héritage", "Etudiant ▷ Personne", "M{a},{y} L{b},{y}", "tri", "", False),
             ("Réalisation", "Carre ⇢▷ Forme", "M{a},{y} L{b},{y}", "tri", "", True),
             ("Agrégation", "Équipe ◇— Joueur", "M{a},{y} L{b},{y}", "", "dia", False),
             ("Composition", "Commande ◆— Ligne", "M{a},{y} L{b},{y}", "", "diaf", False)]
    b = ""
    for i, (nom, ex, d, end, start, dash) in enumerate(items):
        cx, y = 90 + (i % 3) * 170, 24 + (i // 3) * 62
        left, right = ex.replace("◇— ", "").replace("◆— ", "").replace("⇢▷ ", "").replace("▷ ", "").replace("⇢ ", "").replace("→ ", "").split()
        b += _rect(cx - 50, y, 62, 22, [left], "#fff", bold_first=False) + _rect(cx + 50, y, 62, 22, [right], "#fff", bold_first=False)
        ds = ' stroke-dasharray="4 3"' if dash else ""
        me = f' marker-end="url(#{end})"' if end else ""
        ms = f' marker-start="url(#{start})"' if start else ""
        b += f'<path d="{d.format(a=cx - 20, b=cx + 19, y=y)}" fill="none" stroke="#000" stroke-width="1.3"{ds}{me}{ms}/>'
        b += _txt(cx, y + 24, [nom], FT, True)
    return _svg(520, 124, b)


add("B2", B, "UML : lire et dessiner les relations entre classes", f"""
{CLAIR("Dans un diagramme de classes, <b>le type de trait</b> dit quelle relation lie deux classes. Il y a 6 traits à connaître ; les patterns en utilisent surtout 4 : <b>réalisation, héritage, association, dépendance</b>.")}
{_relations()}
{T(["Relation", "Trait", "Signification", "Traduction Java"], [
 ["<b>Association</b>", "Trait plein (flèche simple)", "A <b>connaît</b> B durablement", "attribut : private Client client;"],
 ["<b>Dépendance</b>", "Pointillés + flèche", "A <b>utilise</b> B ponctuellement", "B en paramètre ou appel : Singleton.getInstance()"],
 ["<b>Héritage</b> (généralisation)", "Trait plein + triangle vide", "A <b>est un</b> B", "class A extends B"],
 ["<b>Réalisation</b>", "Pointillés + triangle vide", "A <b>implémente</b> l'interface B", "class A implements B"],
 ["<b>Agrégation</b>", "Losange <b>vide</b> côté « tout »", "Le tout contient des parties qui <b>peuvent vivre seules</b>", "List&lt;Joueur&gt; reçue de l'extérieur"],
 ["<b>Composition</b>", "Losange <b>plein</b> côté « tout »", "Les parties <b>meurent avec</b> le tout", "lignes créées dans Commande"]], [18, 22, 32, 28], cls="t ct")}
{T(["Visibilité / multiplicité", "Signification"], [["+ · − · #", "public · privé · protégé"], ["<u>souligné</u> · <i>italique</i>", "static · abstrait"], ["«interface»", "stéréotype d'une interface"],
 ["1 · 0..1 · * · 1..*", "exactement un · zéro ou un · plusieurs · au moins un"]], [34, 66])}
{KEY("Réflexe d'examen : interface + implements → pointillés avec triangle vide ; extends → trait plein avec triangle vide ; « utilise » → pointillés avec flèche.")}
""")

add("B3", B, "Les principes de conception derrière les patterns (SOLID)", f"""
{CLAIR("Les patterns ne sont pas des recettes au hasard : ils appliquent quelques <b>principes</b> pour que le code soit facile à <b>modifier sans tout casser</b>.")}
{H("4 principes du livre GoF")}
{T(["Principe", "Explication simple", "Pattern qui l'applique"], [
 ["<b>Programmer pour une interface</b>", "Le client manipule une interface (Remise), pas une classe concrète (RemiseSolde)", "Strategy, Factory, DAO"],
 ["<b>Préférer la composition à l'héritage</b>", "Contenir un objet et lui déléguer, plutôt qu'hériter", "Strategy, Decorator, Adapter"],
 ["<b>Encapsuler ce qui varie</b>", "Isoler la partie qui change dans sa propre classe", "Strategy (calcul), Factory (création)"],
 ["<b>Couplage faible, cohésion forte</b>", "Peu de dépendances entre classes ; chaque classe fait une seule chose", "Facade, Observer, MVC"]], [30, 46, 24], cls="t ct")}
{H("SOLID (5 principes de R. Martin)")}
{T(["Lettre", "Principe", "En clair", "Exemple gestion de stocks"], [
 ["<b>S</b>", "Responsabilité unique", "Une classe = <b>une seule raison de changer</b>", "Article ne s'occupe pas d'envoyer des e-mails"],
 ["<b>O</b>", "Ouvert / fermé", "<b>Ouvert à l'extension, fermé à la modification</b>", "Ajouter RemiseSolde sans modifier Panier (Strategy)"],
 ["<b>L</b>", "Substitution de Liskov", "Une classe fille doit pouvoir <b>remplacer</b> sa mère sans casser le programme", "Toute Remise doit renvoyer un montant valide"],
 ["<b>I</b>", "Ségrégation des interfaces", "Plusieurs <b>petites interfaces</b> plutôt qu'une énorme", "Lecture et Ecriture séparées"],
 ["<b>D</b>", "Inversion des dépendances", "Dépendre d'<b>abstractions</b>, pas de classes concrètes", "Service dépend d'ArticleDAO, pas d'ArticleDAOOracle"]], [8, 20, 38, 34], cls="t ct")}
{H("Couplage et cohésion")}
{T(["Terme", "Définition", "On veut…"], [["<b>Couplage</b>", "Degré de dépendance entre deux classes", "<b>Faible</b> : changer l'une ne casse pas l'autre"], ["<b>Cohésion</b>", "Degré d'unité des responsabilités d'une classe", "<b>Forte</b> : la classe fait une seule chose cohérente"]], [18, 44, 38])}
{KEY("Phrase utile : « Ce pattern réduit le couplage car le client dépend d'une interface et non d'une classe concrète ; on peut ajouter une variante sans modifier le client (principe ouvert / fermé). »")}
""")


# =================================================================== E cours expliqué
E = "E · Cours expliqué pas à pas"

add("E1", E, "Architecture logicielle : les mots de base", f"""
{CLAIR("L'<b>architecture</b> d'un logiciel, c'est son <b>plan de construction</b> : en combien de morceaux il est découpé, où chaque morceau s'exécute, et comment ces morceaux <b>communiquent</b>.")}
{T(["Mot", "Explication simple", "Exemple (gestion de stocks)"], [
 ["<b>Module</b>", "Partie du programme qui fait une tâche", "Article, Entrée, Sortie"],
 ["<b>Service</b>", "Module qui tourne <b>tout seul</b> et répond à des requêtes", "Service Article sur le port 8081"],
 ["<b>Serveur</b>", "Machine (ou programme) qui héberge l'application", "Le serveur de l'entreprise"],
 ["<b>Client</b>", "Celui qui envoie une demande", "Le navigateur de u1"],
 ["<b>Port</b>", "Numéro qui identifie un programme sur une machine", "8081, 8082, 8083"],
 ["<b>API</b>", "« Porte d'entrée » qu'un programme offre aux autres", "GET /article/12"],
 ["<b>Middleware</b>", "Logiciel « au milieu » qui fait communiquer des systèmes différents", "Bus de messages, serveur SOAP"],
 ["<b>Déploiement</b>", "Installer une version du logiciel sur un serveur", "« Après développement, installation dans le serveur »"],
 ["<b>Scalabilité</b>", "Capacité à supporter plus d'utilisateurs", "Lancer 3 copies du service Sortie"]], [18, 44, 38])}
{H("Les 3 architectures du cours en une ligne")}
{T(["Architecture", "Idée", "Image"], [["<b>Monolithique</b>", "Tout dans <b>un seul bloc</b> déployé sur un serveur", "Une maison d'une seule pièce"],
 ["<b>Microservices</b>", "Un <b>petit service indépendant</b> par fonction", "Un immeuble d'appartements"], ["<b>Distribuée</b>", "Plusieurs <b>serveurs distants</b> qui coopèrent via API / middleware", "Plusieurs entreprises qui s'échangent des courriers"]], [20, 46, 34])}
{KEY("Toute question d'architecture se ramène à 3 questions : COMMENT on découpe ? OÙ ça tourne ? COMMENT ça communique ?")}
""")

add("E2", E, "Architecture monolithique (exemple du prof)", f"""
{CLAIR("Une application <b>monolithique</b> regroupe <b>toutes les fonctions dans un seul projet</b>, compilé et installé d'un bloc sur un serveur. Simple au début, mais <b>une panne bloque tout le monde</b>.")}
{_monolithe()}
{H("Le raisonnement du cours")}
{OL(["Projet « gestion de stocks » : modules <b>Article</b>, <b>Entrée</b>, <b>Sortie</b> dans un même projet.", "Après le développement, installation <b>dans le serveur</b>.",
 "User1 travaille sur article, user2 sur entrée, user3 sur sortie.", "<b>Un problème chez user1</b> (bug dans Article) : user2 et user3 peuvent-ils travailler ? <b>Non</b>, l'application entière est touchée.",
 "On appelle le <b>responsable développement</b> : il corrige et <b>redéploie toute l'application</b>."])}
{T(["Avantages", "Inconvénients"], [
 ["Simple à développer, tester et déployer au début", "<b>Point de panne unique</b> : un bug bloque tous les utilisateurs"],
 ["Un seul projet, une seule base, appels directs (rapides)", "Toute modification = <b>recompiler et redéployer tout</b>"],
 ["Adapté aux petites applications et petites équipes", "Difficile à faire évoluer et à <b>faire monter en charge</b> partiellement"],
 ["", "Une seule technologie imposée ; code de plus en plus gros et couplé"]], [50, 50])}
{KEY("Phrase d'examen : « Dans un monolithe, les modules sont fortement couplés et déployés ensemble : la défaillance d'un module rend indisponible toute l'application. »")}
""")

add("E3", E, "Architecture microservices : gateway et Eureka", f"""
{CLAIR("On découpe le projet en <b>petits services indépendants</b> (un par fonction), chacun avec son port. Les utilisateurs passent par une <b>gateway</b> ; un annuaire, <b>Eureka</b>, sait où se trouve chaque service.")}
{_microservices()}
{T(["Élément du schéma", "Rôle"], [
 ["<b>Service</b> (Article, Entrée, Sortie)", "Programme autonome, déployé séparément, sur son propre port (8081, 8082, 8083)"],
 ["<b>Gateway</b> (passerelle, ex. sur Azure)", "<b>Point d'entrée unique</b> : reçoit toutes les requêtes et les <b>route</b> vers le bon service ; peut gérer sécurité, répartition de charge"],
 ["<b>Eureka</b> (Spring Cloud Netflix)", "<b>Annuaire</b> (service discovery) : chaque service s'y <b>enregistre</b> avec IP + port + nom ; la gateway lui demande l'adresse"],
 ["<b>BD</b>", "Dans le schéma du cours, une base partagée ; bonne pratique : <b>une base par service</b>"]], [32, 68])}
{T(["Avantages", "Inconvénients"], [
 ["Un service en panne n'arrête pas les autres (Sortie tombe, Article continue)", "Plus complexe : réseau, plusieurs déploiements, supervision"],
 ["Déploiement <b>indépendant</b> de chaque service", "Appels réseau plus lents que des appels directs"],
 ["Montée en charge ciblée (plusieurs copies d'un seul service)", "Cohérence des données entre services plus difficile"],
 ["Chaque équipe / technologie peut être différente", "Besoin d'outils : gateway, Eureka, conteneurs (services empaquetés)"]], [50, 50])}
{KEY("Gateway = la porte d'entrée (QUI reçoit la requête). Eureka = l'annuaire (OÙ est le service : IP + port).")}
""")

add("E4", E, "Architecture distribuée et middleware", f"""
{CLAIR("Une architecture <b>distribuée</b> répartit l'application sur <b>plusieurs serveurs distants</b>, souvent écrits dans des langages différents, qui se parlent par le <b>réseau</b> grâce à des <b>API ou un middleware</b>.")}
{_distribuee()}
<p class="sm">Exemple du cours : un paiement par <b>carte de crédit</b> sur le site HP (Java / Oracle) interroge la <b>banque centrale</b> (C++ / MySQL) en SOAP ou JSON, qui interroge la <b>banque du client</b> (J2EE / SQL Server) en REST.</p>
{T(["Moyen de communication", "Explication simple", "Format / remarque"], [
 ["<b>SOAP</b>", "Protocole de services web très <b>normé</b> (contrat WSDL)", "XML · sécurité, transactions (banques)"],
 ["<b>REST</b>", "Style d'API web sur <b>HTTP</b> : ressources + verbes GET, POST, PUT, DELETE", "JSON le plus souvent · léger, le plus utilisé"],
 ["<b>JSON</b>", "<b>Format</b> de données texte (clé : valeur), pas un protocole", "{\"code\": 12, \"prix\": 80}"],
 ["<b>RMI</b>", "Appel de méthode d'un objet Java <b>distant</b> (Remote Method Invocation)", "Java ↔ Java uniquement"],
 ["<b>RPC</b>", "Appel de procédure distante, comme une fonction locale (gRPC…)", "Rapide, binaire possible"]], [22, 50, 28])}
{KEY("Intérêt principal : l'INTEROPÉRABILITÉ. Java/Oracle, C++/MySQL et J2EE/SQL Server coopèrent sans partager ni langage ni base.")}
""")

add("E5", E, "Comparer et choisir une architecture", f"""
{CLAIR("Il n'y a pas de « meilleure » architecture : on choisit selon la <b>taille</b> du projet, l'<b>équipe</b>, la <b>charge</b> attendue et le besoin de <b>communiquer avec d'autres systèmes</b>.")}
{T(["Critère", "Monolithique", "Microservices", "Distribuée"], [
 ["Découpage", "1 bloc", "1 service par fonction", "Plusieurs systèmes distants"],
 ["Déploiement", "Tout ensemble", "Indépendant par service", "Chaque système à part"],
 ["Panne d'une partie", "Tout s'arrête", "Les autres continuent", "Dépend des échanges"],
 ["Communication", "Appels de méthodes internes", "REST / JSON via gateway", "SOAP, REST, RMI, RPC, middleware"],
 ["Montée en charge", "Copier tout", "Ciblée par service", "Par serveur"],
 ["Complexité", "Faible", "Élevée", "Élevée (réseau, sécurité)"],
 ["Exemple", "Petite gestion de stocks", "Gestion de stocks à 3 services, e-commerce", "Paiement carte entre banques"]], [18, 26, 28, 28])}
{H("Arbre de décision simple")}
{OL(["Petite appli, petite équipe, délai court → <b>monolithique</b>.", "Grosse appli, plusieurs équipes, charge variable par fonction → <b>microservices</b>.",
 "L'application doit échanger avec des systèmes d'<b>autres organisations</b> ou technologies → <b>distribuée</b> (API, middleware)."])}
{H("Lien avec les design patterns")}
{UL(["L'architecture organise les <b>gros blocs</b> ; les design patterns organisent les <b>classes</b> à l'intérieur d'un bloc.", "Exemple : dans le service Article, la connexion à la base est gérée par un <b>Singleton</b>."])}
{KEY("Microservices = cas particulier d'architecture distribuée (services séparés qui communiquent par le réseau).")}
""")

add("E6", E, "Design pattern : définition et familles", f"""
{CLAIR("Un <b>design pattern</b> (patron de conception) est une <b>solution éprouvée et réutilisable</b> à un problème de conception qui revient souvent. Ce n'est pas du code à copier, c'est un <b>modèle</b> de classes à adapter.")}
{T(["Élément d'un pattern", "Pour le Singleton"], [["<b>Nom</b>", "Singleton"], ["<b>Problème</b>", "Éviter de créer un objet (connexion) pour chaque utilisateur"],
 ["<b>Analogie</b>", "Le président d'un pays : un seul à la fois, tout le monde s'adresse au même"], ["<b>Solution</b>", "Constructeur privé + instance static + getInstance()"], ["<b>Conséquences</b>", "Une seule instance, accès global ; attention au multithread et aux tests"]], [30, 70])}
{H("Les 3 familles du « Gang of Four » (GoF, 1994, 23 patterns)")}
{T(["Famille", "Rôle", "Exemples"], [["<b>Création</b>", "Comment <b>créer</b> les objets", "<b>Singleton</b>, Factory Method, Abstract Factory, Builder, Prototype"],
 ["<b>Structure</b>", "Comment <b>assembler</b> classes et objets", "Adapter, Facade, Decorator, Composite, Proxy"],
 ["<b>Comportement</b>", "Comment les objets <b>communiquent</b> et se répartissent les responsabilités", "Observer, Strategy, Command, Iterator, State"]], [18, 34, 48])}
{H("Pourquoi les utiliser ?")}
{UL(["Gagner du temps : ne pas réinventer une solution connue.", "Un <b>vocabulaire commun</b> entre développeurs (« ici, un Singleton »).", "Code plus <b>maintenable</b>, plus facile à faire évoluer."])}
{KEY("Le Singleton est un pattern de CRÉATION. À l'examen, toujours dire sa famille.")}
""")

add("E7", E, "Le Singleton : problème, solution, UML", f"""
{CLAIR("Sans Singleton, chaque utilisateur qui se connecte crée <b>son propre objet connexion</b> en mémoire (o1 pour u1, o2 pour u2… on pour un). Avec le Singleton, la classe garantit qu'il n'existe <b>qu'une seule instance</b>, partagée par tous.")}
{T(["Sans Singleton (schéma du cours)", "Avec Singleton"], [["u1 → o1, u2 → o2, …, un → on : <b>n objets</b> en mémoire", "u1, u2, …, un → <b>le même objet</b>"],
 ["Mémoire gaspillée, n connexions à la base", "1 objet, 1 connexion, accès contrôlé"]], [50, 50])}
{_uml_singleton()}
{T(["Notation UML", "Signification"], [["<b>−</b> / <b>+</b>", "privé / public"], ["<u>souligné</u>", "membre <b>static</b> (de classe)"], ["flèche pointillée « utilise »", "dépendance : le client appelle getInstance()"],
 ["flèche vers elle-même", "la classe contient une référence à sa propre instance (association réflexive)"]], [34, 66])}
{KEY("Définition à réciter : le Singleton garantit qu'une classe n'a QU'UNE SEULE INSTANCE et fournit un POINT D'ACCÈS GLOBAL à cette instance.")}
""")

J_SING = """public class Singleton {
    private static Singleton objSing = null;   // (1) l'unique instance, static

    private Singleton() { }                    // (2) personne ne peut faire new

    public static Singleton getInstance() {    // (3) point d'accès unique
        if (objSing == null) {                 // (4) 1er appel seulement
            System.out.println("la premiere etape de creation objet");
            objSing = new Singleton();
        } else {
            System.out.println("objet deja creer");
        }
        return objSing;
    }
}

public class Prog {
    public static void main(String[] arg) {
        Singleton s1 = Singleton.getInstance();
        Singleton s2 = Singleton.getInstance();
        System.out.println(s1 == s2);          // true : même objet
    }
}"""

add("E8", E, "Le code du Singleton commenté et sa trace", f"""
{CLAIR("On ne fait jamais <b>new Singleton()</b> : on appelle <b>Singleton.getInstance()</b>. Le 1er appel crée l'objet ; les suivants renvoient <b>le même</b>.")}
{CODE(J_SING)}
{H("Trace d'exécution (ce que le prof peut demander)")}
{T(["Instruction", "objSing avant", "Affichage", "objSing après"], [
 ["s1 = getInstance()", "null", "la premiere etape de creation objet", "objet n°1"],
 ["s2 = getInstance()", "objet n°1", "objet deja creer", "objet n°1"],
 ["println(s1 == s2)", "—", "true", "—"]], [28, 18, 36, 18], cls="t ct")}
{H("Pourquoi chaque mot-clé ?")}
{T(["Mot-clé", "Si on l'oublie…"], [["<b>private</b> (constructeur)", "Le client peut faire new Singleton() → plusieurs instances"],
 ["<b>static</b> (attribut)", "Chaque objet aurait son attribut → impossible de mémoriser l'instance unique"],
 ["<b>static</b> (getInstance)", "Il faudrait déjà un objet pour l'appeler → cercle vicieux"], ["<b>if (== null)</b>", "Un nouvel objet à chaque appel → ce n'est plus un Singleton"]], [30, 70])}
""")

J_SAFE = """// Version 1 : synchronized (simple, sûre)
public static synchronized Singleton getInstance() {
    if (instance == null) instance = new Singleton();
    return instance;
}

// Version 2 : création au chargement (eager)
private static final Singleton INSTANCE = new Singleton();
public static Singleton getInstance() { return INSTANCE; }

// Version 3 : classe interne (holder, paresseuse et sûre)
private static class Holder { static final Singleton INSTANCE = new Singleton(); }
public static Singleton getInstance() { return Holder.INSTANCE; }

// Version 4 : enum (recommandée par J. Bloch)
public enum Config { INSTANCE; public void afficher() { } }"""

add("E9", E, "Singleton : pièges, multithread, quand l'utiliser", f"""
{CLAIR("Le Singleton simple du cours marche avec un seul utilisateur à la fois. Avec <b>plusieurs threads</b> (exécutions en parallèle) en même temps, deux objets peuvent être créés : il faut protéger getInstance().")}
{H("Le problème multithread")}
<div class="calc">Thread A : test instance == null → vrai … (pause)<br>Thread B : test instance == null → vrai → crée l'objet n°1<br>Thread A : reprend → crée l'objet n°2   ⇒ DEUX instances</div>
{CODE(J_SAFE)}
{T(["Piège", "Explication"], [
 ["Paramètres de getInstance ignorés", "getInstance(200,\"koko\",\"maroc\") renvoie l'objet déjà créé avec 100, toto, usa"],
 ["Pas de constructeur privé", "Rien n'empêche new Singleton() (cas de la correction Oracle)"],
 ["État global", "Tout le programme dépend du même objet : couplage, tests unitaires difficiles"],
 ["Réflexion / sérialisation", "Peuvent recréer un objet ; l'enum protège contre les deux"]], [32, 68])}
{T(["Quand l'utiliser", "Quand l'éviter"], [["Connexion ou pool de connexions à la base", "Objet métier avec des données différentes (Etudiant réel : il y en a plusieurs !)"],
 ["Journal (logger), configuration, cache, gestionnaire d'impression", "Quand on veut pouvoir remplacer l'objet dans les tests"]], [50, 50])}
{KEY("À l'examen, ajouter « synchronized » à getInstance() et le justifier (accès concurrents) vaut souvent un point bonus.")}
""")

# =================================================================== T exercices du cours
T_ = "T · Exercices du cours corrigés"

J_ETU = """public class Etudiant {
    private static Etudiant etd = null;
    private int mat;
    private String nom;
    private String adr;

    private Etudiant(int m, String n, String a) {
        mat = m; nom = n; adr = a;
    }

    public static Etudiant getInstance(int m, String n, String a) {
        if (etd == null) {
            System.out.println("creation objet");
            etd = new Etudiant(m, n, a);
        } else {
            System.out.println("objet deja creer");
        }
        return etd;
    }

    public void afficher() {
        System.out.println("Matricule est :" + mat);
        System.out.println("Nom est :" + nom);
        System.out.println("Adresse est :" + adr);
    }
}

public class Prog {
    public static void main(String[] arg) {
        Etudiant e1 = Etudiant.getInstance(100, "toto", "usa");
        e1.afficher();
        Etudiant e2 = Etudiant.getInstance(200, "koko", "maroc");
        e2.afficher();
    }
}"""

add("T1", T_, "Exercice 1 — Singleton « Etudiant » (mat, nom, adr, afficher)", f"""
{Q("Énoncé", "Écrire un programme en utilisant le design pattern Singleton d'une classe Etudiant. Attributs : mat, nom, adr. Méthode : afficher().")}
{_uml_singleton("Etudiant", ("_- etd : Etudiant", "- mat : int", "- nom : String", "- adr : String"), ("- Etudiant(int, String, String)", "_+ getInstance(int, String, String) : Etudiant", "+ afficher() : void"))}
{CODE(J_ETU)}
<p class="sm">Suite : affichage exact et trace pas à pas → {REF("T1B", "exercice 1 (suite)")}</p>
""")

add("T1B", T_, "Exercice 1 — affichage et trace (suite)", f"""
{H("Affichage du programme (8 lignes, dans l'ordre)")}
{T(["e1 = getInstance(100, \"toto\", \"usa\") ; e1.afficher()", "e2 = getInstance(200, \"koko\", \"maroc\") ; e2.afficher()"],
   [['<div class="calc" style="margin:0">creation objet<br>Matricule est :100<br>Nom est :toto<br>Adresse est :usa</div>',
     '<div class="calc" style="margin:0">objet deja creer<br>Matricule est :100<br>Nom est :toto<br>Adresse est :usa</div>']], [50, 50])}
{KEY("e2 = e1 (même objet) : les paramètres 200, koko, maroc sont IGNORÉS.")}
{CALC([("État initial", "etd = null (aucun Etudiant en mémoire)"),
       ("e1 = getInstance(100, …)", "etd == null → VRAI → affiche « creation objet » → new Etudiant(100, toto, usa) → etd = @A"),
       ("e1.afficher()", "affiche Matricule 100, Nom toto, Adresse usa"),
       ("e2 = getInstance(200, …)", "etd == null → FAUX → affiche « objet deja creer » → renvoie @A (200, koko, maroc non utilisés)"),
       ("e2.afficher()", "e2 = @A → affiche encore 100, toto, usa"),
       ("Bilan", "2 appels · 1 seul new · e1 == e2")], "Trace pas à pas (méthode E10)")}
{H("Points notés à vérifier sur ta copie")}
{UL(["UML : <u>etd</u> et <u>getInstance</u> soulignés (static) ; constructeur en <b>−</b> (privé).", "Code : les 4 éléments de la recette (A2) + afficher().",
     "Client : jamais de <b>new Etudiant</b> ; 2 appels à getInstance()."])}
""")

J_ORA_PROF = """import java.sql.*;
public class connexion {
    public static Connection con = null;
    public void conn() {
        try {
            Class.forName("oracle.jdbc.OracleDriver");
            con = DriverManager.getConnection(
                "jdbc:oracle:thin:@localhost:1521:xe", "system", "****");
        } catch (ClassNotFoundException e1) { System.out.println("err pilote"); }
          catch (SQLException e2) { System.out.println("err de connexion"); }
    }
}
public class Singleton {
    private static Singleton sing = null;
    public static Singleton getInstance() {
        if (sing == null) {
            System.out.println("creation objet"); sing = new Singleton();
        } else { System.out.println("objet deja creer"); }
        return sing;
    }
    public void getConnection() { connexion c = new connexion(); c.conn(); }
}
public class progconn {
    public static void main(String[] arg) {
        Singleton s1 = Singleton.getInstance();  s1.getConnection();
        Singleton s2 = Singleton.getInstance();  s2.getConnection();
    }
}"""

add("T2", T_, "Exercice 2 — Singleton de connexion Oracle : correction du cours", f"""
{Q("Énoncé", "Écrire un programme en utilisant le DP Singleton pour se connecter à une base Oracle. TAF : schéma UML · le code.")}
{_uml_singleton("Singleton", ("_- sing : Singleton",), ("_+ getInstance() : Singleton", "+ getConnection() : void"),
   extra=lambda x, w, yb: _cls(x + w / 2 - 80, yb + 26, 160, "connexion", ["_+ con : Connection"], ["+ conn() : void"]) + _ar(f"M{x + w / 2},{yb} L{x + w / 2},{yb + 24}", "crée et appelle", x + w / 2 - 8, yb + 17, "end"))}
{H("Code de la correction (3 classes)")}
{CODE(J_ORA_PROF)}
{H("Affichage (si le pilote et la base sont disponibles)")}
<div class="calc">creation objet<br>objet deja creer        (sinon « err pilote » ou « err de connexion » après chaque ligne)</div>
""")

J_ORA_OK = """import java.sql.*;
public class ConnexionBD {
    private static ConnexionBD instance = null;
    private Connection con;

    private ConnexionBD() {                         // connexion ouverte UNE fois
        try {
            Class.forName("oracle.jdbc.OracleDriver");
            con = DriverManager.getConnection(
                "jdbc:oracle:thin:@localhost:1521:xe", "system",
                System.getenv("DB_PWD"));
        } catch (ClassNotFoundException e) { System.out.println("err pilote"); }
          catch (SQLException e) { System.out.println("err de connexion"); }
    }
    public static synchronized ConnexionBD getInstance() {
        if (instance == null) instance = new ConnexionBD();
        return instance;
    }
    public Connection getConnection() { return con; }
}
// Client
Connection c1 = ConnexionBD.getInstance().getConnection();
Connection c2 = ConnexionBD.getInstance().getConnection();   // c1 == c2"""

add("T3", T_, "Exercice 2 — améliorer la correction (points bonus)", f"""
{CLAIR("La correction du cours garantit <b>un seul objet Singleton</b>, mais <b>pas une seule connexion</b> : chaque appel à getConnection() crée un nouvel objet connexion et rouvre la base. Savoir l'expliquer montre qu'on a compris le pattern.")}
{T(["Remarque", "Conséquence", "Amélioration"], [
 ["getConnection() fait new connexion() puis conn() à chaque appel", "s1 et s2 ouvrent <b>2 connexions</b> ; la 1re n'est jamais fermée (fuite)", "Ouvrir la connexion <b>une fois</b>, dans le constructeur privé"],
 ["Pas de constructeur privé dans Singleton", "new Singleton() reste possible", "Ajouter private Singleton() / private ConnexionBD()"],
 ["getInstance() non protégé", "2 threads peuvent créer 2 instances", "synchronized ou holder"],
 ["Mot de passe écrit dans le code", "Risque de sécurité", "Variable d'environnement ou fichier de configuration"],
 ["Attribut public static con", "N'importe qui peut le modifier", "private + méthode getConnection()"]], [34, 34, 32], cls="t ct")}
{CODE(J_ORA_OK)}
{KEY("Formulation conseillée en copie : « Pour respecter l'esprit du Singleton, c'est la CONNEXION elle-même qui doit être unique : on l'ouvre une seule fois dans le constructeur privé. »")}
""")

# =================================================================== G TP générés
G = "G · TP générés à partir du cours (corrigés)"

J_LOG = """import java.util.*;
public class Journal {
    private static Journal instance;
    private final List<String> lignes = new ArrayList<>();

    private Journal() { }

    public static synchronized Journal getInstance() {
        if (instance == null) instance = new Journal();
        return instance;
    }
    public void log(String msg) {
        lignes.add("[" + (lignes.size() + 1) + "] " + msg);
    }
    public void afficher()      { for (String l : lignes) System.out.println(l); }
}
public class Prog {
    public static void main(String[] a) {
        Journal.getInstance().log("Connexion de u1");
        Journal j = Journal.getInstance();
        j.log("Sortie de stock : article 12");
        j.afficher();
        System.out.println(j == Journal.getInstance());
    }
}"""

add("G1", G, "TP 1 — Singleton « Journal » (logger)", f"""
{BOX("Énoncé", "L'application de gestion de stocks doit écrire tous ses événements dans <b>un seul journal</b> partagé par tous les modules (Article, Entrée, Sortie)."
   + OL(["Justifier le choix du Singleton.", "Schéma UML.", "Code de Journal (log(msg), afficher()) thread-safe (sûr avec plusieurs threads).", "Programme de test et affichage."]), "g")}
{Q("1", "Justification")}
{REP("Un journal unique, accessible de partout : Journal.getInstance().", "Si chaque module créait son journal, les messages seraient <b>dispersés</b> dans plusieurs objets. Le Singleton garde l'ordre chronologique.")}
{Q("2", "UML")}
{_uml_singleton("Journal", ("_- instance : Journal", "- lignes : List&lt;String&gt;"), ("- Journal()", "_+ getInstance() : Journal", "+ log(String) : void", "+ afficher() : void"))}
{Q("3-4", "Code et affichage")}
{CODE(J_LOG)}
<div class="calc">[1] Connexion de u1<br>[2] Sortie de stock : article 12<br>true</div>
""")

J_TICKET = """public class GenerateurTicket {
    private static GenerateurTicket instance;
    private int compteur = 0;

    private GenerateurTicket() { }

    public static synchronized GenerateurTicket getInstance() {
        if (instance == null) instance = new GenerateurTicket();
        return instance;
    }
    public synchronized int suivant() { return ++compteur; }
}
public class Guichet {
    private final String nom;
    public Guichet(String nom) { this.nom = nom; }
    public void servir() {
        int t = GenerateurTicket.getInstance().suivant();
        System.out.println(nom + " : ticket " + t);
    }
}
public class Prog {
    public static void main(String[] a) {
        Guichet g1 = new Guichet("Guichet 1"), g2 = new Guichet("Guichet 2");
        g1.servir(); g1.servir(); g2.servir(); g1.servir();
    }
}"""

add("G2", G, "TP 2 — Singleton « GenerateurTicket » (compteur partagé)", f"""
{BOX("Énoncé", "Une agence a plusieurs guichets. Chaque client reçoit un <b>numéro de ticket unique</b>."
   + OL(["Que se passe-t-il si chaque guichet crée son propre générateur ?", "Écrire GenerateurTicket en Singleton avec suivant().", "Donner l'affichage du programme.", "Pourquoi suivant() est-elle synchronized ?"]), "g")}
{Q("1", "Sans Singleton")}
{REP("Des tickets en double.", "Chaque guichet a son propre compteur : Guichet 1 donne 1, 2… et Guichet 2 donne aussi 1, 2. Le compteur doit être <b>unique et partagé</b>.")}
{Q("2", "Code")}
{CODE(J_TICKET)}
{Q("3", "Affichage")}
<div class="calc">Guichet 1 : ticket 1<br>Guichet 1 : ticket 2<br>Guichet 2 : ticket 3<br>Guichet 1 : ticket 4</div>
{Q("4", "synchronized")}
{REP("Pour que deux guichets ne donnent jamais le même ticket.", "++compteur se fait en 3 étapes (lire, ajouter, écrire) : deux guichets simultanés pourraient lire la même valeur. synchronized impose un accès un par un. getInstance() est aussi protégée pour ne créer qu'un générateur.")}
""")

J_CONF = """import java.util.*;
public class Configuration {
    private final Map<String, String> valeurs = new HashMap<>();

    private Configuration() {                       // lecture une seule fois
        System.out.println("Lecture du fichier de configuration");
        valeurs.put("db.url", "jdbc:oracle:thin:@localhost:1521:xe");
        valeurs.put("tva", "20");
    }
    private static class Holder {                   // thread-safe sans synchronized
        static final Configuration INSTANCE = new Configuration();
    }
    public static Configuration getInstance() { return Holder.INSTANCE; }

    public String get(String cle) { return valeurs.get(cle); }
}
public class Prog {
    public static void main(String[] a) {
        System.out.println("Démarrage");
        double prix = 100 * (1
            + Integer.parseInt(Configuration.getInstance().get("tva")) / 100.0);
        System.out.println("Prix TTC : " + prix);
        System.out.println(Configuration.getInstance().get("db.url"));
    }
}"""

add("G3", G, "TP 3 — Singleton « Configuration » (version holder)", f"""
{BOX("Énoncé", "Les paramètres (URL de la base, taux de TVA) sont lus dans un fichier. La lecture est coûteuse et doit se faire <b>une seule fois</b>, au premier besoin."
   + OL(["Écrire Configuration avec l'idiome « holder » (classe interne qui garde l'instance).", "Donner l'affichage.", "Comparer avec la version synchronized."]), "g")}
{Q("1", "Code")}
{CODE(J_CONF)}
{Q("2", "Affichage")}
<div class="calc">Démarrage<br>Lecture du fichier de configuration     ← au 1er getInstance(), pas avant (paresseux)<br>Prix TTC : 120.0<br>jdbc:oracle:thin:@localhost:1521:xe        ← pas de 2e lecture</div>
{Q("3", "Holder ou synchronized ?")}
{T(["", "synchronized getInstance()", "Holder (classe interne)"], [["Thread-safe", "Oui", "Oui (la JVM charge la classe une seule fois)"], ["Coût", "Verrou à <b>chaque</b> appel", "Aucun verrou"],
 ["Création", "Paresseuse", "Paresseuse (au 1er appel)"], ["Lisibilité", "Très simple", "Un peu plus avancé"]], [20, 40, 40])}
""")

J_MULTI = """import java.util.*;
public class ConnexionBase {
    private static final Map<String, ConnexionBase> instances = new HashMap<>();
    private final String nomBase;

    private ConnexionBase(String nomBase) {
        this.nomBase = nomBase;
        System.out.println("Ouverture de " + nomBase);
    }
    public static synchronized ConnexionBase getInstance(String nomBase) {
        return instances.computeIfAbsent(nomBase, ConnexionBase::new);
    }
}
// Client
ConnexionBase a = ConnexionBase.getInstance("STOCK");
ConnexionBase b = ConnexionBase.getInstance("RH");
ConnexionBase c = ConnexionBase.getInstance("STOCK");
System.out.println((a == c) + " " + (a == b));"""

add("G4", G, "TP 4 — trouver les erreurs + variante « Multiton »", f"""
{BOX("Énoncé A", "Pour chaque code, dire pourquoi ce n'est <b>pas</b> un Singleton correct et corriger.", "g")}
{T(["Code", "Erreur", "Correction"], [
 ["public Etudiant() { } + getInstance()", "Constructeur <b>public</b> : new Etudiant() possible", "private Etudiant()"],
 ["private Etudiant etd; (sans static)", "Attribut d'<b>instance</b> : inaccessible depuis une méthode static", "private static Etudiant etd"],
 ["public Etudiant getInstance() (sans static)", "Il faut déjà un objet pour l'appeler", "public static Etudiant getInstance()"],
 ["return new Etudiant(); (sans if)", "Nouvel objet à <b>chaque</b> appel", "if (etd == null) etd = new …; return etd;"],
 ["if (etd == null) etd = new …; (sans synchronized, serveur web)", "2 requêtes simultanées → 2 objets", "synchronized ou holder"]], [36, 36, 28], cls="t ct")}
{BOX("Énoncé B", "L'entreprise a deux bases, STOCK et RH. On veut <b>une seule connexion par base</b> (pas une seule au total). Proposer une adaptation du Singleton et donner l'affichage.", "g")}
{CODE(J_MULTI)}
<div class="calc">Ouverture de STOCK<br>Ouverture de RH<br>true false      ← une instance PAR CLÉ (variante appelée « Multiton »)</div>
""")

add("G5", G, "TP 5 — Étude de cas : du monolithe aux microservices", f"""
{BOX("Énoncé", "L'application de gestion de stocks du cours (Article, Entrée, Sortie, une BD, un serveur) a maintenant 300 utilisateurs ; chaque bug bloque tout le monde et chaque correction impose de tout redéployer."
   + OL(["Identifier l'architecture et ses 3 problèmes.", "Proposer une architecture microservices : services, ports, gateway, Eureka, bases.", "Décrire le parcours de la requête de u2.",
         "Que se passe-t-il si le service Sortie tombe ?", "Citer 2 inconvénients du nouveau choix."]), "g")}
{Q("1", "Diagnostic")}
{REP("Architecture monolithique.", "3 problèmes : (a) point de panne unique · (b) redéploiement complet à chaque correction · (c) montée en charge globale seulement (impossible de renforcer seulement « Sortie »).")}
{Q("2", "Architecture proposée")}
{T(["Composant", "Choix", "Rôle"], [["Gateway", "Port 8080 (ex. Spring Cloud Gateway, Azure)", "Point d'entrée unique, routage /article, /entree, /sortie"],
 ["Eureka", "Port 8761", "Annuaire : chaque service s'enregistre (IP + port + nom)"], ["Service Article", "Port 8081 + BD articles", "CRUD des articles"],
 ["Service Entrée", "Port 8082 + BD entrées", "Réceptions, augmente le stock"], ["Service Sortie", "Port 8083 + BD sorties", "Livraisons, diminue le stock"],
 ["Communication", "REST / JSON", "Entrée et Sortie appellent Article pour mettre à jour la quantité"]], [22, 36, 42], cls="t ct")}
{Q("3", "Parcours de la requête de u2 (nouvelle entrée)")}
{OL(["u2 envoie POST /entree à la <b>gateway</b>.", "La gateway demande à <b>Eureka</b> l'adresse du service « entree » → IP:8082.", "Elle transmet la requête au <b>service Entrée</b>, qui enregistre dans sa base.",
 "Entrée appelle le service Article (REST) pour augmenter la quantité.", "La réponse revient à u2 par la gateway."])}
{Q("4", "Le service Sortie tombe")}
{REP("Les autres services continuent.", "u1 (articles) et u2 (entrées) <b>continuent</b> ; seules les sorties sont indisponibles ; on redéploie uniquement Sortie.")}
{Q("5", "Inconvénients")}
{REP("Complexité et latence réseau.", "<b>Complexité</b> (plusieurs déploiements, supervision), <b>latence réseau</b> (délai des appels), cohérence des données entre bases.")}
""")

add("G6", G, "TP 6 — Étude de cas : architecture distribuée de paiement", f"""
{BOX("Énoncé", "Une librairie en ligne (Java / PostgreSQL) veut accepter le paiement par carte. Elle doit interroger un <b>centre monétique</b> (C# / SQL Server) qui interroge la <b>banque du client</b> (COBOL / DB2)."
   + OL(["Quel type d'architecture ?", "Schéma avec les protocoles.", "Justifier SOAP ou REST pour chaque lien.", "Où placer un Singleton côté librairie ?", "2 risques et parades."]), "g")}
{Q("1", "Type")}
{REP("Architecture distribuée.", "Plusieurs serveurs distants, de technologies différentes, qui coopèrent via des API / un middleware (comme l'exemple de la carte de crédit du cours).")}
{Q("2-3", "Schéma et protocoles")}
<div class="calc">Librairie (Java / PostgreSQL) ──REST + JSON (HTTPS)──► Centre monétique (C# / SQL Server) ──SOAP (XML)──► Banque (COBOL / DB2)</div>
{T(["Lien", "Choix", "Justification"], [["Librairie → centre monétique", "<b>REST / JSON</b>", "Léger, simple à intégrer en Java, standard du web"],
 ["Centre monétique → banque", "<b>SOAP</b>", "Contrat strict (WSDL), sécurité et transactions, très utilisé par les banques et systèmes anciens"],
 ["Si les deux côtés étaient en Java", "<b>RMI</b> possible", "Appel de méthodes d'objets Java distants"]], [32, 18, 50], cls="t ct")}
{Q("4", "Singleton côté librairie")}
{REP("Un ClientPaiement Singleton (ou un Journal des transactions).", "Il garde la configuration (URL, clé API) et la connexion HTTP vers le centre monétique : créée une fois, partagée par toutes les commandes.")}
{Q("5", "Risques et parades")}
{T(["Risque", "Parade"], [["Réseau lent ou coupé", "Délai maximal (timeout), nouvel essai limité, message clair au client"],
 ["Double débit si la requête est renvoyée", "Identifiant unique de paiement (idempotence) vérifié par le centre monétique"],
 ["Interception des données de carte", "HTTPS / TLS, jamais stocker le numéro complet"]], [36, 64], cls="t ct")}
""")

# =================================================================== S patterns expliqués
SP = "S · Les patterns expliqués un par un (complément)"


def FICHE(fam, defn, analog, prob, sol, part=None, name="Fiche du pattern"):
    """Fiche fixe de chaque pattern : famille · intention · analogie · problème · solution · participants."""
    rows = [("Famille", fam), ("Intention", defn), ("Analogie", analog), ("Problème", prob), ("Solution", sol)]
    return PR(name, rows + ([("Participants", part)] if part else []))


def QUAND(oui, non):
    return T(["Quand l'utiliser", "Pièges / quand l'éviter"], [[UL(oui), UL(non)]], [50, 50])


def _itf(x, y, w, name, meths):
    return _cls(x, y, w, "«interface» " + name, [], meths)


def _real(x1, y1, x2, y2):
    return f'<path d="M{x1},{y1} L{x2},{y2}" fill="none" stroke="#000" stroke-width="1.2" stroke-dasharray="4 3" marker-end="url(#tri)"/>'


def _assoc(x1, y1, x2, y2, label="", dash=False):
    return _ar(f"M{x1},{y1} L{x2},{y2}", label, (x1 + x2) / 2, min(y1, y2) - 4, dash=dash)


add("S1", SP, "Comment expliquer un pattern · pattern ou pas pattern ?", f"""
<p class="sm">Le support « Dpattern1 » ne contient que le Singleton. Cette partie sert si le prof a présenté d'autres patterns en séance, et pour bien <b>définir</b> les notions.</p>
{CLAIR("Pour expliquer <b>n'importe quel</b> pattern à l'examen, on répond toujours aux mêmes 8 rubriques. Un pattern se reconnaît à son <b>intention</b> : le problème qu'il résout.")}
{H("Fiche type d'un pattern (gabarit de réponse)")}
{T(["N°", "Rubrique", "Question à se poser", "Exemple : Singleton"], [
 ["1", "Nom et <b>famille</b>", "Création, structure ou comportement ?", "Singleton · création"],
 ["2", "<b>Intention</b>", "Que fait-il, en une phrase ?", "Une seule instance + accès global"],
 ["3", "<b>Problème</b>", "Que se passe-t-il sans lui ?", "Un objet connexion par utilisateur"],
 ["4", "<b>Solution</b>", "Quelle idée de classes ?", "Constructeur privé, instance static, getInstance()"],
 ["5", "<b>Participants</b>", "Quelles classes / interfaces et leur rôle ?", "Singleton, Client"],
 ["6", "<b>UML</b>", "Le schéma", "Voir E7"], ["7", "<b>Code</b>", "Un exemple court", "Voir E8"],
 ["8", "<b>Conséquences</b>", "Avantages, inconvénients, exemple réel", "Mémoire économisée ; multithread à gérer"]], [6, 18, 38, 38], cls="t ct")}
{H("Ne pas confondre")}
{T(["Terme", "Définition", "Exemple"], [
 ["<b>Design pattern</b>", "Solution <b>générale</b> et réutilisable à un problème de <b>conception</b> de classes", "Singleton, Observer"],
 ["<b>Algorithme</b>", "Suite d'étapes précises pour calculer un résultat", "Tri rapide"],
 ["<b>Pattern d'architecture</b>", "Organisation des <b>gros blocs</b> d'un système", "MVC, microservices, couches"],
 ["<b>Framework</b>", "Logiciel réutilisable qui fournit du code et impose une structure (il utilise des patterns)", "Spring, Angular"],
 ["<b>Idiome</b>", "Astuce propre à un <b>langage</b>", "Holder en Java"],
 ["<b>Anti-pattern</b>", "Solution fréquente mais <b>mauvaise</b>", "« God class » qui fait tout ; abus du Singleton"]], [22, 50, 28], cls="t ct")}
{KEY("Un pattern n'est pas du code à copier : c'est une IDÉE de conception, qu'on adapte au problème.")}
""")

add("S2", SP, "Carte des 23 patterns GoF : intention et analogie", f"""
{T(["Famille", "Pattern", "Intention (une phrase)", "Analogie"], [
 ["<b>Création</b>", "<b>Singleton</b>", "Une seule instance, accès global", "Le président d'un pays"],
 ["", "<b>Factory Method</b>", "Une méthode crée l'objet ; les sous-classes choisissent lequel", "Commander « une boisson », le comptoir choisit"],
 ["", "<b>Abstract Factory</b>", "Créer des <b>familles</b> d'objets cohérents", "Meubles « style moderne » ou « style ancien »"],
 ["", "<b>Builder</b>", "Construire un objet complexe <b>étape par étape</b>", "Composer son burger"],
 ["", "<b>Prototype</b>", "Créer en <b>copiant</b> un objet existant", "Photocopier un formulaire rempli"],
 ["<b>Structure</b>", "<b>Adapter</b>", "Rendre compatible une interface incompatible", "Adaptateur de prise électrique"],
 ["", "<b>Bridge</b>", "Séparer une abstraction de son implémentation", "Télécommande / téléviseurs de marques différentes"],
 ["", "<b>Composite</b>", "Traiter pareil un élément et un groupe (arbre)", "Dossier qui contient fichiers et dossiers"],
 ["", "<b>Decorator</b>", "Ajouter des fonctions <b>dynamiquement</b> en enveloppant", "Café + lait + sucre"],
 ["", "<b>Facade</b>", "Interface <b>simple</b> devant un système complexe", "L'accueil d'un hôtel"],
 ["", "<b>Flyweight</b>", "Partager les objets identiques pour économiser la mémoire", "Lettres d'un texte partagées"],
 ["", "<b>Proxy</b>", "Un remplaçant contrôle l'accès à l'objet réel", "Une secrétaire filtre les appels"],
 ["<b>Comportement</b>", "<b>Observer</b>", "Prévenir automatiquement les abonnés d'un changement", "Abonnement à une chaîne YouTube"],
 ["", "<b>Strategy</b>", "Algorithmes <b>interchangeables</b> derrière une interface", "Choisir voiture, bus ou vélo pour un trajet"],
 ["", "<b>Command</b>", "Transformer une demande en <b>objet</b> (annuler, file)", "Bon de commande au restaurant"],
 ["", "<b>State</b>", "Le comportement change avec l'<b>état</b> interne", "Feu tricolore"],
 ["", "<b>Template Method</b>", "Squelette fixe, certaines étapes redéfinies", "Recette de base, garniture au choix"],
 ["", "<b>Iterator</b>", "Parcourir une collection sans connaître sa structure", "Télécommande « chaîne suivante »"],
 ["", "<b>Chain of Resp.</b>", "Passer la demande de maillon en maillon", "Réclamation : guichet → chef → directeur"],
 ["", "<b>Mediator</b>", "Un objet central gère les échanges", "Tour de contrôle d'un aéroport"],
 ["", "<b>Memento</b>", "Sauvegarder / restaurer un état", "Point de sauvegarde d'un jeu"],
 ["", "<b>Visitor</b>", "Ajouter une opération sans modifier les classes", "Contrôleur fiscal qui visite des entreprises"],
 ["", "<b>Interpreter</b>", "Évaluer les phrases d'un petit langage", "Calculatrice qui lit « 2 + 3 »"]], [14, 18, 38, 30], cls="t ct")}
{KEY("Les plus demandés après le Singleton : Factory, Observer, Strategy, Adapter, Facade, Decorator (fiches S3 à S8).")}
""")

J_FACT2 = """interface Notification { void envoyer(String msg); }                 // PRODUIT
class EmailNotification implements Notification {  // PRODUITS CONCRETS
    public void envoyer(String msg) { System.out.println("Email : " + msg); }
}
class SmsNotification implements Notification {
    public void envoyer(String msg) { System.out.println("SMS : " + msg); }
}
class NotificationFactory {                                           // FABRIQUE
    public static Notification creer(String type) {
        switch (type) {
            case "EMAIL": return new EmailNotification();
            case "SMS":   return new SmsNotification();
            default: throw new IllegalArgumentException("type inconnu : " + type);
        }
    }
}
// CLIENT : ne connaît que l'interface et la fabrique
Notification n = NotificationFactory.creer("SMS");
n.envoyer("Stock faible");  // SMS : Stock faible"""


def _uml_factory():
    b = _cls(2, 44, 64, "Client", [], ["+ main()"])
    b += _cls(92, 38, 162, "NotificationFactory", [], ["_+ creer(type) : Notification"])
    b += _itf(316, 6, 200, "Notification", ["+ envoyer(msg) : void"])
    b += _cls(290, 90, 112, "EmailNotification", [], ["+ envoyer(msg)"]) + _cls(408, 90, 110, "SmsNotification", [], ["+ envoyer(msg)"])
    b += _assoc(66, 62, 90, 62, "", True) + _assoc(254, 56, 314, 32, "crée", True)
    b += _real(346, 90, 386, 58) + _real(463, 90, 446, 58)
    return _svg(520, 144, b)


add("S3", SP, "Factory (fabrique) — créer sans connaître la classe concrète", f"""
{CLAIR("Au lieu d'écrire <b>new EmailNotification()</b> partout, on demande à une <b>fabrique</b> : « donne-moi une notification de type SMS ». Le client ne connaît que l'<b>interface</b> ; ajouter un type ne touche qu'à la fabrique.")}
{FICHE("Création", "Le pattern Factory confie la <b>création des objets</b> à une méthode ou une classe dédiée, qui choisit la classe concrète à instancier selon un paramètre.",
 "Au restaurant, on commande « un menu » ; c'est la cuisine qui sait comment le préparer.",
 "Des new de classes concrètes partout : ajouter un type oblige à modifier tout le code client.", "Une méthode creer(type) qui renvoie un objet de l'interface commune.",
 "<b>Produit</b> : interface Notification · <b>Produits concrets</b> : EmailNotification, SmsNotification · <b>Fabrique</b> : NotificationFactory.creer · <b>Client</b> : utilise l'objet sans faire new.", "Fiche · Factory (fabrique)")}
{_uml_factory()}
{CODE(J_FACT2)}
{QUAND(["Le type exact n'est connu qu'à l'exécution (choix de l'utilisateur, fichier de configuration)", "On veut centraliser la création"],
 ["Simple Factory (switch) : ajouter un type modifie la fabrique", "Factory <b>Method</b> (GoF) : une méthode abstraite redéfinie par chaque sous-classe"])}
""")

J_BUILD = """public class Commande {
    private final String client;  private final List<String> articles;
    private final boolean express;
    private Commande(Builder b) {
        client = b.client; articles = b.articles; express = b.express;
    }

    public static class Builder {  // le CONSTRUCTEUR pas à pas
        private String client;  private boolean express;
        private final List<String> articles = new ArrayList<>();
        // return this : chaînage
        public Builder client(String c)  { client = c; return this; }
        public Builder ajouter(String a) { articles.add(a); return this; }
        public Builder express()         { express = true; return this; }
        public Commande build() {
            if (client == null)
                throw new IllegalStateException("client obligatoire");
            return new Commande(this);
        }
    }
}
Commande c = new Commande.Builder().client("Ali")
        .ajouter("PC").ajouter("Souris").express().build();"""

add("S4", SP, "Builder et Abstract Factory — créer des objets complexes", f"""
{CLAIR("<b>Builder</b> : on construit un objet qui a beaucoup d'options <b>étape par étape</b>, puis on appelle build(). <b>Abstract Factory</b> : une fabrique qui crée toute une <b>famille</b> d'objets qui vont ensemble.")}
{FICHE("Création", "Le Builder sépare la <b>construction</b> d'un objet complexe de sa représentation : on fixe les parties une à une, puis on obtient l'objet final, valide.",
 "Composer son burger : pain, steak, fromage, sauce… puis « c'est prêt ».", "Un constructeur avec 8 paramètres (dont beaucoup facultatifs) : illisible et source d'erreurs.",
 "Une classe Builder avec une méthode par option (qui renvoie this) et build() qui vérifie et crée l'objet.",
 "<b>Produit</b> : Commande · <b>Builder</b> : Commande.Builder (une méthode par option + build()) · <b>Client</b> : enchaîne les appels puis build().", "Fiche · Builder (monteur)")}
{CODE(J_BUILD)}
{PR("Abstract Factory en bref · exemple : interface graphique Windows / Mac", [("Fabriques", "<b>abstraite</b> : interface FabriqueUI { Bouton creerBouton(); Menu creerMenu(); } · <b>concrètes</b> : FabriqueWindows, FabriqueMac"), ("Produits", "BoutonWindows + MenuWindows, ou BoutonMac + MenuMac"), ("Garantie", "Les objets créés sont toujours de la <b>même famille</b>")])}
{QUAND(["Objet avec beaucoup de paramètres facultatifs (Builder)", "Familles d'objets à garder cohérentes (Abstract Factory)"], ["Objet simple : un constructeur suffit", "Plus de classes à écrire"])}
""")

J_ADAPT = """// CIBLE : ce qu'attend notre code
interface Paiement { void payer(double montantDH); }

class PayPlusAPI {  // ADAPTÉ : bibliothèque externe
    void envoyerTransaction(long centimes) {  // (on ne peut pas la modifier)
        System.out.println("PayPlus : " + centimes + " centimes");
    }
}
class AdaptateurPayPlus implements Paiement {                 // ADAPTATEUR
    private final PayPlusAPI api = new PayPlusAPI();          // composition
    public void payer(double montantDH) {
        // traduction DH → centimes
        api.envoyerTransaction(Math.round(montantDH * 100));
    }
}
Paiement p = new AdaptateurPayPlus();
p.payer(80.5);  // PayPlus : 8050 centimes"""


def _uml_adapter():
    b = _cls(2, 34, 84, "Client", [], ["+ commander()"])
    b += _itf(112, 8, 170, "Paiement", ["+ payer(montantDH)"])
    b += _cls(112, 98, 170, "AdaptateurPayPlus", ["- api : PayPlusAPI"], ["+ payer(montantDH)"])
    b += _cls(334, 98, 182, "PayPlusAPI (externe)", [], ["+ envoyerTransaction(centimes)"])
    b += _assoc(86, 48, 110, 34, "", True) + _real(197, 98, 197, 60) + _assoc(282, 128, 332, 128, "délègue")
    return _svg(520, 156, b)


add("S5", SP, "Adapter (adaptateur) — rendre compatibles deux interfaces", f"""
{CLAIR("Notre code attend <b>payer(montant en DH)</b> ; la bibliothèque du prestataire propose <b>envoyerTransaction(centimes)</b>. L'<b>adaptateur</b> se branche entre les deux et traduit l'appel, sans modifier ni notre code ni la bibliothèque.")}
{FICHE("Structure", "L'Adapter convertit l'interface d'une classe existante en l'interface attendue par le client, pour faire travailler ensemble des classes incompatibles.",
 "L'adaptateur de prise : la prise française entre dans la prise marocaine ou anglaise.", "Une classe utile (bibliothèque, ancien code) n'a pas la bonne interface et on ne peut pas la modifier.",
 "Une classe qui implémente l'interface cible et <b>délègue</b> à l'objet adapté en traduisant les appels.",
 "<b>Cible</b> : Paiement, interface attendue par le client · <b>Adapté</b> : PayPlusAPI, classe existante incompatible · <b>Adaptateur</b> : AdaptateurPayPlus, traduit · <b>Client</b> : n'utilise que Paiement.", "Fiche · Adapter (adaptateur)")}
{_uml_adapter()}
{CODE(J_ADAPT)}
{QUAND(["Intégrer une API externe (service d'un autre fournisseur) ou un ancien système", "Changer de prestataire sans toucher au code client"], ["Ne pas confondre avec Facade (simplifier) ni Decorator (ajouter des fonctions)"])}
""")

J_FACADE = """class StockFacade {                                         // FAÇADE
    private final ArticleService articles = new ArticleService();
    private final SortieService  sorties  = new SortieService();
    private final FactureService factures = new FactureService();

    // 1 seule méthode simple
    public void livrer(int idArticle, int qte, String client) {
        articles.verifierStock(idArticle, qte);
        sorties.enregistrer(idArticle, qte);
        factures.emettre(client, idArticle, qte);
    }
}
new StockFacade().livrer(12, 3, "Ali");                     // au lieu de 3 appels"""

J_DECO = """interface Service { String traiter(String req); }

class ServiceArticle implements Service {                    // objet de base
    public String traiter(String r) { return "article " + r; }
}
class JournalDecorator implements Service {                  // DÉCORATEUR
    private final Service cible;                             // enveloppe un Service
    JournalDecorator(Service cible) { this.cible = cible; }
    public String traiter(String r) {
        System.out.println("LOG avant " + r);                // fonction ajoutée
        return cible.traiter(r);                             // délégation
    }
}
Service s = new JournalDecorator(new ServiceArticle());
System.out.println(s.traiter("12"));      // LOG avant 12  puis  article 12"""

add("S6", SP, "Facade et Decorator — simplifier, enrichir", f"""
{CLAIR("<b>Facade</b> : une seule porte simple devant plusieurs classes compliquées. <b>Decorator</b> : on <b>enveloppe</b> un objet dans un autre de même interface pour lui ajouter une fonction (journal, cache, sécurité) sans modifier sa classe.")}
{T(["", "Facade", "Decorator"], [["<b>Famille</b>", "Structure", "Structure"],
["<b>Intention</b>", "Fournit une <b>interface unifiée et simplifiée</b> à un ensemble de classes d'un sous-système", "Ajoute <b>dynamiquement</b> des responsabilités à un objet en l'enveloppant"],
 ["<b>Analogie</b>", "L'accueil d'un hôtel : une personne gère chambre, taxi, restaurant", "Un café auquel on ajoute lait, puis sucre"],
 ["<b>Problème</b>", "Le client doit appeler 3 services dans le bon ordre", "Ajouter une fonction à certains objets sans créer une sous-classe par combinaison"],
 ["<b>Solution</b>", "Une classe qui fait les appels à sa place", "Un décorateur qui implémente la même interface et délègue à l'objet enveloppé"]], [16, 42, 42])}
{H("Facade — livraison dans la gestion de stocks")}
{CODE(J_FACADE)}
{H("Decorator — ajouter un journal à un service")}
{CODE(J_DECO)}
{KEY("Adapter = CHANGE l'interface · Facade = SIMPLIFIE plusieurs interfaces · Decorator = GARDE l'interface et AJOUTE un comportement.")}
""")

J_OBS2 = """interface Observateur { void alerter(String article, int stock); }   // OBSERVATEUR

class Article {                                                       // SUJET
    private final String nom;  private int stock;  private final int seuil;
    private final List<Observateur> observateurs = new ArrayList<>();
    Article(String nom, int stock, int seuil) {
        this.nom = nom; this.stock = stock; this.seuil = seuil;
    }
    void abonner(Observateur o)    { observateurs.add(o); }
    void desabonner(Observateur o) { observateurs.remove(o); }
    void sortir(int q) {
        stock -= q;
        // NOTIFICATION
        if (stock < seuil) for (Observateur o : observateurs) o.alerter(nom, stock);
    }
}
class Acheteur implements Observateur {
    public void alerter(String a, int s) {
        System.out.println("Acheteur : commander " + a);
    }
}
class Gestionnaire implements Observateur {
    public void alerter(String a, int s) {
        System.out.println("Gestionnaire : stock faible " + a);
    }
}
Article clavier = new Article("Clavier", 12, 10);
clavier.abonner(new Acheteur());  clavier.abonner(new Gestionnaire());
clavier.sortir(5);
// affiche : Acheteur : commander Clavier  puis  Gestionnaire : stock faible Clavier"""


def _uml_observer():
    b = _cls(2, 16, 160, "Article (sujet)", ["- observateurs : List", "- stock : int"], ["+ abonner(o)", "+ sortir(q)"])
    b += _itf(300, 16, 210, "Observateur", ["+ alerter(article, stock)"])
    b += _cls(290, 104, 104, "Acheteur", [], ["+ alerter(…)"]) + _cls(404, 104, 112, "Gestionnaire", [], ["+ alerter(…)"])
    b += _ar("M162,40 L298,40", "notifie   1 → *", 230, 33) + _real(342, 104, 372, 68) + _real(460, 104, 440, 68)
    return _svg(520, 152, b)


add("S7", SP, "Observer (observateur) — prévenir automatiquement", f"""
{CLAIR("Des objets s'<b>abonnent</b> à un autre objet. Quand celui-ci change (le stock passe sous le seuil), il <b>prévient tous ses abonnés</b> automatiquement, sans savoir qui ils sont exactement.")}
{FICHE("Comportement", "L'Observer définit une relation <b>un-à-plusieurs</b> : quand le sujet change d'état, tous ses observateurs sont <b>notifiés</b> et mis à jour automatiquement.",
 "S'abonner à une chaîne YouTube : à chaque nouvelle vidéo, tous les abonnés reçoivent une notification.",
 "L'article devrait appeler lui-même l'acheteur, le gestionnaire, l'e-mail… : couplage fort, et ajouter un destinataire oblige à modifier Article.",
 "Le sujet garde une liste d'Observateur (interface) ; abonner / désabonner ; à chaque changement il appelle alerter() sur chacun.",
 "<b>Sujet</b> : Article · <b>Observateur</b> : interface Observateur · <b>Observateurs concrets</b> : Acheteur, Gestionnaire.", "Fiche · Observer (observateur)")}
{H("Diagramme de classes UML")}
{_uml_observer()}
{KEY("Le sujet ne connaît que l'INTERFACE Observateur : on ajoute un nouvel abonné (e-mail, SMS…) sans modifier la classe Article.")}
<p class="sm">Suite : code Java, affichage pas à pas, quand l'utiliser → {REF("S7B", "Observer (suite)")}</p>
""")

add("S7B", SP, "Observer — code Java et affichage (suite)", f"""
{H("Code Java commenté (gestion de stocks)")}
{CODE(J_OBS2)}
{CALC([("Création", "Article « Clavier » : stock = 12, seuil = 10, aucun abonné"),
       ("abonner × 2", "liste des observateurs = [Acheteur, Gestionnaire]"),
       ("sortir(5)", "stock = 12 − 5 = 7"),
       ("Test", "7 &lt; 10 → VRAI → alerter() sur chaque abonné, dans l'ordre de la liste"),
       ("Affichage", "Acheteur : commander Clavier · puis · Gestionnaire : stock faible Clavier")], "Affichage pas à pas de clavier.sortir(5)")}
{QUAND(["Notifications, alertes, événements d'interface (clic)", "Mettre à jour plusieurs vues quand les données changent (MVC)"], ["Ordre de notification non garanti", "Oublier de désabonner → fuite mémoire (mémoire jamais libérée)"])}
<p class="sm">Voir aussi : {REF("S10", "MVC utilise Observer")} {REF("V8", "corrigé examen 4")}</p>
""")

J_STRAT = """interface Remise { double appliquer(double montant); }            // STRATÉGIE

class SansRemise implements Remise {
    public double appliquer(double m) { return m; } }
class RemiseFidelite implements Remise {
    public double appliquer(double m) { return m * 0.90; } }
class RemiseSolde implements Remise {
    public double appliquer(double m) { return m * 0.70; } }

class Panier {                                                      // CONTEXTE
    private Remise remise = new SansRemise();
    private double montant;
    void ajouter(double prix)   { montant += prix; }
    void setRemise(Remise r)    { remise = r; }  // changement à l'exécution
    double total()              { return remise.appliquer(montant); } // délégation
}
Panier p = new Panier(); p.ajouter(200);
p.setRemise(new RemiseFidelite());  System.out.println(p.total());  // 180.0
p.setRemise(new RemiseSolde());     System.out.println(p.total());  // 140.0"""


def _uml_strategy():
    b = _cls(2, 18, 150, "Panier (contexte)", ["- remise : Remise"], ["+ setRemise(r)", "+ total()"])
    b += _itf(250, 10, 200, "Remise", ["+ appliquer(montant) : double"])
    for i, n in enumerate(("SansRemise", "RemiseFidelite", "RemiseSolde")):
        x = 178 + i * 114
        b += _cls(x, 100, 108, n, [], ["+ appliquer(m)"]) + _real(x + 54, 100, 350, 62)
    b += _ar("M152,42 L248,36", "utilise", 200, 31)
    return _svg(520, 148, b)


add("S8", SP, "Strategy (stratégie) — changer d'algorithme facilement", f"""
{CLAIR("Le panier doit calculer une remise, mais la règle change (fidélité, soldes, aucune). Au lieu d'un gros <b>if / else</b>, chaque règle devient une <b>classe</b> ; le panier reçoit la bonne et l'utilise. On peut en <b>changer à l'exécution</b>.")}
{FICHE("Comportement", "Le Strategy définit une famille d'<b>algorithmes interchangeables</b>, chacun dans sa classe, derrière une même interface ; le contexte délègue le calcul à la stratégie choisie.",
 "Pour aller au travail : voiture, bus ou vélo. Le trajet est le même, la façon change.",
 "Un if / else géant dans total() : chaque nouvelle remise oblige à modifier Panier (viole ouvert / fermé).", "Interface Remise + une classe par règle ; Panier contient une Remise et lui délègue.",
 "<b>Stratégie</b> : interface Remise · <b>Stratégies concrètes</b> : SansRemise, RemiseFidelite, RemiseSolde · <b>Contexte</b> : Panier.", "Fiche · Strategy (stratégie)")}
{H("Diagramme de classes UML")}
{_uml_strategy()}
{KEY("Strategy ≠ State : en Strategy, c'est le CLIENT qui choisit l'algorithme ; en State, l'objet change TOUT SEUL de comportement selon son état.")}
<p class="sm">Suite : code Java, calcul pas à pas, quand l'utiliser → {REF("S8B", "Strategy (suite)")}</p>
""")

add("S8B", SP, "Strategy — code Java et calcul (suite)", f"""
{H("Code Java commenté (remises du panier)")}
{CODE(J_STRAT)}
{CALC([("p.ajouter(200)", "montant = 200 ; remise = SansRemise (valeur par défaut)"),
       ("setRemise(new RemiseFidelite())", "total() → remise.appliquer(200) = 200 × 0,90 = <b>180.0</b>"),
       ("setRemise(new RemiseSolde())", "total() → remise.appliquer(200) = 200 × 0,70 = <b>140.0</b>"),
       ("Bilan", "même Panier, même total() : seule la stratégie a changé, à l'exécution")], "Calcul pas à pas du programme")}
{QUAND(["Plusieurs variantes d'un calcul (prix, tri, livraison, paiement)", "Remplacer un long switch sur un type"], ["Peu de variantes stables : un if suffit", "Le client doit connaître les stratégies pour choisir"])}
""")

J_TEMPLATE = """abstract class Rapport {                       // TEMPLATE METHOD
    public final void generer() {               // squelette fixe (final)
        entete(); corps(); pied();
    }
    void entete() { System.out.println("ESTEM - rapport"); }
    abstract void corps();                      // étape qui varie
    void pied()   { System.out.println("Fin du rapport"); }
}
class RapportStock extends Rapport {
    void corps() { System.out.println("Stock total : 120 articles"); }
}
new RapportStock().generer();"""

add("S9", SP, "Command, State, Template Method", f"""
{CLAIR("Ces patterns sont moins demandés, mais il faut savoir <b>les définir en une phrase</b> et donner un exemple. Même fiche pour chacun ; Iterator, Proxy et Composite en S9B.")}
{PR("Command (commande) · comportement", [("Intention", "Encapsule une demande dans un <b>objet</b> : on peut la mettre en file, la journaliser, l'<b>annuler</b>"),
    ("Analogie", "Bon de commande au restaurant"), ("Exemple", "Bouton « Annuler » d'un éditeur ; file de commandes"),
    ("Participants", "Commande (executer, annuler), Invocateur, Récepteur")])}
{PR("State (état) · comportement", [("Intention", "L'objet change de comportement quand son <b>état</b> change, comme s'il changeait de classe"),
    ("Analogie", "Feu tricolore"), ("Exemple", "Commande : En attente → Payée → Livrée ; feu tricolore"),
    ("Participants", "Contexte, interface Etat, états concrets")])}
{PR("Template Method (méthode modèle) · comportement", [("Intention", "Une méthode définit le <b>squelette</b> d'un traitement ; les sous-classes redéfinissent certaines étapes"),
    ("Analogie", "Recette de base, garniture au choix"), ("Exemple", "Générer un rapport : en-tête et pied fixes, corps variable"),
    ("Participants", "Classe abstraite, sous-classes")])}
{H("Template Method — exemple")}
{CODE(J_TEMPLATE)}
<div class="calc">ESTEM - rapport<br>Stock total : 120 articles<br>Fin du rapport</div>
{KEY("Template Method utilise l'HÉRITAGE (classe abstraite) ; Strategy utilise la COMPOSITION (interface). Les deux font varier un algorithme.")}
""")

add("S9B", SP, "Iterator, Proxy, Composite (suite)", f"""
{PR("Iterator (itérateur) · comportement", [("Intention", "Parcourir les éléments d'une collection sans exposer sa structure"),
    ("Analogie", "Télécommande « chaîne suivante »"), ("Exemple", "for (Article a : liste) ; Iterator de Java"),
    ("Participants", "Iterator (hasNext, next), collection")])}
{PR("Proxy (mandataire) · structure", [("Intention", "Un objet <b>remplaçant</b> contrôle l'accès à l'objet réel (sécurité, cache, chargement différé)"),
    ("Analogie", "Une secrétaire filtre les appels"), ("Exemple", "Vérifier les droits avant d'appeler le service ; image chargée à la demande"),
    ("Participants", "Sujet, SujetRéel, Proxy")])}
{PR("Composite · structure", [("Intention", "Organiser des objets en <b>arbre</b> et traiter un élément et un groupe de la même façon"),
    ("Analogie", "Dossier qui contient fichiers et dossiers"), ("Exemple", "Catégorie qui contient des articles et des sous-catégories ; dossiers"),
    ("Participants", "Composant, Feuille, Composite")])}
{H("Les reconnaître dans un énoncé")}
{T(["Mot de l'énoncé", "Pattern"], [["« annuler », « historique », « file de demandes »", "<b>Command</b>"], ["« selon l'état / le statut »", "<b>State</b>"],
   ["« même déroulement, une étape change »", "<b>Template Method</b>"], ["« parcourir sans connaître la structure »", "<b>Iterator</b>"],
   ["« contrôler l'accès », « cache », « charger à la demande »", "<b>Proxy</b>"], ["« arbre », « un élément ou un groupe »", "<b>Composite</b>"]], [70, 30])}
<p class="sm">Tableau complet des mots-clés : {REF("M2", "reconnaître le pattern")}</p>
""")

J_DAO = """// DAO : contrat d'accès aux données
interface ArticleDAO {
    void ajouter(Article a);
    Article trouver(int id);
}
class ArticleDAOOracle implements ArticleDAO {
    // SINGLETON
    private final Connection con = ConnexionBD.getInstance().getConnection();
    public void ajouter(Article a) {
        String sql = "INSERT INTO article VALUES (?, ?, ?)";
        try (PreparedStatement ps = con.prepareStatement(sql)) {
            ps.setInt(1, a.getId()); ps.setString(2, a.getNom());
            ps.setInt(3, a.getStock());
            ps.executeUpdate();
        } catch (SQLException e) { throw new RuntimeException(e); }
    }
    public Article trouver(int id) { /* SELECT … WHERE id = ? */ return null; }
}
class ArticleService {                                           // code métier
    private final ArticleDAO dao;  // dépend de l'INTERFACE
    ArticleService(ArticleDAO dao) { this.dao = dao; }
    void creer(Article a) {
        if (a.getStock() < 0) throw new IllegalArgumentException();
        dao.ajouter(a);
    }
}"""


def _mvc():
    b = _rect(72, 40, 136, 40, ["VUE", "affichage (HTML, écran)"], "#fff")
    b += _rect(260, 40, 120, 40, ["CONTRÔLEUR", "reçoit les actions"], "#000", "#fff")
    b += _rect(446, 40, 136, 40, ["MODÈLE", "données + règles métier"], "#e6e6e6")
    b += _ar("M140,34 L198,34", "action", 169, 27) + _ar("M320,34 L376,34", "met à jour", 348, 27)
    b += _ar("M446,60 L446,80 L72,80 L72,62", "le modèle a changé → la vue se rafraîchit (Observer)", 260, 96)
    return _svg(520, 102, b)


add("S10", SP, "DAO et MVC — les patterns d'architecture du quotidien", f"""
{CLAIR("<b>DAO</b> : toutes les requêtes SQL d'une table sont rangées dans une classe dédiée, derrière une interface. <b>MVC</b> : on sépare l'<b>affichage</b> (Vue), les <b>actions</b> (Contrôleur) et les <b>données</b> (Modèle).")}
{T(["", "DAO (Data Access Object)", "MVC (Modèle – Vue – Contrôleur)"], [
 ["<b>Intention</b>", "Objet qui <b>isole l'accès aux données</b> (SQL, fichier) du code métier, via une interface", "Pattern d'architecture qui sépare <b>données</b>, <b>présentation</b> et <b>contrôle</b>"],
 ["<b>Problème</b>", "SQL mélangé au code métier ; changer de base oblige à tout réécrire", "Écrans qui contiennent la logique et les requêtes : impossible à maintenir"],
 ["<b>Avantage</b>", "Changer Oracle → MySQL = nouvelle classe DAO seulement ; tests faciles", "Plusieurs vues pour un même modèle ; équipes séparées"],
 ["<b>Exemples</b>", "ArticleDAO, ArticleDAOOracle", "Spring MVC, Angular, JSF"]], [16, 42, 42])}
{CODE(J_DAO)}
{_mvc()}
{KEY("Combinaison à citer : le DAO utilise le SINGLETON de connexion, une FACTORY choisit l'implémentation (Oracle ou MySQL), et MVC utilise OBSERVER pour rafraîchir la vue.")}
""")

# =================================================================== L lexique
L = "L · Lexique — définitions clés"
add("L1", L, "Architectures logicielles (A → Z)", GLOSS([
 ("API", "Interface qu'un logiciel expose pour que d'autres programmes l'appellent (ex. REST : GET /article/12)."),
 ("Architecture distribuée", "Application répartie sur <b>plusieurs serveurs distants</b> qui communiquent via middleware ou API (SOAP, REST, JSON, RMI, RPC)."),
 ("Architecture logicielle", "Organisation d'un logiciel : découpage en composants, emplacement d'exécution et modes de communication."),
 ("Architecture microservices", "Projet découpé en <b>services indépendants</b> (un par fonction), déployés séparément, chacun sur son port, accessibles via une gateway."),
 ("Architecture monolithique", "Toutes les fonctions dans <b>un seul projet</b>, déployé d'un bloc sur un serveur ; une panne bloque toute l'application."),
 ("Couplage", "Degré de dépendance entre composants ; fort dans un monolithe, faible entre microservices."),
 ("Déploiement", "Installation d'une version du logiciel sur un serveur."),
 ("Eureka", "Annuaire de services (service discovery, Spring Cloud Netflix) : chaque service s'enregistre avec IP + port + nom."),
 ("Gateway (passerelle)", "Point d'entrée unique des microservices : reçoit les requêtes, les route vers le bon service, gère sécurité et charge."),
 ("Interopérabilité", "Capacité de systèmes de langages et bases différents à communiquer."),
 ("JSON", "Format texte de données « clé : valeur », très utilisé avec REST."),
 ("Middleware", "Logiciel intermédiaire qui permet à des applications distantes et hétérogènes de communiquer."),
 ("Point de panne unique", "Composant dont la défaillance arrête tout le système (cas du monolithe)."),
 ("Port", "Numéro identifiant un programme sur une machine (8081, 8082, 8083)."),
 ("REST", "Style d'API sur HTTP : ressources identifiées par URL et verbes GET, POST, PUT, DELETE ; souvent en JSON."),
 ("RMI", "Remote Method Invocation : appel de méthodes d'objets Java distants."),
 ("RPC", "Remote Procedure Call : appeler une procédure distante comme une fonction locale."),
 ("Scalabilité", "Capacité à supporter plus de charge (ajouter des copies d'un service)."),
 ("Service", "Composant autonome qui offre une fonction via une interface réseau."),
 ("SOAP", "Protocole de services web normé, messages XML, contrat WSDL ; utilisé par les banques."),
]))

add("L2", L, "Design patterns et Java (A → Z)", GLOSS([
 ("Association réflexive", "Lien d'une classe vers elle-même ; dans le Singleton, la classe contient sa propre instance."),
 ("Constructeur privé", "Constructeur déclaré private : seule la classe peut créer ses objets."),
 ("Design pattern", "Solution <b>éprouvée et réutilisable</b> à un problème de conception récurrent (nom, problème, solution, conséquences)."),
 ("Eager (création immédiate)", "L'instance est créée au chargement de la classe (private static final … = new …)."),
 ("Factory", "Pattern de création : une méthode crée l'objet adapté au type demandé, le client ne connaît que l'interface."),
 ("GoF", "« Gang of Four » (Gamma, Helm, Johnson, Vlissides, 1994) : 23 patterns en 3 familles."),
 ("Holder (idiome)", "Instance placée dans une classe interne static : création paresseuse et thread-safe."),
 ("Instance", "Objet créé à partir d'une classe."),
 ("Lazy (paresseuse)", "L'instance est créée au premier appel de getInstance()."),
 ("Multiton", "Variante du Singleton : une instance par clé (une connexion par base)."),
 ("Observer", "Pattern de comportement : un sujet notifie automatiquement ses abonnés quand il change."),
 ("Patterns de comportement", "Organisent la communication entre objets (Observer, Strategy, Command…)."),
 ("Patterns de création", "Organisent la création d'objets (Singleton, Factory, Builder…)."),
 ("Patterns de structure", "Organisent l'assemblage de classes (Adapter, Facade, Decorator…)."),
 ("Singleton", "Pattern de création qui garantit qu'une classe n'a <b>qu'une seule instance</b> et fournit un <b>point d'accès global</b>."),
 ("static", "Membre qui appartient à la <b>classe</b> et non à un objet ; souligné en UML."),
 ("Strategy", "Pattern de comportement : algorithmes interchangeables derrière une même interface."),
 ("synchronized", "Mot-clé Java : un seul thread à la fois exécute la méthode."),
 ("Thread-safe", "Code correct même quand plusieurs threads l'exécutent en même temps."),
 ("UML (diagramme de classes)", "Schéma des classes : nom, attributs, méthodes ; − privé, + public, souligné = static."),
]))

add("L3", L, "Vocabulaire objet et conception (A → Z)", GLOSS([
 ("Abstraction", "Ne garder que l'essentiel : on manipule « une Remise » sans savoir laquelle."),
 ("Anti-pattern", "Solution fréquente mais <b>mauvaise</b> (classe qui fait tout, Singleton partout)."),
 ("Classe abstraite", "Classe incomplète (méthodes abstract), non instanciable ; base de Template Method."),
 ("Client", "Classe qui <b>utilise</b> le pattern (appelle getInstance(), la fabrique, la stratégie…)."),
 ("Cohésion", "Unité des responsabilités d'une classe ; on la veut <b>forte</b>."),
 ("Composition", "Un objet en <b>contient</b> un autre (« a un ») ; en UML, losange plein."),
 ("Couplage", "Dépendance entre classes ; on le veut <b>faible</b>."),
 ("Délégation", "Un objet confie le travail à un objet qu'il contient (Strategy, Adapter, Decorator)."),
 ("Dépendance (UML)", "Utilisation ponctuelle ; flèche en pointillés."),
 ("Encapsulation", "Données private, accès par des méthodes."),
 ("Héritage", "Une classe fille <b>étend</b> une mère (« est un ») ; trait plein + triangle vide."),
 ("Injection de dépendances", "On <b>donne</b> à un objet ses dépendances (par le constructeur) au lieu qu'il fasse new."),
 ("Intention", "Le but d'un pattern en une phrase ; sert à le reconnaître."),
 ("Interface", "Contrat de méthodes sans code que des classes réalisent (implements)."),
 ("Multiplicité", "Nombre d'objets liés : 1, 0..1, *, 1..*."),
 ("Ouvert / fermé", "Ouvert à l'extension, fermé à la modification (principe O de SOLID)."),
 ("Participant", "Classe ou interface qui joue un rôle dans un pattern (sujet, observateur…)."),
 ("Polymorphisme", "Le même appel donne un comportement différent selon l'objet réel."),
 ("Réalisation (UML)", "Une classe implémente une interface ; pointillés + triangle vide."),
 ("SOLID", "5 principes : responsabilité unique, ouvert / fermé, Liskov, ségrégation des interfaces, inversion des dépendances."),
]))

# =================================================================== V 4 examens
V = "V · 4 examens probables + corrigés"

add("V1", V, "Examen 1 (classique) — sujet", f"""
<p class="sm">Sujet le plus proche du cours. 2 h. 20 points.</p>
{H("Partie I — Questions de cours (6 pts)")}
{OL(["Définir l'architecture monolithique et illustrer son principal inconvénient avec l'exemple de la gestion de stocks. (2)",
 "Dans une architecture microservices, quel est le rôle de la gateway et celui d'Eureka ? (2)", "Citer 4 moyens de communication d'une architecture distribuée. (1)", "Qu'est-ce qu'un design pattern ? Citer ses 3 familles. (1)"])}
{H("Partie II — Singleton « Produit » (14 pts)")}
<p class="sm">Une classe <b>Produit</b> possède les attributs <b>code</b> (int), <b>libelle</b> (String), <b>prix</b> (double) et une méthode <b>afficher()</b>.</p>
{OL(["Donner le schéma UML (classe Produit en Singleton + classe Prog). (3)", "Écrire le code Java de la classe Produit. (6)",
 "Écrire Prog qui obtient p1 avec (1, \"PC\", 8000) puis p2 avec (2, \"Ecran\", 1500) et appelle afficher() sur les deux. Donner l'affichage. (3)",
 "Pourquoi le constructeur est-il privé ? Pourquoi l'attribut d'instance est-il static ? (2)"])}
{KEY("Conseil : écrire les 4 éléments du Singleton dans l'ordre (attribut static, constructeur privé, getInstance static, test == null), puis afficher().")}
""")

J_PROD = """public class Produit {
    private static Produit instance = null;
    private int code;  private String libelle;  private double prix;

    private Produit(int c, String l, double p) { code = c; libelle = l; prix = p; }

    public static Produit getInstance(int c, String l, double p) {
        if (instance == null) {
            System.out.println("creation objet"); instance = new Produit(c, l, p);
        } else { System.out.println("objet deja cree"); }
        return instance;
    }
    public void afficher() {
        System.out.println(code + " " + libelle + " " + prix);
    }
}
public class Prog {
    public static void main(String[] a) {
        Produit p1 = Produit.getInstance(1, "PC", 8000);    p1.afficher();
        Produit p2 = Produit.getInstance(2, "Ecran", 1500); p2.afficher();
    }
}"""

add("V2", V, "Examen 1 — corrigé", f"""
{Q("I.1", "Monolithique", "2 pts")}
{REP("Un seul projet (Article, Entrée, Sortie), déployé d'un bloc sur un serveur.", "Inconvénient : <b>point de panne unique</b> ; si un bug touche le module de user1, user2 et user3 sont bloqués, et la correction impose de redéployer toute l'application.")}
{Q("I.2", "Gateway et Eureka", "2 pts")}
{REP("Gateway = point d'entrée unique · Eureka = annuaire des services.", "La <b>gateway</b> reçoit les requêtes et les route vers le bon service (8081, 8082, 8083). <b>Eureka</b> : chaque service s'y enregistre avec IP + port + nom ; la gateway l'interroge pour trouver le service.")}
{Q("I.3", "Moyens de communication", "1 pt")}
{REP("SOAP, REST, JSON, RMI (ou RPC).")}
{Q("I.4", "Design pattern", "1 pt")}
{REP("Familles : création, structure, comportement.", "Design pattern : solution éprouvée et réutilisable à un problème de conception récurrent.")}
{Q("II.1", "UML", "3 pts")}
{_uml_singleton("Produit", ("_- instance : Produit", "- code : int", "- libelle : String", "- prix : double"), ("- Produit(int, String, double)", "_+ getInstance(int, String, double) : Produit", "+ afficher() : void"))}
<p class="sm">Suite : code, affichage et justifications → {REF("V2B", "corrigé examen 1 (suite)")}</p>
""")

add("V2B", V, "Examen 1 — corrigé (suite) : code et affichage", f"""
{Q("II.2-3", "Code et affichage", "9 pts")}
{CODE(J_PROD)}
<div class="calc">creation objet<br>1 PC 8000.0<br>objet deja cree<br>1 PC 8000.0      ← p2 = p1 : 2, Ecran, 1500 ignorés</div>
{Q("II.4", "Justifications", "2 pts")}
{REP("Privé : empêche new Produit(…) · static : mémorise l'unique instance.", "Le constructeur <b>privé</b> interdit de créer un objet hors de la classe. L'attribut <b>static</b> appartient à la classe : il garde l'instance unique et est accessible depuis la méthode static getInstance().")}
""")

J_EX2 = """public class Logger {
    private static Logger log;
    public Logger() { System.out.println("nouveau logger"); }
    public static Logger getInstance() {
        if (log == null) log = new Logger();
        return log;
    }
    public void ecrire(String m) { System.out.println("LOG " + m); }
}
public class Test {
    public static void main(String[] a) {
        Logger l1 = Logger.getInstance();
        Logger l2 = Logger.getInstance();
        Logger l3 = new Logger();
        l1.ecrire("A"); l3.ecrire("B");
        System.out.println((l1 == l2) + " " + (l1 == l3));
    }
}"""

add("V3", V, "Examen 2 (analyse de code) — sujet", f"""
<p class="sm">Le prof aime faire lire et expliquer du code. 2 h. 20 points.</p>
{H("Partie I — Vrai ou faux, justifier (5 pts)")}
{OL(["Dans un monolithe, chaque module peut être redéployé séparément.", "Eureka reçoit les requêtes des utilisateurs et les transmet aux services.", "JSON est un protocole de communication comme SOAP.",
 "RMI permet d'appeler des méthodes d'objets Java distants.", "Le Singleton est un pattern de structure."])}
{H("Partie II — Analyse de code (9 pts)")}
{CODE(J_EX2)}
{OL(["Donner l'affichage exact du programme. (3)", "Ce code respecte-t-il le Singleton ? Expliquer le défaut. (2)", "Corriger la classe Logger. (2)",
 "Deux requêtes web appellent getInstance() exactement en même temps alors que log vaut null. Que peut-il arriver ? Proposer 2 solutions. (2)"])}
{H("Partie III — Connexion à la base (6 pts)")}
<p class="sm">Écrire une classe <b>ConnexionMySQL</b> Singleton qui ouvre <b>une seule</b> connexion JDBC (jdbc:mysql://localhost:3306/stock) et la renvoie par getConnection(). Donner le schéma UML et un client qui l'utilise deux fois.</p>
""")

add("V4", V, "Examen 2 — corrigé", f"""
{Q("I", "Vrai / faux", "5 pts")}
{T(["N°", "Réponse", "Justification"], [["1", "<b>Faux</b>", "Un monolithe se redéploie en entier"], ["2", "<b>Faux</b>", "C'est la gateway ; Eureka est l'annuaire (IP + port)"],
 ["3", "<b>Faux</b>", "JSON est un format de données ; REST est le style d'API qui le transporte"], ["4", "<b>Vrai</b>", "Remote Method Invocation, Java ↔ Java"], ["5", "<b>Faux</b>", "Pattern de création"]], [8, 14, 78], cls="t ct")}
{Q("II.1", "Affichage", "3 pts")}
<div class="calc">nouveau logger      ← l1 (1er getInstance)<br>                    (l2 : rien, objet déjà créé)<br>nouveau logger      ← l3 = new Logger()<br>LOG A<br>LOG B<br>true false</div>
{Q("II.2-3", "Défaut et correction", "4 pts")}
{REP("Non : le constructeur est public. Correction : private Logger().", "new Logger() crée une 2e instance (l1 ≠ l3). Avec <b>private Logger()</b>, la ligne l3 = new Logger() ne compile plus.")}
{Q("II.4", "Concurrence", "2 pts")}
{REP("Deux loggers peuvent être créés.", "Les deux threads voient log == null. Solutions : <b>public static synchronized Logger getInstance()</b> ; ou instance créée au chargement / idiome holder ; ou enum.")}
{Q("III", "ConnexionMySQL", "6 pts")}
{REP("Singleton qui ouvre la connexion une seule fois, dans le constructeur privé.", "Même idée que l'amélioration T3, avec l'URL MySQL.")}
{CODE('''public class ConnexionMySQL {
    private static ConnexionMySQL instance;
    private Connection con;
    private ConnexionMySQL() {
        try {
            con = DriverManager.getConnection("jdbc:mysql://localhost:3306/stock",
                                              "root", System.getenv("DB_PWD"));
        } catch (SQLException e) { System.out.println("err de connexion"); }
    }
    public static synchronized ConnexionMySQL getInstance() {
        if (instance == null) instance = new ConnexionMySQL();
        return instance;
    }
    public Connection getConnection() { return con; }
}
// Client : Connection c1 = ConnexionMySQL.getInstance().getConnection();
//          Connection c2 = ConnexionMySQL.getInstance().getConnection();
//          c1 == c2 → true''')}
<p class="sm">UML : ConnexionMySQL (<u>− instance</u>, − con : Connection, − ConnexionMySQL(), <u>+ getInstance()</u>, + getConnection() : Connection) ; Client « utilise » ; association réflexive.</p>
""")

add("V5", V, "Examen 3 (étude de cas architecture) — sujet", f"""
<p class="sm">Étude de cas complète, comme le raisonnement du cours (gestion de stocks, carte de crédit). 2 h. 20 points.</p>
{BOX("Cas « ShopNow »", "ShopNow vend en ligne. Son application est un seul projet Java : <b>catalogue, panier, commande, paiement, livraison</b>, une base Oracle, un serveur. Lors du Black Friday, le paiement a saturé et <b>tout le site</b> est tombé 3 heures. Chaque correction demande d'arrêter et de redéployer l'application. 12 développeurs travaillent dans le même code. Le paiement doit dialoguer avec la banque (C# / SQL Server) et le transporteur (PHP / MySQL).", "g")}
{OL(["Nommer l'architecture actuelle et relier 3 symptômes du cas à ses inconvénients. (4)",
 "Proposer une architecture microservices : liste des services, ports, gateway, Eureka, bases ; faire le schéma. (6)",
 "Expliquer comment votre proposition évite la panne du Black Friday. (2)",
 "Les échanges avec la banque et le transporteur relèvent de quelle architecture ? Proposer un protocole pour chacun et justifier. (3)",
 "Dans le service Commande, le taux de TVA et l'URL de la base doivent être lus une seule fois. Quel pattern ? Donner l'UML et le code (thread-safe). (5)"])}
{KEY("Méthode : (1) diagnostic → (2) découpage par fonction métier → (3) gateway + Eureka + une base par service → (4) protocoles justifiés → (5) pattern dans un service.")}
""")

add("V6", V, "Examen 3 — corrigé", f"""
{Q("1", "Diagnostic", "4 pts")}
{T(["Symptôme du cas", "Inconvénient du monolithe"], [["Le paiement sature → tout le site tombe", "Point de panne unique, montée en charge globale seulement"],
 ["Chaque correction = arrêt + redéploiement", "Déploiement d'un seul bloc"], ["12 développeurs dans le même code", "Code couplé, conflits, évolutions lentes"]], [50, 50], cls="t ct")}
{Q("2", "Architecture microservices", "6 pts")}
{T(["Composant", "Port", "Base / rôle"], [["Gateway", "8080", "Point d'entrée unique, routage, authentification"], ["Eureka", "8761", "Annuaire IP + port + nom"],
 ["Catalogue", "8081", "BD produits"], ["Panier", "8082", "BD paniers (ou cache : mémoire rapide)"], ["Commande", "8083", "BD commandes"], ["Paiement", "8084", "BD transactions ; appelle la banque"],
 ["Livraison", "8085", "BD expéditions ; appelle le transporteur"]], [26, 14, 60], cls="t ct")}
<div class="calc">Client → Gateway → (Eureka : où est « paiement » ?) → Service Paiement :8084 → Banque<br>Communication entre services : REST / JSON (ou messages asynchrones)</div>
{Q("3", "Black Friday", "2 pts")}
{REP("Plusieurs copies du seul service Paiement, et les pannes restent isolées.", "Montée en charge ciblée ; s'il sature quand même, catalogue et panier <b>restent disponibles</b> ; une correction ne redéploie que Paiement.")}
{Q("4", "Échanges externes", "3 pts")}
{REP("Distribuée · banque : SOAP · transporteur : REST / JSON.", "Systèmes distants, langages et bases différents. <b>SOAP</b> : contrat strict, sécurité, transactions. <b>REST / JSON</b> : léger, simple pour PHP.")}
{Q("5", "Singleton Configuration", "5 pts")}
{REP("Pattern Singleton (création), thread-safe avec synchronized.", "Mot-clé de l'énoncé : « lus une seule fois » → une seule instance de Configuration.")}
{CODE('''public class Configuration {
    private static Configuration instance;
    private final double tva;  private final String urlBase;
    private Configuration() {  // lus une fois
        tva = 0.20; urlBase = "jdbc:oracle:thin:@db:1521:xe";
    }
    public static synchronized Configuration getInstance() {
        if (instance == null) instance = new Configuration();
        return instance;
    }
    public double getTva() { return tva; }
    public String getUrlBase() { return urlBase; }
}''')}
<p class="sm">UML : Configuration (<u>− instance</u>, − tva, − urlBase, − Configuration(), <u>+ getInstance()</u>, + getTva(), + getUrlBase()) ; ServiceCommande « utilise ».</p>
""")

add("V7", V, "Examen 4 (mixte, avec la suite probable du cours) — sujet", f"""
<p class="sm">Parties III et IV seulement si le prof a enseigné Factory et Observer (voir S3 et S7). 2 h. 20 points.</p>
{H("Partie I — Cours (4 pts)")}
{OL(["Tableau comparatif monolithique / microservices sur 4 critères. (2)", "Différence entre SOAP et REST. (1)", "Différence entre architecture et design pattern. (1)"])}
{H("Partie II — Singleton « GestionnaireImpression » (6 pts)")}
<p class="sm">Tous les postes envoient leurs documents à <b>une seule file d'impression</b>. Méthodes : ajouter(String doc), imprimerTout() qui affiche « Impression : doc » pour chaque document puis vide la file.</p>
{OL(["UML. (2)", "Code thread-safe. (3)", "Affichage de : g1 = getInstance() ; g1.ajouter(\"devis\") ; g2 = getInstance() ; g2.ajouter(\"facture\") ; g1.imprimerTout() ; g2.imprimerTout(). (1)"])}
{H("Partie III — Factory (5 pts)")}
<p class="sm">L'application envoie des alertes par <b>EMAIL</b>, <b>SMS</b> ou <b>PUSH</b>. Écrire l'interface Notification, les 3 classes et NotificationFactory.creer(type). Que faire si le type est inconnu ?</p>
{H("Partie IV — Observer (5 pts)")}
<p class="sm">Quand le stock d'un article passe sous son seuil, l'<b>Acheteur</b> et le <b>Gestionnaire</b> doivent être prévenus automatiquement. Donner l'UML et le code ; affichage pour un article Clavier (stock 12, seuil 10) après sortir(5).</p>
""")

J_IMP = """public class GestionnaireImpression {
    private static GestionnaireImpression instance;
    private final List<String> file = new ArrayList<>();
    private GestionnaireImpression() { }
    public static synchronized GestionnaireImpression getInstance() {
        if (instance == null) instance = new GestionnaireImpression();
        return instance;
    }
    public synchronized void ajouter(String doc) { file.add(doc); }
    public synchronized void imprimerTout() {
        for (String d : file) System.out.println("Impression : " + d);
        file.clear();
    }
}"""

add("V8", V, "Examen 4 — corrigé", f"""
{Q("I", "Cours", "4 pts")}
{T(["Critère", "Monolithique", "Microservices"], [["Déploiement", "Tout ensemble", "Par service"], ["Panne", "Tout s'arrête", "Isolée"], ["Montée en charge", "Globale", "Ciblée"], ["Complexité", "Faible", "Élevée"]], [28, 36, 36], cls="t ct")}
{REP("I.2 · SOAP = protocole normé et strict · REST = style léger sur HTTP.", "SOAP : XML, contrat WSDL, lourd mais strict. REST : ressources + verbes, JSON, léger.")}
{REP("I.3 · Architecture = les gros blocs · design pattern = les classes.", "Architecture = organisation des <b>gros blocs</b> du système ; design pattern = solution pour organiser des <b>classes</b>.")}
{Q("II", "GestionnaireImpression", "6 pts")}
{CODE(J_IMP)}
<div class="calc">Impression : devis<br>Impression : facture       ← g1 == g2 : une seule file<br>(g2.imprimerTout() n'affiche rien : file vidée)</div>
{Q("III", "Factory", "5 pts")}
{REP("Interface + 3 classes + creer(type) ; type inconnu → IllegalArgumentException.", "Interface <b>Notification</b> { envoyer(String) } ; classes EmailNotification, SmsNotification, PushNotification ; creer(type) contient un switch qui renvoie la bonne classe (code en S3). Autre choix : une notification par défaut, à justifier.")}
{Q("IV", "Observer", "5 pts")}
{REP("Interface Observateur + Article (sujet) qui notifie ses abonnés.", "Acheteur et Gestionnaire implémentent <b>Observateur</b> { alerter(article, stock) } ; <b>Article</b> garde une List&lt;Observateur&gt;, abonner(o), et sortir(q) notifie tous les abonnés si stock &lt; seuil (code en S7B).")}
<div class="calc">clavier.sortir(5) → stock 7 &lt; 10 :<br>Acheteur : commander Clavier (7)<br>Gestionnaire : stock faible Clavier (7)</div>
<p class="sm">UML Observer : Article (sujet) 1 —— * Observateur (interface) ◁··· Acheteur, Gestionnaire.</p>
""")

# =================================================================== M mémo
add("M1", "M · Mémo par cœur", "Définitions, recette, pièges", f"""
{T(["À savoir", "Contenu"], [
 ["Monolithique", "1 projet, 1 déploiement ; panne d'un module = tout bloqué ; exemple gestion de stocks"],
 ["Microservices", "1 service par fonction, port propre (8081/8082/8083), gateway + Eureka, déploiement indépendant"],
 ["Gateway / Eureka", "Gateway = point d'entrée, routage · Eureka = annuaire IP + port + service"],
 ["Distribuée", "Serveurs distants hétérogènes via middleware / API : SOAP, REST, JSON, RMI, RPC ; exemple carte de crédit"],
 ["Design pattern", "Solution éprouvée et réutilisable · 3 familles : création, structure, comportement (GoF, 23)"],
 ["Singleton (définition)", "Une seule instance + point d'accès global ; pattern de création"],
 ["Recette (4)", "private static instance · constructeur private · public static getInstance() · if (instance == null)"],
 ["UML", "− privé, + public, static souligné, client « utilise », flèche réflexive"],
 ["Thread-safe", "synchronized · eager · holder · enum"],
 ["Usages", "Connexion BD, logger, configuration, cache, file d'impression, générateur d'identifiants"]], [24, 76])}
{H("Pièges")}
{UL(["getInstance(200, \"koko\", \"maroc\") renvoie l'objet déjà créé : les nouveaux paramètres sont <b>ignorés</b>.", "Constructeur public = pas un Singleton.",
 "Singleton de connexion : c'est la <b>connexion</b> qui doit être unique, pas seulement l'objet qui la crée.", "JSON est un <b>format</b>, pas un protocole.",
 "Eureka n'est pas la gateway.", "Ne pas mettre en Singleton un objet métier qui existe en plusieurs exemplaires (des étudiants réels)."])}
""")

add("M2", "M · Mémo par cœur", "Tous les patterns en un tableau · reconnaître le pattern", f"""
{T(["Pattern", "Famille", "Intention", "Mot-clé de l'énoncé", "Exemple stock"], [
 ["<b>Singleton</b>", "Création", "Une seule instance, accès global", "« une seule », « partagée »", "ConnexionBD"],
 ["<b>Factory</b>", "Création", "Créer sans connaître la classe concrète", "« selon le type »", "NotificationFactory"],
 ["<b>Builder</b>", "Création", "Construire étape par étape", "« beaucoup d'options »", "Commande.Builder"],
 ["<b>Adapter</b>", "Structure", "Rendre compatible une interface", "« incompatible », « API externe »", "AdaptateurPayPlus"],
 ["<b>Facade</b>", "Structure", "Interface simple devant un sous-système", "« simplifier l'accès »", "StockFacade"],
 ["<b>Decorator</b>", "Structure", "Ajouter une fonction en enveloppant", "« ajouter sans modifier »", "JournalDecorator"],
 ["<b>Observer</b>", "Comportement", "Notifier les abonnés d'un changement", "« prévenir », « s'abonner »", "Alerte de stock"],
 ["<b>Strategy</b>", "Comportement", "Algorithmes interchangeables", "« plusieurs façons de calculer »", "Remise"],
 ["<b>State</b>", "Comportement", "Comportement selon l'état", "« selon l'état / le statut »", "Commande payée / livrée"],
 ["<b>Command</b>", "Comportement", "Une demande devient un objet", "« annuler », « historique »", "Annuler une sortie"],
 ["<b>Template M.</b>", "Comportement", "Squelette fixe, étapes redéfinies", "« même déroulement »", "Rapport"],
 ["<b>DAO</b>", "Architecture", "Isoler l'accès aux données", "« séparer la base »", "ArticleDAO"],
 ["<b>MVC</b>", "Architecture", "Séparer modèle, vue, contrôleur", "« séparer l'affichage »", "Application web"]], [14, 14, 30, 24, 18], cls="t ct")}
{H("Ne pas confondre")}
{UL(["<b>Adapter</b> change l'interface · <b>Facade</b> la simplifie · <b>Decorator</b> la garde et ajoute un comportement.",
 "<b>Strategy</b> : le client choisit l'algorithme · <b>State</b> : l'objet change seul selon son état.",
 "<b>Strategy</b> = composition (interface) · <b>Template Method</b> = héritage (classe abstraite).",
 "<b>Singleton</b> = une instance · <b>Multiton</b> = une instance par clé · <b>Factory</b> = crée une nouvelle instance à chaque appel."])}
{KEY("Pour tout pattern : famille → intention → problème → participants → UML → code → avantages / inconvénients.")}
""")

# =================================================================== révision v2 : résumés x0, sujets xS, traces pas à pas
# Les pages sont ajoutées ici puis replacées (_place) au bon endroit de leur partie.


def _place(code, before=None, after=None):
    p = DOC.panels
    item = next(x for x in p if x[0] == code)
    p.remove(item)
    i = next(i for i, x in enumerate(p) if x[0] == (before or after))
    p.insert(i if before else i + 1, item)


def _archi3():
    """Les 3 architectures côte à côte."""
    b = '<path d="M174,6 L174,186 M349,6 L349,186" stroke="#000" stroke-width=".8" stroke-dasharray="3 3"/>'
    # monolithe
    b += _txt(87, 12, ["MONOLITHIQUE"], FT, True)
    for y in (68, 98, 128):
        b += f'<circle cx="12" cy="{y}" r="7" fill="#fff" stroke="#000" stroke-width="1.2"/>' + _ar(f"M20,{y} L38,{y}")
    b += '<rect x="40" y="32" width="88" height="124" fill="#efefef" stroke="#000" stroke-width="1.6"/>' + _txt(84, 44, ["1 projet"], FS, True)
    for i, m in enumerate(("Article", "Entrée", "Sortie")):
        b += _rect(84, 68 + i * 30, 70, 22, [m], "#fff", bold_first=False)
    b += _ar("M128,98 L138,98") + _rect(155, 98, 32, 32, ["BD"], "#000", "#fff")
    b += _txt(87, 176, ["1 bloc · 1 panne", "= tout bloqué"])
    # microservices
    b += _txt(262, 12, ["MICROSERVICES"], FT, True)
    b += '<circle cx="184" cy="98" r="7" fill="#fff" stroke="#000" stroke-width="1.2"/>' + _ar("M192,98 L198,98")
    b += '<ellipse cx="230" cy="98" rx="31" ry="14" fill="#000"/>' + _txt(230, 98, ["GATEWAY"], FS, True, "#fff")
    b += _rect(230, 44, 72, 30, ["EUREKA", "annuaire"], "#e6e6e6")
    b += _ar("M230,84 L230,61", dash=True)
    for i, (s, p) in enumerate((("Article", ":8081"), ("Entrée", ":8082"), ("Sortie", ":8083"))):
        y = 66 + i * 32
        b += _ar(f"M260,98 L280,{y}") + _rect(313, y, 62, 28, [s, p], "#fff")
    b += _txt(262, 176, ["1 service par fonction", "panne isolée"])
    # distribuée
    b += _txt(437, 12, ["DISTRIBUÉE"], FT, True)
    b += _rect(437, 44, 124, 28, ["Site marchand", "Java / Oracle"], "#fff")
    b += _rect(437, 96, 124, 28, ["Banque centrale", "C++ / MySQL"], "#fff")
    b += _rect(437, 148, 124, 28, ["Banque du client", "J2EE / SQL Server"], "#fff")
    b += _ar("M407,58 L407,80") + _txt(446, 72, ["SOAP · JSON"], 9.6) + _ar("M407,110 L407,132") + _txt(436, 124, ["REST"], 9.6)
    b += _txt(437, 176, ["serveurs distants · via", "middleware / API"])
    return _svg(520, 190, b)


def _gof_map():
    """Carte des 3 familles GoF ; gris = expliqué en partie S ; noir = Singleton (cœur du cours)."""
    vus = {"Factory Method", "Abstract Factory", "Builder", "Adapter", "Composite", "Decorator", "Facade", "Proxy",
           "Observer", "Strategy", "Command", "State", "Template Method", "Iterator"}
    fams = [("CRÉATION", "créer les objets", 72, 140, ["Singleton", "Factory Method", "Abstract Factory", "Builder", "Prototype"]),
            ("STRUCTURE", "assembler les classes", 222, 150, ["Adapter", "Bridge", "Composite", "Decorator", "Facade", "Flyweight", "Proxy"]),
            ("COMPORTEMENT", "faire communiquer les objets", 408, 216, ["Observer", "Strategy", "Command", "State", "Template Method", "Iterator",
                                                                          "Chain of Resp.", "Mediator", "Memento", "Visitor", "Interpreter"])]
    b = ""
    for name, role, cx, cw, pats in fams:
        b += _rect(cx, 19, cw, 32, [name, role], "#000", "#fff")
        two = len(pats) > 7
        for k, pt in enumerate(pats):
            if two:
                col, row = k // 6, k % 6
                x, w = cx - cw / 4 + col * cw / 2, cw / 2 - 4
            else:
                row, x, w = k, cx, cw - 8
            y = 50 + row * 22 + (12 if (pt != "Singleton" and name == "CRÉATION") else 0)
            if pt == "Singleton":
                b += _rect(x, y + 5, w, 30, ["Singleton", "E7 · cœur du cours"], "#000", "#fff")
            else:
                b += _rect(x, y, w, 19, [pt], "#d9d9d9" if pt in vus else "#fff", bold_first=pt in vus)
    b += _rect(260, 210, 514, 20, ["HORS GoF · patterns d'architecture : MVC · DAO (S10) · monolithe / microservices (E2 – E3)"], "#fff", dash=True)
    b += _txt(260, 234, ["gris + gras = expliqué en partie S · blanc = savoir seulement le nom et la famille (S2)"])
    return _svg(520, 242, b)


# ---------------------------------------------------------- A0
add("A0", S, "Résumé de la partie A : l'examen en un coup d'œil", f"""
{FLOW([("I. Cours", "≈ 6 pts · 30 min<br>définir, comparer, schéma"), ("II. Singleton", "≈ 8 pts · 45 min<br>UML + code + client"),
       ("III. Analyse", "≈ 6 pts · 35 min<br>affichage, erreurs, étude de cas"), ("Relecture", "10 min<br>private ? static ? affichage ?")], dark=(1,), per_row=4)}
{CALC([("Temps total", "120 min − 10 min de relecture = 110 min pour 20 pts"),
       ("Temps par point", "110 ÷ 20 = 5,5 min par point"),
       ("Partie I (6 pts)", "6 × 5,5 = 33 min → environ 30 min"),
       ("Partie II (8 pts)", "8 × 5,5 = 44 min → environ 45 min"),
       ("Partie III (6 pts)", "6 × 5,5 = 33 min → environ 35 min"),
       ("Contrôle", "30 + 45 + 35 + 10 = 120 min ✓")], "Calcul : répartir les 2 heures selon le barème")}
{RESUME(["Le support du prof = <b>3 architectures</b> (monolithique, microservices, distribuée) + le pattern <b>Singleton</b>.",
         "Ses exercices disent toujours : <b>« TAF : schéma UML + le code »</b>.",
         "Sa correction a toujours <b>3 classes</b> : classe métier, Singleton, programme client.",
         "Il peut demander <b>ce qu'affiche</b> un programme : il faut savoir faire une trace.",
         "Réponse de cours = définition → exemple du cours → avantage / inconvénient → comparaison.",
         "Le Singleton a <b>4 éléments</b> notés un par un (attribut static, constructeur privé, getInstance static, test == null)."])}
{PIEGES(["Oublier « private » devant le constructeur : on perd des points faciles.",
         "Oublier de souligner les membres static dans l'UML.",
         "Donner une définition sans l'exemple du cours (gestion de stocks, carte de crédit)."])}
<p class="sm">Détails : {REF("A1", "analyse du support")} {REF("A2", "barème et recette")}</p>
{KEY("Le cœur sûr de l'examen : 3 architectures + Singleton (UML + code + trace). Tout le reste est du bonus.")}
""")

# ---------------------------------------------------------- B0
add("B0", B, "Résumé de la partie B : objet, UML, SOLID", f"""
{FLOW([("Interface", "un contrat :<br>des méthodes sans code"), ("Classes", "plusieurs classes<br>font implements"), ("Client", "ne connaît que<br>l'interface"),
       ("Polymorphisme", "même appel,<br>résultat différent"), ("Évolution", "on ajoute une classe<br>sans modifier le client")], dark=(0,))}
<p class="sm">Ce schéma est la forme de <b>presque tous les patterns</b> (Factory, Strategy, Observer, Adapter, DAO…).</p>
{T(["Je vois en Java…", "Je dessine en UML…"], [["class A <b>extends</b> B", "trait plein + triangle vide vers B"], ["class A <b>implements</b> I", "pointillés + triangle vide vers I"],
   ["A appelle B une fois (paramètre, getInstance())", "pointillés + flèche simple (dépendance)"], ["A a un attribut de type B", "trait plein + flèche simple (association)"],
   ["private · public · static", "− · + · souligné"]], [46, 54])}
{RESUME(["Un objet = une instance d'une classe ; <b>static</b> = appartient à la classe, pas à l'objet.",
         "<b>Interface</b> = contrat ; <b>héritage</b> = « est un » ; <b>composition</b> = « a un ».",
         "<b>Polymorphisme</b> : f.aire() donne 4.0 pour un Carre(2) et 3.14… pour un Cercle(1).",
         "UML : le <b>type de trait</b> donne la relation (6 traits, 4 utiles pour les patterns).",
         "<b>SOLID</b> : S responsabilité unique · O ouvert / fermé · L Liskov · I petites interfaces · D dépendre d'abstractions.",
         "On veut un <b>couplage faible</b> et une <b>cohésion forte</b>."])}
{PIEGES(["Confondre la flèche d'héritage (trait plein) et de réalisation (pointillés).", "Une interface ne s'instancie pas : new Forme() est interdit.",
         "Losange vide = agrégation · losange plein = composition."])}
<p class="sm">{REF("B1", "notions objet")} {REF("B2", "relations UML")} {REF("B3", "SOLID")}</p>
{KEY("Formule magique : UNE interface + PLUSIEURS classes qui l'implémentent + UN client qui ne connaît que l'interface.")}
""")

# ---------------------------------------------------------- E0
add("E0", E, "Résumé de la partie E : architectures et Singleton", f"""
{_archi3()}
{FLOW([("Problème", "1 objet connexion<br>par utilisateur"), ("Constructeur", "private :<br>pas de new"), ("Attribut", "private static<br>instance = null"),
       ("getInstance()", "public static<br>if (== null) new"), ("Résultat", "1 seule instance<br>pour tous")], dark=(4,))}
{RESUME(["<b>Monolithique</b> : tout dans 1 projet sur 1 serveur ; simple, mais 1 bug bloque tous les utilisateurs.",
         "<b>Microservices</b> : 1 service par fonction (8081, 8082, 8083) ; <b>gateway</b> = porte d'entrée ; <b>Eureka</b> = annuaire IP + port.",
         "<b>Distribuée</b> : serveurs distants de langages différents ; ils parlent via middleware / API (SOAP, REST, JSON, RMI, RPC).",
         "Choisir = taille du projet, équipe, charge, systèmes externes (tableau noté en E12).",
         "<b>Design pattern</b> = solution éprouvée et réutilisable ; 3 familles GoF : création, structure, comportement.",
         "<b>Singleton</b> (création) : une seule instance + un point d'accès global.",
         "Plusieurs threads : protéger getInstance() (synchronized, holder, enum, double-checked locking)."])}
{PIEGES(["Eureka n'est pas la gateway.", "JSON est un format, pas un protocole.", "getInstance(200, …) après getInstance(100, …) : les nouveaux paramètres sont ignorés."])}
<p class="sm">{REF("E2", "monolithe")} {REF("E3", "microservices")} {REF("E4", "distribuée")} {REF("E8", "code Singleton")} {REF("E10", "traces")} {REF("E11", "threads")} {REF("E12", "choisir")}</p>
{KEY("Architecture = organiser les GROS BLOCS · Design pattern = organiser les CLASSES dans un bloc.")}
""")

J_DCL = """public class Singleton {
    // volatile : tous les threads voient la même valeur
    private static volatile Singleton instance;
    private Singleton() { }
    public static Singleton getInstance() {
        if (instance == null) {  // 1er test, SANS verrou (rapide)
            synchronized (Singleton.class) {         // verrou seulement au début
                if (instance == null) {              // 2e test, SOUS verrou
                    instance = new Singleton();
                }
            }
        }
        return instance;
    }
}"""

J_COMPTEUR = """public class Compteur {
    private static Compteur instance;
    private int valeur = 0;
    private Compteur() { }
    public static Compteur getInstance() {
        if (instance == null) instance = new Compteur();
        return instance;
    }
    public int incrementer() { return ++valeur; }
}
Compteur c1 = Compteur.getInstance();   Compteur c2 = Compteur.getInstance();
System.out.println(c1.incrementer());   // ?
System.out.println(c2.incrementer());   // ?
System.out.println(c1.incrementer());   // ?"""

add("E10", E, "Traces pas à pas : getInstance, == et compteur", f"""
{CLAIR("Une <b>trace</b>, c'est suivre le programme <b>ligne par ligne</b> en notant la valeur de l'attribut static avant et après. C'est la méthode pour toutes les questions « que s'affiche-t-il ? ».")}
{CALC([("État initial", "objSing = null (aucun objet en mémoire)"),
       ("s1 = getInstance()", "test objSing == null → VRAI → affiche « la premiere etape de creation objet » → new → objSing = @A"),
       ("s2 = getInstance()", "test objSing == null → FAUX → affiche « objet deja creer » → renvoie @A"),
       ("s1 == s2", "== compare les RÉFÉRENCES : @A == @A → true"),
       ("Bilan", "2 appels · 1 seul new · 1 seul objet en mémoire")], "Trace 1 — le programme Prog du cours (E8)")}
{CODE(J_COMPTEUR)}
{T(["Appel", "instance", "valeur avant", "valeur après", "Affiché"], [
   ["c1.incrementer()", "@A", "0", "1", "1"], ["c2.incrementer()", "@A (c2 == c1)", "1", "2", "2"], ["c1.incrementer()", "@A", "2", "3", "3"]], [26, 22, 16, 16, 20], cls="t ct")}
{T(["Comparaison", "Avec Singleton", "Sans Singleton (2 new Compteur())"], [["Objets en mémoire", "1", "2"], ["Affichage", "1, 2, 3", "1, 1, 2 (chacun son compteur)"],
   ["Conséquence", "numéros uniques", "numéros en double"]], [30, 30, 40])}
{H("Méthode de trace en 4 colonnes")}
{OL(["Écris une ligne par instruction du main.", "Colonne « avant » : valeur de l'attribut static (null ou @A).", "Colonne « test » : == null vrai ou faux → quel message ?", "Colonne « après » : nouvelle valeur ; les paramètres d'un 2e appel sont ignorés."])}
{KEY("À appliquer seul sur : TS1 (Etudiant), GS1 (tickets), VS1 (Produit), VS2 (Logger).")}
""")

add("E11", E, "Multithread : la course et le double-checked locking", f"""
{CLAIR("2 threads (exécutions en parallèle) appellent getInstance() <b>en même temps</b> : sans protection, ils peuvent créer <b>deux objets</b>.")}
{CALC([("t1 · Thread A", "teste instance == null → VRAI … puis A est mis en pause"),
       ("t2 · Thread B", "teste instance == null → VRAI (A n'a encore rien créé)"),
       ("t3 · Thread B", "new → instance = @1 → B reçoit @1"),
       ("t4 · Thread A", "reprend APRÈS le test → new → instance = @2 → A reçoit @2"),
       ("Résultat", "2 objets créés · A == B → false · ce n'est plus un Singleton")], "Scénario 1 — sans protection (le problème de E9)")}
{CALC([("t1 · Thread A", "prend le verrou (synchronized) → teste null → VRAI → new → @1"),
       ("t2 · Thread B", "veut entrer → verrou pris → ATTEND"),
       ("t3 · Thread A", "rend le verrou, reçoit @1"),
       ("t4 · Thread B", "entre → teste null → FAUX → reçoit @1"),
       ("Résultat", "1 seul objet · A == B → true · mais verrou à CHAQUE appel (lent)")], "Scénario 2 — public static synchronized getInstance()")}
{T(["", "Sans protection", "synchronized"], [["Objets créés", "parfois 2", "toujours 1"], ["A == B", "parfois false", "true"], ["Coût", "aucun", "verrou à chaque appel"]], [30, 35, 35])}
{KEY("Un verrou (synchronized) = un seul thread à la fois dans getInstance(). C'est la réponse simple et sûre à l'examen.")}
<p class="sm">Suite : double-checked locking et compteur partagé → {REF("E11B", "multithread (suite)")}</p>
""")

add("E11B", E, "Multithread : double-checked locking, compteur (suite)", f"""
{CLAIR("Le <b>double-checked locking</b> (double vérification) garde la sûreté de synchronized, mais ne prend le verrou qu'au <b>début</b>, tant que l'objet n'existe pas encore.")}
{CODE(J_DCL)}
{CALC([("1er appel (A et B)", "1er test null → VRAI pour les deux → ils arrivent au verrou"),
       ("A entre", "2e test null → VRAI → new → @1 → sort"),
       ("B entre", "2e test null → FAUX (A a créé) → pas de new → @1"),
       ("Appels suivants", "1er test null → FAUX → return @1 sans verrou (rapide)")], "Scénario 3 — double-checked locking : verrou seulement au début")}
{CALC([("Avant", "compteur = 4"), ("A et B lisent", "les deux lisent 4"), ("Les deux ajoutent 1", "4 + 1 = 5 et 4 + 1 = 5"),
       ("Les deux écrivent", "compteur = 5 · deux clients ont le ticket 5 (doublon)"), ("Avec synchronized", "A : 4 → 5, puis B : 5 → 6 · tickets 5 et 6")], "Scénario 4 — ++compteur n'est pas atomique (TP 2)")}
{KEY("Sans « volatile », le double-checked locking n'est pas sûr en Java. Version simple pour l'examen : synchronized ; version élégante : holder ou enum (E9).")}
""")

add("E12", E, "Choisir une architecture : tableau de critères notés", f"""
{CLAIR("Pour une étude de cas, on ne choisit pas « au feeling ». On fait un <b>tableau</b> : critères tirés de l'énoncé, un <b>poids</b> pour chaque critère, une <b>note</b> pour chaque architecture, puis on <b>multiplie</b> et on <b>additionne</b>.")}
{FLOW([("1. Critères", "relever dans<br>l'énoncé"), ("2. Poids", "1 = peu important<br>3 = très important"), ("3. Notes", "0 = mauvais · 1 = moyen<br>2 = bon"),
       ("4. Calcul", "poids × note<br>puis somme"), ("5. Conclure", "la plus haute<br>+ justifier")], dark=(3,))}
<p class="sm"><b>Exemple</b> : la gestion de stocks du cours <b>au départ</b> : 3 utilisateurs, 1 développeur, délai court, aucun système externe.</p>
{T(["Critère", "Poids", "Mono.", "Micro.", "Distr."], [
   ["Simplicité de développement et déploiement", "3", "2", "0", "0"], ["Coût et délai faibles", "3", "2", "0", "0"],
   ["Isolation des pannes", "1", "0", "2", "1"], ["Montée en charge ciblée", "1", "0", "2", "1"],
   ["Plusieurs équipes indépendantes", "1", "0", "2", "1"], ["Échanges avec d'autres systèmes", "1", "0", "1", "2"]], [44, 14, 14, 14, 14], cls="t ct")}
{CALC([("Monolithique", "3×2 + 3×2 + 1×0 + 1×0 + 1×0 + 1×0 = 6 + 6 = <b>12</b>"),
       ("Microservices", "3×0 + 3×0 + 1×2 + 1×2 + 1×2 + 1×1 = 2 + 2 + 2 + 1 = <b>7</b>"),
       ("Distribuée", "3×0 + 3×0 + 1×1 + 1×1 + 1×1 + 1×2 = 1 + 1 + 1 + 2 = <b>5</b>"),
       ("Conclusion", "12 &gt; 7 &gt; 5 → monolithique : petite appli, petite équipe, délai court")], "Calcul du score de chaque architecture")}
{H("À toi (sans réponse ici)")}
{OL(["Refais le tableau pour la gestion de stocks à <b>300 utilisateurs</b> (TP 5) : quels poids augmentent ? quelle architecture gagne ? → corrigé G5.",
     "Refais-le pour <b>ShopNow</b> (VS3) : pannes au Black Friday, 12 développeurs, banque et transporteur externes → corrigé V6."])}
{KEY("À l'examen, ce tableau (même rapide, au brouillon) donne une justification claire : « je choisis X car il a le meilleur score sur les critères importants de l'énoncé ».")}
""")

# ---------------------------------------------------------- T0, TS1, TS2
add("T0", T_, "Résumé de la partie T : les 2 exercices du cours", f"""
{_uml_singleton()}
{FLOW([("Lire", "classe, attributs,<br>méthodes demandés"), ("UML", "3 compartiments<br>static souligné"), ("Code", "les 4 éléments<br>du Singleton"),
       ("Client", "Prog avec<br>2 getInstance()"), ("Trace", "affichage<br>ligne par ligne")], dark=(2,))}
{T(["Exercice", "Sujet", "Corrigé", "Ce qu'on apprend"], [
   ["1 · Etudiant", REF("TS1", "sujet"), REF("T1"), "Singleton avec paramètres ; un 2e appel ignore les nouveaux paramètres"],
   ["2 · Oracle", REF("TS1", "sujet"), REF("T2"), "Singleton + classe de connexion JDBC (3 classes)"],
   ["2 bis · critique", REF("TS2", "sujet"), REF("T3"), "L'objet est unique, mais pas la connexion : améliorer"]], [18, 22, 22, 38], cls="t ct")}
{RESUME(["Consigne du prof : <b>schéma UML + code</b> ; la correction a 3 classes.",
         "Etudiant : <b>private static Etudiant etd = null</b> ; constructeur privé à 3 paramètres.",
         "getInstance(m, n, a) : crée seulement si etd == null ; sinon affiche « objet deja creer ».",
         "Oracle : Class.forName(pilote) puis DriverManager.getConnection(url, user, mdp) ; 2 exceptions à attraper.",
         "Amélioration : ouvrir la connexion <b>une fois</b> dans le constructeur privé + synchronized."])}
{PIEGES(["Écrire « Etudiant e = new Etudiant(…) » dans le client.", "Oublier ClassNotFoundException et SQLException.", "Écrire le mot de passe en clair (dire qu'on le mettrait en configuration)."])}
{KEY("Fais d'abord TS1 et TS2 seul, au brouillon. Ensuite seulement, compare avec T1, T2, T3.")}
""")

add("TS1", T_, "Sujet — exercices 1 et 2 du cours (sans réponse)", f"""
{SUJET("Exercices du cours · durée conseillée 45 min · noté sur 20",
  Q("Exercice 1", "Singleton « Etudiant »", "10 pts")
  + '<p class="sm">Écrire un programme en utilisant le design pattern Singleton d\'une classe <b>Etudiant</b>. Attributs : <b>mat</b> (int), <b>nom</b> (String), <b>adr</b> (String). Méthode : <b>afficher()</b>. Le Singleton affiche « creation objet » au 1er appel, puis « objet deja creer ».</p>'
  + OL(["Donner le schéma UML (classe Etudiant + classe Prog). (3 pts)", "Écrire le code Java de la classe Etudiant. (4 pts)",
        "Écrire Prog : e1 = getInstance(100, \"toto\", \"usa\") ; e1.afficher() ; e2 = getInstance(200, \"koko\", \"maroc\") ; e2.afficher(). Donner l'affichage exact. (3 pts)"])
  + Q("Exercice 2", "Singleton de connexion Oracle", "10 pts")
  + '<p class="sm">Écrire un programme en utilisant le DP Singleton pour se connecter à une base Oracle (URL jdbc:oracle:thin:@localhost:1521:xe, utilisateur system). Afficher « err pilote » ou « err de connexion » en cas d\'erreur.</p>'
  + OL(["TAF 1 : le schéma UML. (4 pts)", "TAF 2 : le code (classe de connexion, classe Singleton, programme client qui demande 2 fois l'instance). (6 pts)"]))}
{METHODE(["Ex. 1 · UML : 3 compartiments (nom · attributs · méthodes) ; − privé, + public, static souligné ; flèche « utilise » et flèche réflexive → E7.",
          "Ex. 1 · code : suis la recette des 4 éléments dans l'ordre (attribut static, constructeur privé, getInstance static, test == null) → A2.",
          "Ex. 1 · affichage : fais la trace en 4 colonnes de E10. Question à te poser : au 2e appel, le test == null est-il vrai ou faux ? Que deviennent 200, koko, maroc ?",
          "Ex. 2 : sépare en 3 rôles : qui OUVRE la connexion ? qui GARANTIT l'unicité ? qui APPELLE ? Puis 1 classe par rôle.",
          "Ex. 2 · JDBC : 2 étapes (charger le pilote, obtenir la connexion) et 2 exceptions possibles.",
          "Relecture : constructeur private ? membres static soulignés ? client sans « new » ?"])}
<p class="sm">{REF("T1", "corrigé ex. 1")} {REF("T2", "corrigé ex. 2")}</p>
""")

add("TS2", T_, "Sujet — critiquer la correction Oracle du cours", f"""
<p class="sm">À faire <b>après</b> TS1. Voici la correction donnée en cours pour l'exercice 2.</p>
{SUJET("Analyse de code · durée conseillée 30 min · noté sur 10",
  CODE(J_ORA_PROF)
  + OL(["Donner l'affichage du programme si le pilote et la base sont disponibles. (2 pts)",
        "Combien d'objets Singleton sont créés ? Combien de connexions à la base sont ouvertes ? Justifier. (2 pts)",
        "Relever au moins 4 défauts de ce code (unicité, encapsulation, threads, sécurité). (4 pts)",
        "Réécrire une classe ConnexionBD correcte où c'est la connexion elle-même qui est unique. (2 pts)"]))}
{METHODE(["Q1 : trace de progconn ligne par ligne (méthode E10) ; seuls les println comptent.",
          "Q2 : compte séparément les « new Singleton() » et les appels à conn() : chaque getConnection() fait quoi ?",
          "Q3 : vérifie la recette (A2) sur la classe Singleton : les 4 éléments sont-ils tous là ? Puis regarde les mots public static, le mot de passe, et le cas de 2 threads (E11).",
          "Q4 : où placer l'ouverture de la connexion pour qu'elle ne se fasse qu'une fois ? Quelle méthode renvoie la connexion ?"])}
<p class="sm">{REF("T2", "correction du cours")} {REF("T3", "corrigé de la critique")}</p>
""")

# ---------------------------------------------------------- G0, GS1-GS3
add("G0", G, "Résumé de la partie G : 6 TP pour s'entraîner", f"""
{FLOW([("1. Lire", "souligner les mots<br>« une seule », « partagé »"), ("2. Nommer", "quel pattern ?<br>quelle architecture ?"), ("3. Dessiner", "UML ou schéma<br>d'architecture"),
       ("4. Écrire", "code Java<br>ou tableau"), ("5. Tracer", "affichage ou<br>parcours requête"), ("6. Justifier", "1 phrase :<br>pourquoi ce choix")], dark=(1,), per_row=3)}
{T(["TP", "Thème", "Compétence travaillée", "Sujet", "Corrigé"], [
   ["1", "Journal (logger)", "Singleton thread-safe, liste partagée", REF("GS1", "sujet"), REF("G1")],
   ["2", "GenerateurTicket", "Compteur partagé, synchronized", REF("GS1", "sujet"), REF("G2")],
   ["3", "Configuration", "Idiome holder, lecture unique", REF("GS2", "sujet"), REF("G3")],
   ["4", "Erreurs + Multiton", "Trouver ce qui casse le Singleton", REF("GS2", "sujet"), REF("G4")],
   ["5", "Monolithe → microservices", "Étude de cas, gateway, Eureka", REF("GS3", "sujet"), REF("G5")],
   ["6", "Paiement distribué", "Protocoles SOAP / REST, risques", REF("GS3", "sujet"), REF("G6")]], [6, 22, 32, 20, 20], cls="t ct")}
{RESUME(["Mots « un seul », « partagé », « lu une fois », « unique » → <b>Singleton</b>.",
         "Accès en même temps (guichets, serveur web) → <b>synchronized</b> ou holder.",
         "« Une instance par base / par clé » → variante <b>Multiton</b> (Map).",
         "« Tout le monde est bloqué », « tout redéployer » → c'est un <b>monolithe</b> → proposer des microservices.",
         "Systèmes d'autres entreprises, autres langages → <b>distribuée</b> + protocole justifié."])}
{KEY("Règle : sujet GS d'abord (chrono), corrigé G ensuite. Note tes erreurs dans la marge et refais le TP 2 jours plus tard.")}
""")

J_GUICHET = """public class Guichet {
    private final String nom;
    public Guichet(String nom) { this.nom = nom; }
    public void servir() {
        int t = GenerateurTicket.getInstance().suivant();
        System.out.println(nom + " : ticket " + t);
    }
}
public class Prog {
    public static void main(String[] a) {
        Guichet g1 = new Guichet("Guichet 1"), g2 = new Guichet("Guichet 2");
        g1.servir(); g1.servir(); g2.servir(); g1.servir();
    }
}"""

add("GS1", G, "Sujets TP 1 et TP 2 (sans réponse)", f"""
{SUJET("TP 1 · Singleton « Journal » · 30 min · /10",
  '<p class="sm">L\'application de gestion de stocks doit écrire tous ses événements dans <b>un seul journal</b> partagé par tous les modules (Article, Entrée, Sortie).</p>'
  + OL(["Justifier le choix du Singleton. (2)", "Schéma UML. (2)", "Code de Journal (log(msg) numérote les lignes [1], [2]…, afficher()) thread-safe. (4)",
        "Programme de test : log(\"Connexion de u1\") puis log(\"Sortie de stock : article 12\") avec deux appels à getInstance(), afficher(), puis afficher j == Journal.getInstance(). Donner l'affichage. (2)"]))}
{METHODE(["Q1 : imagine 3 journaux (un par module) : où seraient les messages ? dans quel ordre ?",
          "Q2-3 : recette du Singleton (A2) + un attribut List&lt;String&gt; ; « thread-safe » → E9 / E11.",
          "Q4 : trace (E10) ; la numérotation dépend de la taille de la liste au moment du log."])}
{SUJET("TP 2 · Singleton « GenerateurTicket » · 30 min · /10",
  '<p class="sm">Une agence a plusieurs guichets. Chaque client reçoit un <b>numéro de ticket unique</b>. Le générateur a une méthode suivant() qui renvoie le numéro suivant.</p>'
  + CODE(J_GUICHET)
  + OL(["Que se passe-t-il si chaque guichet crée son propre générateur ? (2)", "Écrire GenerateurTicket en Singleton avec suivant(). (4)",
        "Donner l'affichage du programme. (2)", "Pourquoi suivant() doit-elle être synchronized ? (2)"]))}
{METHODE(["Q1 : fais la trace avec 2 compteurs séparés (comparaison « sans Singleton » de E10).",
          "Q3 : tableau Appel · compteur avant · après · affiché ; g1 et g2 utilisent-ils le même générateur ?",
          "Q4 : décompose ++compteur en 3 étapes et rejoue 2 guichets en même temps (scénario 4 de E11B)."])}
<p class="sm">{REF("G1", "corrigé TP 1")} {REF("G2", "corrigé TP 2")}</p>
""")

J_CONF_MAIN = """public static void main(String[] a) {
    System.out.println("Démarrage");
    double prix = 100 * (1
        + Integer.parseInt(Configuration.getInstance().get("tva")) / 100.0);
    System.out.println("Prix TTC : " + prix);
    System.out.println(Configuration.getInstance().get("db.url"));
}"""

J_MULTI_CLIENT = """ConnexionBase a = ConnexionBase.getInstance("STOCK");
ConnexionBase b = ConnexionBase.getInstance("RH");
ConnexionBase c = ConnexionBase.getInstance("STOCK");
System.out.println((a == c) + " " + (a == b));"""

add("GS2", G, "Sujets TP 3 et TP 4 (sans réponse)", f"""
{SUJET("TP 3 · Singleton « Configuration » (holder) · 30 min · /10",
  '<p class="sm">Les paramètres sont lus dans un fichier : <b>db.url</b> = jdbc:oracle:thin:@localhost:1521:xe et <b>tva</b> = 20. La lecture est coûteuse et doit se faire <b>une seule fois</b>, au premier besoin. Le constructeur affiche « Lecture du fichier de configuration ».</p>'
  + CODE(J_CONF_MAIN)
  + OL(["Écrire Configuration avec l'idiome « holder » et une méthode get(cle). (5)", "Donner l'affichage du main ci-dessus (calcul du prix compris). (3)", "Comparer avec la version synchronized. (2)"]))}
{METHODE(["Q1 : holder = classe interne static qui contient l'instance (E9, version 3).",
          "Q2 : la classe interne est-elle chargée avant ou après « Démarrage » ? Calcule 100 × (1 + 20 / 100,0).",
          "Q3 : compare 4 critères : thread-safe, coût d'un appel, moment de création, lisibilité."])}
{SUJET("TP 4 · Trouver les erreurs + Multiton · 30 min · /10",
  '<p class="sm"><b>A.</b> Pour chaque code, dire pourquoi ce n\'est <b>pas</b> un Singleton correct et corriger. (5)</p>'
  + T(["Code", "Erreur", "Correction"], [["public Etudiant() { } + getInstance()", "", ""], ["private Etudiant etd; (sans static)", "", ""],
        ["public Etudiant getInstance() (sans static)", "", ""], ["return new Etudiant(); (sans if)", "", ""],
        ["if (etd == null) etd = new …; (sans synchronized, serveur web)", "", ""]], [58, 21, 21], cls="t ct")
  + '<p class="sm"><b>B.</b> L\'entreprise a deux bases, STOCK et RH. On veut <b>une seule connexion par base</b> (pas une seule au total). Le constructeur affiche « Ouverture de » + nomBase. Proposer une adaptation du Singleton et donner l\'affichage de : (5)</p>'
  + CODE(J_MULTI_CLIENT))}
{METHODE(["A : pour chaque ligne, quel élément de la recette (A2) manque ou est faux ? (tableau E8)",
          "B : associe chaque clé (nom de base) à une instance. Trace : combien de « Ouverture » ?"])}
<p class="sm">{REF("G3", "corrigé TP 3")} {REF("G4", "corrigé TP 4")}</p>
""")

add("GS3", G, "Sujets TP 5 et TP 6 : études de cas (sans réponse)", f"""
{SUJET("TP 5 · Du monolithe aux microservices · 45 min · /10",
  '<p class="sm">L\'application de gestion de stocks du cours (Article, Entrée, Sortie, une BD, un serveur) a maintenant <b>300 utilisateurs</b> ; chaque bug bloque tout le monde et chaque correction impose de tout redéployer.</p>'
  + OL(["Identifier l'architecture et ses 3 problèmes. (2)", "Proposer une architecture microservices : services, ports, gateway, Eureka, bases. (3)",
        "Décrire le parcours de la requête de u2 (nouvelle entrée). (2)", "Que se passe-t-il si le service Sortie tombe ? (1)", "Citer 2 inconvénients du nouveau choix. (2)"]))}
{METHODE(["Q1 : chaque phrase du cas (« bloque tout le monde », « tout redéployer ») = 1 inconvénient du tableau E2.",
          "Q2 : 1 service par module, 1 port chacun, puis gateway, Eureka, une BD par service ; dessine comme E3. Tu peux valider par le tableau noté E12.",
          "Q3 : numérote les étapes : qui reçoit ? qui donne l'adresse ? qui traite ? comment revient la réponse ?",
          "Q4-5 : relis les avantages / inconvénients des microservices (E3)."])}
{SUJET("TP 6 · Architecture distribuée de paiement · 45 min · /10",
  '<p class="sm">Une librairie en ligne (Java / PostgreSQL) veut accepter le paiement par carte. Elle doit interroger un <b>centre monétique</b> (C# / SQL Server) qui interroge la <b>banque du client</b> (COBOL / DB2).</p>'
  + OL(["Quel type d'architecture ? (1)", "Schéma avec les protocoles. (3)", "Justifier SOAP ou REST pour chaque lien. (2)",
        "Où placer un Singleton côté librairie ? (2)", "2 risques et leurs parades. (2)"]))}
{METHODE(["Q1-2 : même structure que l'exemple de la carte de crédit du cours (E4) : 3 systèmes, 2 liens.",
          "Q3 : pour chaque lien, demande-toi : contrat strict et sécurité bancaire, ou léger et simple ? (tableau E4)",
          "Q4 : quel objet doit être créé une fois et partagé par toutes les commandes ? (G0 : mots « un seul », « partagé »)",
          "Q5 : pense au réseau, au double envoi, et aux données de carte."])}
<p class="sm">{REF("G5", "corrigé TP 5")} {REF("G6", "corrigé TP 6")}</p>
""")

# ---------------------------------------------------------- S0
add("S0", SP, "Résumé de la partie S : la carte des patterns", f"""
{_gof_map()}
{RESUME(["Pour expliquer un pattern : famille → intention → problème → solution → participants → UML → code → conséquences (S1).",
         "<b>Création</b> : Singleton (une instance), Factory (créer selon le type), Builder (étape par étape).",
         "<b>Structure</b> : Adapter (change l'interface), Facade (simplifie), Decorator (ajoute en enveloppant).",
         "<b>Comportement</b> : Observer (prévenir les abonnés), Strategy (changer d'algorithme), State (selon l'état).",
         "<b>Architecture</b> : DAO (isole le SQL), MVC (sépare vue, contrôleur, modèle).",
         "Presque tous = interface + classes concrètes + client (B0)."])}
{PIEGES(["Adapter ≠ Facade ≠ Decorator.", "Strategy (le client choisit) ≠ State (l'objet change seul).", "Template Method = héritage · Strategy = composition.", "Ne pas oublier de donner la FAMILLE."])}
<p class="sm">{REF("S1", "fiche type")} {REF("S2", "23 patterns")} {REF("S3", "Factory")} {REF("S5", "Adapter")} {REF("S7", "Observer")} {REF("S8", "Strategy")} {REF("S10", "DAO / MVC")}</p>
{KEY("Le support « Dpattern1 » ne contient que le Singleton : cette partie est un complément si d'autres patterns ont été vus en séance.")}
""")

# ---------------------------------------------------------- V0, VS1-VS4
add("V0", V, "Résumé de la partie V : 4 examens blancs", f"""
{FLOW([("Lire", "tout le sujet<br>5 min"), ("Cours", "points faciles<br>d'abord"), ("Singleton", "UML + code<br>+ trace"),
       ("Cas / analyse", "méthode<br>pas à pas"), ("Relire", "private · static<br>affichage")], dark=(2,))}
{T(["Examen", "Type", "Contenu", "Sujet", "Corrigé"], [
   ["1", "Classique", "Cours + Singleton « Produit »", REF("VS1", "sujet"), REF("V2")],
   ["2", "Analyse de code", "Vrai / faux, Logger défectueux, ConnexionMySQL", REF("VS2", "sujet"), REF("V4")],
   ["3", "Étude de cas", "ShopNow : monolithe → microservices + distribué", REF("VS3", "sujet"), REF("V6")],
   ["4", "Mixte", "Cours, file d'impression, Factory, Observer", REF("VS4", "sujet"), REF("V8")]], [10, 18, 32, 20, 20], cls="t ct")}
{RESUME(["Fais chaque sujet en <b>2 heures</b>, sans regarder le cours, puis corrige-toi avec le barème.",
         "Les pages VS sont les <b>sujets seuls</b> + une méthode (indices, pas de réponse).",
         "Chaque sujet VS est suivi directement de son corrigé (V2, V4, V6, V8).",
         "Barème : I cours ≈ 6 pts · II Singleton ≈ 8 pts · III analyse / cas ≈ 6 pts (calcul du temps en A0).",
         "Après correction : écris en marge chaque erreur et la page du cours qui l'explique."])}
{PIEGES(["Lire le corrigé avant d'avoir fini : on croit savoir, mais on ne sait pas l'écrire.", "Sauter la trace d'affichage : ce sont des points faciles."])}
{KEY("Ordre conseillé : VS1 → V2, puis VS2 → V4, puis VS3 → V6, puis VS4 → V8. Un examen par demi-journée.")}
""")

add("VS1", V, "Sujet — examen 1 (classique)", f"""
{SUJET("Examen 1 · Architecture logicielle et design patterns · durée 2 h · 20 points · documents interdits",
  H("Partie I — Questions de cours (6 pts)")
  + OL(["Définir l'architecture monolithique et illustrer son principal inconvénient avec l'exemple de la gestion de stocks. (2)",
        "Dans une architecture microservices, quel est le rôle de la gateway et celui d'Eureka ? (2)", "Citer 4 moyens de communication d'une architecture distribuée. (1)",
        "Qu'est-ce qu'un design pattern ? Citer ses 3 familles. (1)"])
  + H("Partie II — Singleton « Produit » (14 pts)")
  + '<p class="sm">Une classe <b>Produit</b> possède les attributs <b>code</b> (int), <b>libelle</b> (String), <b>prix</b> (double) et une méthode <b>afficher()</b>.</p>'
  + OL(["Donner le schéma UML (classe Produit en Singleton + classe Prog). (3)", "Écrire le code Java de la classe Produit. (6)",
        "Écrire Prog qui obtient p1 avec (1, \"PC\", 8000) puis p2 avec (2, \"Ecran\", 1500) et appelle afficher() sur les deux. Donner l'affichage. (3)",
        "Pourquoi le constructeur est-il privé ? Pourquoi l'attribut d'instance est-il static ? (2)"]))}
{METHODE(["I.1 : plan en 4 lignes : définition → exemple du cours → inconvénient → comparaison (A2, E2).",
          "I.2 : sépare deux questions : QUI reçoit la requête ? OÙ se trouve le service ? (E3).",
          "I.3-4 : listes apprises par cœur (E4, E6, mémo M1).",
          "II.1 : 2 classes ; − / + ; static souligné ; flèche « utilise » + flèche réflexive (E7).",
          "II.2 : recette des 4 éléments dans l'ordre, puis afficher() (A2).",
          "II.3 : trace en 4 colonnes (E10) : au 2e appel, quelles valeurs sont affichées ? Attention au type double à l'affichage.",
          "II.4 : utilise le tableau « Si on l'oublie… » (E8)."])}
<p class="sm">{REF("V2")}</p>
""")

add("VS2", V, "Sujet — examen 2 (analyse de code)", f"""
{SUJET("Examen 2 · Architecture logicielle et design patterns · durée 2 h · 20 points",
  H("Partie I — Vrai ou faux, justifier (5 pts)")
  + OL(["Dans un monolithe, chaque module peut être redéployé séparément.", "Eureka reçoit les requêtes des utilisateurs et les transmet aux services.",
        "JSON est un protocole de communication comme SOAP.", "RMI permet d'appeler des méthodes d'objets Java distants.", "Le Singleton est un pattern de structure."])
  + H("Partie II — Analyse de code (9 pts)") + CODE(J_EX2)
  + OL(["Donner l'affichage exact du programme. (3)", "Ce code respecte-t-il le Singleton ? Expliquer le défaut. (2)", "Corriger la classe Logger. (2)",
        "Deux requêtes web appellent getInstance() exactement en même temps alors que log vaut null. Que peut-il arriver ? Proposer 2 solutions. (2)"])
  + H("Partie III — Connexion à la base (6 pts)")
  + '<p class="sm">Écrire une classe <b>ConnexionMySQL</b> Singleton qui ouvre <b>une seule</b> connexion JDBC (jdbc:mysql://localhost:3306/stock) et la renvoie par getConnection(). Donner le schéma UML et un client qui l\'utilise deux fois.</p>')}
{METHODE(["I : repère le mot douteux (« séparément », « reçoit », « protocole », « structure ») → lexique L1 / L2.",
          "II.1 : trace ligne par ligne ; compte les exécutions du constructeur ; == compare des références (E10).",
          "II.2-3 : vérifie les 4 éléments de la recette (A2) : lequel est faux ?",
          "II.4 : rejoue le scénario 1 de E11 ; cite 2 versions sûres de E9.",
          "III : même idée que l'amélioration T3 (connexion ouverte dans le constructeur privé), avec l'URL MySQL."])}
<p class="sm">{REF("V4")}</p>
""")

add("VS3", V, "Sujet — examen 3 (étude de cas ShopNow)", f"""
{SUJET("Examen 3 · Architecture logicielle et design patterns · durée 2 h · 20 points",
  '<p class="sm"><b>Cas « ShopNow »</b> — ShopNow vend en ligne.</p>'
  + UL(["Son application est un seul projet Java : <b>catalogue, panier, commande, paiement, livraison</b>, une base Oracle, un serveur.",
        "Lors du Black Friday, le paiement a saturé et <b>tout le site</b> est tombé 3 heures.",
        "Chaque correction demande d'arrêter et de redéployer l'application.", "12 développeurs travaillent dans le même code.",
        "Le paiement doit dialoguer avec la banque (C# / SQL Server) et le transporteur (PHP / MySQL)."])
  + OL(["Nommer l'architecture actuelle et relier 3 symptômes du cas à ses inconvénients. (4)",
        "Proposer une architecture microservices : liste des services, ports, gateway, Eureka, bases ; faire le schéma. (6)",
        "Expliquer comment votre proposition évite la panne du Black Friday. (2)",
        "Les échanges avec la banque et le transporteur relèvent de quelle architecture ? Proposer un protocole pour chacun et justifier. (3)",
        "Dans le service Commande, le taux de TVA et l'URL de la base doivent être lus une seule fois. Quel pattern ? Donner l'UML et le code (thread-safe). (5)"]))}
{METHODE(["Q1 : souligne dans le texte les phrases-symptômes, puis associe chacune à une ligne du tableau d'inconvénients (E2).",
          "Q2 : un service par mot métier du texte ; un port chacun à partir de 8081 ; puis gateway, Eureka, une BD par service ; schéma comme E3. Vérifie ton choix avec le tableau noté E12.",
          "Q3 : relis les avantages des microservices (E3) : lesquels répondent à « le paiement a saturé » et à « tout le site est tombé » ?",
          "Q4 : langages et bases différents, entreprises externes → quelle architecture (E4) ? Pour le protocole : contrat strict et sécurité, ou léger et simple ? (E4, TP 6)",
          "Q5 : « lu une seule fois » + « partagé » → mot-clé du pattern (M2) ; thread-safe → E9 ; UML → E7."])}
{KEY("Méthode : (1) diagnostic → (2) découpage par fonction métier → (3) gateway + Eureka + une base par service → (4) protocoles justifiés → (5) pattern dans un service.")}
<p class="sm">{REF("V6")}</p>
""")

add("VS4", V, "Sujet — examen 4 (mixte)", f"""
{SUJET("Examen 4 · Architecture logicielle et design patterns · durée 2 h · 20 points",
  '<p class="sm">Parties III et IV seulement si le prof a enseigné Factory et Observer (voir S3 et S7).</p>'
  + H("Partie I — Cours (4 pts)")
  + OL(["Tableau comparatif monolithique / microservices sur 4 critères. (2)", "Différence entre SOAP et REST. (1)", "Différence entre architecture et design pattern. (1)"])
  + H("Partie II — Singleton « GestionnaireImpression » (6 pts)")
  + '<p class="sm">Tous les postes envoient leurs documents à <b>une seule file d\'impression</b>. Méthodes : ajouter(String doc), imprimerTout() qui affiche « Impression : doc » pour chaque document puis vide la file.</p>'
  + OL(["UML. (2)", "Code thread-safe. (3)", "Affichage de : g1 = getInstance() ; g1.ajouter(\"devis\") ; g2 = getInstance() ; g2.ajouter(\"facture\") ; g1.imprimerTout() ; g2.imprimerTout(). (1)"])
  + H("Partie III — Factory (5 pts)")
  + '<p class="sm">L\'application envoie des alertes par <b>EMAIL</b>, <b>SMS</b> ou <b>PUSH</b>. Écrire l\'interface Notification, les 3 classes et NotificationFactory.creer(type). Que faire si le type est inconnu ?</p>'
  + H("Partie IV — Observer (5 pts)")
  + '<p class="sm">Quand le stock d\'un article passe sous son seuil, l\'<b>Acheteur</b> et le <b>Gestionnaire</b> doivent être prévenus automatiquement. Donner l\'UML et le code ; affichage pour un article Clavier (stock 12, seuil 10) après sortir(5).</p>')}
{METHODE(["I.1 : reprends 4 lignes du tableau E5 (déploiement, panne, charge, complexité…).",
          "I.2 : format, contrat, poids, usage (E4) · I.3 : « gros blocs » ou « classes » ? (E5, E0).",
          "II : recette du Singleton + une List ; trace : g1 et g2 sont-ils le même objet ? Que contient la file après le 1er imprimerTout() ?",
          "III : interface + 3 classes + méthode static avec switch (S3) ; que doit faire une méthode qui reçoit une valeur invalide ?",
          "IV : sujet / observateurs (S7) ; calcule le stock après sortir(5) et compare au seuil : qui est prévenu, dans quel ordre ?"])}
<p class="sm">{REF("V8")}</p>
""")

# ---------------------------------------------------------- M0
add("M0", "M · Mémo par cœur", "Résumé de la partie M : la dernière heure", f"""
{FLOW([("Réciter", "les 3 architectures<br>(définition + exemple)"), ("Dessiner", "l'UML du Singleton<br>de tête"), ("Écrire", "le code en<br>4 éléments"),
       ("Tracer", "un affichage<br>(E10)"), ("Reconnaître", "le pattern par<br>mot-clé (M2)")], dark=(1, 2))}
{RESUME(["Monolithe = 1 bloc ; microservices = 1 service par fonction + gateway + Eureka ; distribuée = serveurs distants + API.",
         "Singleton = une seule instance + point d'accès global ; pattern de <b>création</b>.",
         "Recette : private static instance · constructeur private · public static getInstance() · if (instance == null).",
         "Threads : synchronized, holder, enum ou double-checked locking avec volatile.",
         "Un 2e getInstance(…) avec d'autres paramètres renvoie l'objet déjà créé.",
         "Pour tout pattern : famille → intention → problème → participants → UML → code → conséquences."])}
<p class="sm">{REF("M1", "définitions et pièges")} {REF("M2", "tous les patterns")} {REF("E0", "schéma des architectures")} {REF("S0", "carte GoF")}</p>
{KEY("La veille : relis A0, E0, M1 et M2, puis refais de tête l'UML et le code du Singleton Etudiant.")}
""")

for _c, _b, _a in [("A0", "A1", None), ("B0", "B1", None), ("E0", "E1", None), ("E10", None, "E9"), ("E11", None, "E10"), ("E11B", None, "E11"), ("E12", None, "E11B"),
                   ("T0", "T1", None), ("TS1", None, "T0"), ("TS2", None, "TS1"), ("G0", "G1", None), ("GS1", None, "G0"), ("GS2", None, "GS1"),
                   ("GS3", None, "GS2"), ("S0", "S1", None), ("V0", "V1", None), ("VS1", None, "V0"), ("VS2", None, "VS1"), ("VS3", None, "VS2"),
                   ("VS4", None, "VS3"), ("M0", "M1", None)]:
    _place(_c, before=_b, after=_a)

DOC.index = [
 ("Abstract Factory", "S4"), ("Adapter", "S5 M2"), ("Analogies des patterns", "S2"), ("API", "E1 L1"), ("Architecture distribuée", "E4 G6"),
 ("Architecture monolithique", "E2 G5"), ("Architecture microservices", "E3 G5 V6"), ("Builder", "S4"), ("Choisir une architecture", "E5"),
 ("Command", "S9"), ("Comparatif des architectures", "E5 V8"), ("Composite", "S9B"), ("Configuration (Singleton)", "G3 V6"), ("Connexion Oracle", "T2 T3"),
 ("Connexion MySQL", "V4"), ("Couplage / cohésion", "B3 L3"), ("DAO", "S10"), ("Decorator", "S6"), ("Design pattern (définition)", "E6 S1"),
 ("Etudiant (exercice)", "T1 T1B"), ("Eureka", "E3 V2"), ("Examens probables", "VS1-V8"), ("Facade", "S6"), ("Factory", "S3 V8"),
 ("Familles GoF", "E6 S2"), ("Fiche type d'un pattern", "S1"), ("Gateway", "E3 V2"), ("Générateur de tickets", "G2"), ("Holder (idiome)", "E9 G3"),
 ("Interface, héritage, polymorphisme", "B1"), ("Iterator", "S9B"), ("Journal / logger", "G1 V4"), ("Lexique", "L1-L3"), ("Middleware", "E4"),
 ("Multiton", "G4"), ("Multithread", "E9 E11 E11B G2"), ("MVC", "S10"), ("Observer", "S7 S7B V8"), ("Paiement distribué", "G6 E4"),
 ("Produit (examen)", "VS1 V2 V2B"), ("Proxy", "S9B"), ("Reconnaître le pattern", "M2"), ("REST / SOAP", "E4 V8"), ("RMI / RPC", "E4"),
 ("Singleton (code)", "E8"), ("Singleton (UML)", "E7 A2"), ("Singleton : erreurs", "G4 V4"), ("Singleton : pièges", "E9 M1"), ("SOLID", "B3"),
 ("State", "S9"), ("Strategy", "S8 S8B"), ("Stratégie du prof", "A1 A2"), ("synchronized", "E9 G2"), ("Template Method", "S9"),
 ("Trace d'exécution", "E8 E10 T1 T1B V4"), ("TP générés", "G1-G6"), ("UML : relations", "B2"),
 ("Résumés de partie", "A0 B0 E0 T0 G0 S0 V0 M0"), ("Sujets sans réponse", "TS1 TS2 GS1-GS3 VS1-VS4"), ("Double-checked locking", "E11B"),
 ("Score des architectures", "E12"), ("Temps à l'examen", "A0"),
 ("Carte des patterns GoF", "S0"),
]

# ---- ordre d'impression : chaque sujet est suivi directement de son corrigé
DOC.drop("V1", "V3", "V5", "V7")  # copies exactes des sujets VS1-VS4 (gardés, avec la méthode)
DOC.arrange("VS1", "V2", "V2B", "VS2", "V4", "VS3", "V6", "VS4", "V8")
DOC.arrange("TS1", "T1", "T1B", "T2", "TS2", "T3")
DOC.arrange("GS1", "G1", "G2", "GS2", "G3", "G4", "GS3", "G5", "G6")
