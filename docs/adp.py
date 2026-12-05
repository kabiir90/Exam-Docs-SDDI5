# -*- coding: utf-8 -*-
"""Aide-mémoire Architecture Logicielle et Design Patterns. Build: py make_pdf.py adp

Source : ArchitectureLogicielleDesignPatterns/Cours/SamDimcoursDpattern1.docx (types d'architectures :
monolithique, microservices, distribuée ; design pattern Singleton ; exercices Etudiant et connexion
Oracle avec corrections). Le nom du prof n'apparaît pas dans le support. Aucun ancien examen fourni :
stratégie, TP générés et 4 examens probables sont déduits du cours. La partie B (bases objet, UML,
SOLID) et la partie S (chaque pattern expliqué : fiche, analogie, UML, code) sont des compléments,
au cas où la suite du cours (« Dpattern2 ») les aborde.
"""
from pdfgen import BOX, COVER, Doc, GLOSS, H, KEY, OL, T, UL

DOC = Doc(
    title="Architecture Logicielle et Design Patterns · aide-mémoire",
    footer="Architecture Logicielle et Design Patterns · aide-mémoire",
    pdf="ADP_Architecture_Design_Patterns_Aide_Examen.pdf",
    toc_panels=2,
    cover=COVER(
        kicker="Révision · examen final GL", year="2026 – 2027",
        title="ARCHITECTURE<br>LOGICIELLE<br>&amp; DESIGN<br>PATTERNS", badge="ADP", title_size="34", title_lh=".95", title_ls="-.03", badge_ls="-.02",
        subtitle="Stratégie · architectures et Singleton expliqués pas à pas · exercices du cours corrigés · 6 TP générés corrigés · 4 examens probables corrigés",
        boxes=("<b>5e année SDDI · parcours GL</b><br>Support : cours « Design Pattern 1 »", "<b>Dim. 20/12/2026 · 08h – 10h</b><br>UML + code Java + architectures"),
        howto_title="MODE D'EMPLOI (RÉVISION)",
        howto="(1) Lis la stratégie <b>A</b> et les bases <b>B</b> → (2) comprends les architectures et le Singleton (<b>E</b>) avec le lexique <b>L</b> → (3) refais les exercices du cours <b>T</b> sans regarder → (4) fais les TP générés <b>G</b> → (5) fais les 4 examens <b>V</b> en 2 h chacun → (6) les autres patterns expliqués : partie <b>S</b> → (7) la veille : mémo <b>M</b>.",
        legend="<b>A</b> Stratégie · <b>B</b> Bases objet, UML, SOLID · <b>E</b> Cours expliqué · <b>T</b> Exercices du cours corrigés · <b>G</b> TP générés corrigés · <b>S</b> Patterns expliqués un par un · <b>L</b> Lexique · <b>V</b> 4 examens probables + corrigés · <b>M</b> Mémo",
    ),
    extra_css="""
svg.dg{display:block;width:100%;height:auto;margin:.4mm 0 1.4mm}
svg.dg text{font-family:"Segoe UI",Arial,sans-serif}
.ans p{margin:.3mm 0}
.idx{column-count:2;column-gap:4mm}
.calc{font-family:Consolas,"Courier New",monospace;font-size:6.9pt;background:#efefef;padding:1mm 1.6mm;margin:0 0 1.6mm;line-height:1.3}
pre.code{font-family:Consolas,"Courier New",monospace;font-size:6.2pt;line-height:1.2;background:#efefef;padding:1mm 1.4mm;margin:0 0 1.4mm;white-space:pre-wrap}
table.ct td{font-size:6.6pt;line-height:1.18;padding:.35mm .9mm}
""",
)
add = DOC.add


# ------------------------------------------------------------------ helpers
ARROW = ('<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#000"/></marker>'
         '<marker id="tri" viewBox="0 0 12 12" refX="11" refY="6" markerWidth="9" markerHeight="9" orient="auto"><path d="M0,0 L12,6 L0,12 z" fill="#fff" stroke="#000"/></marker>'
         '<marker id="dia" viewBox="0 0 16 10" refX="0" refY="5" markerWidth="12" markerHeight="7.5" orient="auto"><path d="M0,5 L8,0 L16,5 L8,10 z" fill="#fff" stroke="#000"/></marker>'
         '<marker id="diaf" viewBox="0 0 16 10" refX="0" refY="5" markerWidth="12" markerHeight="7.5" orient="auto"><path d="M0,5 L8,0 L16,5 L8,10 z" fill="#000" stroke="#000"/></marker></defs>')


def _txt(cx, cy, lines, fs=9, bold_first=False, fg="#000"):
    out, n = [], len(lines)
    for i, t in enumerate(lines):
        y = cy + (i - (n - 1) / 2) * (fs + 2) + fs / 3
        fw = "800" if (bold_first and i == 0) else "400"
        out.append(f'<text x="{cx}" y="{y:.1f}" text-anchor="middle" font-size="{fs}" font-weight="{fw}" fill="{fg}">{t}</text>')
    return "".join(out)


def _rect(cx, cy, w, h, lines, fill="#fff", fg="#000", bold_first=True, fs=8.6, dash=False):
    d = ' stroke-dasharray="4 3"' if dash else ""
    return (f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" fill="{fill}" stroke="#000" stroke-width="1.3"{d}/>'
            + _txt(cx, cy, lines, fs, bold_first, fg))


def _ar(d, label="", lx=0, ly=0, anchor="middle", dash=False, mk="ah"):
    ds = ' stroke-dasharray="4 3"' if dash else ""
    s = f'<path d="{d}" fill="none" stroke="#000" stroke-width="1.3"{ds} marker-end="url(#{mk})"/>'
    if label:
        s += f'<text x="{lx}" y="{ly}" font-size="8.2" font-weight="700" text-anchor="{anchor}">{label}</text>'
    return s


def _svg(w, h, body):
    return f'<svg class="dg" viewBox="0 0 {w} {h}">{ARROW}{body}</svg>'


def _cls(x, y, w, name, attrs, meths):
    """Classe UML (3 compartiments). Préfixe « _ » = membre static (souligné)."""
    lh, h1 = 11, 16
    h2, h3 = max(1, len(attrs)) * lh + 5, max(1, len(meths)) * lh + 5
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h1 + h2 + h3}" fill="#fff" stroke="#000" stroke-width="1.3"/>'
         f'<rect x="{x}" y="{y}" width="{w}" height="{h1}" fill="#000"/>'
         f'<text x="{x + w / 2}" y="{y + 11.5}" text-anchor="middle" font-size="9" font-weight="800" fill="#fff">{name}</text>'
         f'<line x1="{x}" y1="{y + h1 + h2}" x2="{x + w}" y2="{y + h1 + h2}" stroke="#000" stroke-width="1"/>')
    for base, items in ((y + h1, attrs), (y + h1 + h2, meths)):
        for i, t in enumerate(items):
            u = ' text-decoration="underline"' if t.startswith("_") else ""
            s += f'<text x="{x + 4}" y="{base + lh * (i + 1)}" font-size="8"{u}>{t.lstrip("_")}</text>'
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


# ------------------------------------------------------------------ schémas
def _monolithe():
    b = ""
    for i, u in enumerate(("u1 · article", "u2 · entrée", "u3 · sortie")):
        y = 30 + i * 42
        b += f'<circle cx="36" cy="{y}" r="11" fill="#fff" stroke="#000" stroke-width="1.3"/>' + _txt(36, y + 21, [u], 7.6)
        b += _ar(f"M48,{y} L158,{70 + (i - 1) * 30}")
    b += f'<rect x="165" y="18" width="190" height="128" fill="#efefef" stroke="#000" stroke-width="1.6"/>'
    b += _txt(260, 30, ["UN SEUL PROJET · UN SEUL SERVEUR"], 8.2, True)
    for i, m in enumerate(("Article", "Entrée", "Sortie")):
        b += _rect(260, 58 + i * 30, 120, 22, [m], "#fff", fs=8.6)
    b += _rect(440, 88, 70, 40, ["BD", "unique"], "#000", "#fff")
    b += _ar("M355,88 L403,88")
    b += _txt(440, 140, ["1 bug dans « Article »", "= les 3 utilisateurs bloqués"], 7.8)
    return _svg(520, 160, b)


def _microservices():
    b = ""
    for i, u in enumerate(("u1 → /article", "u2 → /entree", "u3 → /sortie")):
        y = 50 + i * 40
        b += f'<circle cx="28" cy="{y}" r="10" fill="#fff" stroke="#000" stroke-width="1.3"/>' + _txt(40, y + 19, [u], 7.4)
        b += _ar(f"M39,{y} L130,90")
    b += f'<ellipse cx="172" cy="90" rx="42" ry="22" fill="#000"/>' + _txt(172, 90, ["GATEWAY", "point d'entrée"], 8, True, "#fff")
    b += _rect(262, 18, 150, 26, ["EUREKA (annuaire)", "IP + port + nom du service"], "#e6e6e6", fs=7.8)
    b += _ar("M190,70 L230,32", "", 0, 0, dash=True)
    for i, (s, p) in enumerate((("Service Article", ":8081"), ("Service Entrée", ":8082"), ("Service Sortie", ":8083"))):
        y = 70 + i * 36
        b += _rect(330, y, 110, 26, [s, p], "#fff", fs=8)
        b += _ar(f"M214,90 L274,{y}")
        b += _ar(f"M385,{y} L428,{y}") + _rect(458, y, 56, 22, ["BD " + s.split()[1]], "#fff", fs=7.4, dash=True)
    b += _ar("M330,57 L300,32", "", 0, 0, dash=True)
    b += _txt(300, 176, ["enregistrement (pointillés) · appels (traits pleins) · BD par service (bonne pratique)"], 7.6)
    return _svg(520, 184, b)


def _distribuee():
    b = _rect(80, 70, 140, 64, ["Site marchand (HP)", "Java / Oracle", "carte de crédit"], "#fff", fs=8.2)
    b += _rect(280, 70, 140, 64, ["Banque centrale", "C++ / MySQL"], "#e6e6e6", fs=8.2)
    b += _rect(450, 130, 130, 50, ["Banque du client", "J2EE / SQL Server"], "#fff", fs=8.2)
    b += _ar("M150,60 L210,60", "SOAP", 180, 54) + _ar("M150,82 L210,82", "JSON", 180, 96)
    b += _ar("M350,82 L400,112", "REST", 392, 92)
    b += _txt(260, 154, ["Langages et bases différents : ils se parlent", "grâce au middleware / aux API (SOAP, REST, JSON, RMI, RPC)"], 7.8)
    return _svg(520, 172, b)


def _uml_singleton(name="Singleton", attrs=("_- instance : Singleton",), meths=("- Singleton()", "_+ getInstance() : Singleton", "+ afficher() : void"), extra=None):
    h = 16 + (len(attrs) * 11 + 5) + (len(meths) * 11 + 5)
    b = _cls(14, 30, 110, "Client / prog", [], ["_+ main(String[]) : void"])
    b += _cls(230, 24, 190, name, list(attrs), list(meths))
    b += _ar("M124,52 L228,52", "« utilise »", 176, 46, dash=True)
    b += f'<path d="M420,{24 + 18} L462,{24 + 18} L462,10 L330,10 L330,22" fill="none" stroke="#000" stroke-width="1.2" marker-end="url(#ah)"/>'
    b += '<text x="326" y="14" text-anchor="end" font-size="7.6">1 seule instance</text>'
    if extra:
        b += extra(h)
    return _svg(520, max(24 + h + 12, 96) + (70 if extra else 0), b)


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
        cx, y = 90 + (i % 3) * 170, 26 + (i // 3) * 66
        left, right = ex.replace("◇— ", "").replace("◆— ", "").replace("⇢▷ ", "").replace("▷ ", "").replace("⇢ ", "").replace("→ ", "").split()
        b += _rect(cx - 48, y, 56, 20, [left], "#fff", fs=7.6, bold_first=False) + _rect(cx + 48, y, 56, 20, [right], "#fff", fs=7.6, bold_first=False)
        ds = ' stroke-dasharray="4 3"' if dash else ""
        me = f' marker-end="url(#{end})"' if end else ""
        ms = f' marker-start="url(#{start})"' if start else ""
        b += f'<path d="{d.format(a=cx - 20, b=cx + 19, y=y)}" fill="none" stroke="#000" stroke-width="1.3"{ds}{me}{ms}/>'
        b += _txt(cx, y + 22, [nom], 8.6, True)
    return _svg(520, 130, b)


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
 ["Chaque équipe / technologie peut être différente", "Besoin d'outils : gateway, Eureka, conteneurs"]], [50, 50])}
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
{CLAIR("Le Singleton simple du cours marche avec un seul utilisateur à la fois. Avec <b>plusieurs threads</b> en même temps, deux objets peuvent être créés : il faut protéger getInstance().")}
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
{H("Affichage du programme")}
<div class="calc">creation objet<br>Matricule est :100<br>Nom est :toto<br>Adresse est :usa<br>objet deja creer<br>Matricule est :100     ← e2 = e1 : 200, koko, maroc sont IGNORÉS<br>Nom est :toto<br>Adresse est :usa</div>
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
          catch (SQLException e2)           { System.out.println("err de connexion"); }
    }
}
public class Singleton {
    private static Singleton sing = null;
    public static Singleton getInstance() {
        if (sing == null) { System.out.println("creation objet"); sing = new Singleton(); }
        else              { System.out.println("objet deja creer"); }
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
   extra=lambda h: _cls(270, 24 + h + 26, 150, "connexion", ["_+ con : Connection"], ["+ conn() : void"]) + _ar(f"M325,{24 + h} L325,{24 + h + 24}", "crée et appelle", 332, 24 + h + 16, "start"))}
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
                "jdbc:oracle:thin:@localhost:1521:xe", "system", System.getenv("DB_PWD"));
        } catch (ClassNotFoundException e) { System.out.println("err pilote"); }
          catch (SQLException e)           { System.out.println("err de connexion"); }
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
    public void log(String msg) { lignes.add("[" + (lignes.size() + 1) + "] " + msg); }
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
{BOX("Énoncé", "L'application de gestion de stocks doit écrire tous ses événements dans <b>un seul journal</b> partagé par tous les modules (Article, Entrée, Sortie). (1) Justifier le choix du Singleton. (2) Schéma UML. (3) Code de Journal (log(msg), afficher()) thread-safe. (4) Programme de test et affichage.", "g")}
{Q("1", "Justification")}
{A("Si chaque module créait son journal, les messages seraient <b>dispersés</b> dans plusieurs objets. Un Singleton garantit <b>un journal unique</b>, accessible de partout (Journal.getInstance()), avec l'ordre chronologique conservé.")}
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
{BOX("Énoncé", "Une agence a plusieurs guichets. Chaque client reçoit un <b>numéro de ticket unique</b>. (1) Que se passe-t-il si chaque guichet crée son propre générateur ? (2) Écrire GenerateurTicket en Singleton avec suivant(). (3) Donner l'affichage du programme. (4) Pourquoi suivant() est-elle synchronized ?", "g")}
{Q("1", "Sans Singleton")}
{A("Chaque guichet a son propre compteur : Guichet 1 donne 1, 2… et Guichet 2 donne aussi 1, 2 → <b>tickets en double</b>. Le compteur doit être <b>unique et partagé</b>.")}
{Q("2", "Code")}
{CODE(J_TICKET)}
{Q("3", "Affichage")}
<div class="calc">Guichet 1 : ticket 1<br>Guichet 1 : ticket 2<br>Guichet 2 : ticket 3<br>Guichet 1 : ticket 4</div>
{Q("4", "synchronized")}
{A("++compteur se fait en 3 étapes (lire, ajouter, écrire). Deux guichets simultanés pourraient lire la même valeur et donner <b>le même ticket</b>. synchronized impose un accès un par un. getInstance() est aussi protégée pour ne créer qu'un générateur.")}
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
        double prix = 100 * (1 + Integer.parseInt(Configuration.getInstance().get("tva")) / 100.0);
        System.out.println("Prix TTC : " + prix);
        System.out.println(Configuration.getInstance().get("db.url"));
    }
}"""

add("G3", G, "TP 3 — Singleton « Configuration » (version holder)", f"""
{BOX("Énoncé", "Les paramètres (URL de la base, taux de TVA) sont lus dans un fichier. La lecture est coûteuse et doit se faire <b>une seule fois</b>, au premier besoin. (1) Écrire Configuration avec l'idiome « holder ». (2) Donner l'affichage. (3) Comparer avec la version synchronized.", "g")}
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
{BOX("Énoncé", "L'application de gestion de stocks du cours (Article, Entrée, Sortie, une BD, un serveur) a maintenant 300 utilisateurs ; chaque bug bloque tout le monde et chaque correction impose de tout redéployer. (1) Identifier l'architecture et ses 3 problèmes. (2) Proposer une architecture microservices : services, ports, gateway, Eureka, bases. (3) Décrire le parcours de la requête de u2. (4) Que se passe-t-il si le service Sortie tombe ? (5) Citer 2 inconvénients du nouveau choix.", "g")}
{Q("1", "Diagnostic")}
{A("Architecture <b>monolithique</b> : (a) point de panne unique, (b) redéploiement complet à chaque correction, (c) montée en charge globale seulement (impossible de renforcer seulement « Sortie »).")}
{Q("2", "Architecture proposée")}
{T(["Composant", "Choix", "Rôle"], [["Gateway", "Port 8080 (ex. Spring Cloud Gateway, Azure)", "Point d'entrée unique, routage /article, /entree, /sortie"],
 ["Eureka", "Port 8761", "Annuaire : chaque service s'enregistre (IP + port + nom)"], ["Service Article", "Port 8081 + BD articles", "CRUD des articles"],
 ["Service Entrée", "Port 8082 + BD entrées", "Réceptions, augmente le stock"], ["Service Sortie", "Port 8083 + BD sorties", "Livraisons, diminue le stock"],
 ["Communication", "REST / JSON", "Entrée et Sortie appellent Article pour mettre à jour la quantité"]], [22, 36, 42], cls="t ct")}
{Q("3", "Parcours de la requête de u2 (nouvelle entrée)")}
{OL(["u2 envoie POST /entree à la <b>gateway</b>.", "La gateway demande à <b>Eureka</b> l'adresse du service « entree » → IP:8082.", "Elle transmet la requête au <b>service Entrée</b>, qui enregistre dans sa base.",
 "Entrée appelle le service Article (REST) pour augmenter la quantité.", "La réponse revient à u2 par la gateway."])}
{Q("4-5", "Panne et inconvénients")}
{A("Si Sortie tombe : u1 (articles) et u2 (entrées) <b>continuent</b> ; seules les sorties sont indisponibles ; on redéploie uniquement Sortie. Inconvénients : <b>complexité</b> (plusieurs déploiements, supervision), <b>latence réseau</b>, cohérence des données entre bases.")}
""")

add("G6", G, "TP 6 — Étude de cas : architecture distribuée de paiement", f"""
{BOX("Énoncé", "Une librairie en ligne (Java / PostgreSQL) veut accepter le paiement par carte. Elle doit interroger un <b>centre monétique</b> (C# / SQL Server) qui interroge la <b>banque du client</b> (COBOL / DB2). (1) Quel type d'architecture ? (2) Schéma avec les protocoles. (3) Justifier SOAP ou REST pour chaque lien. (4) Où placer un Singleton côté librairie ? (5) 2 risques et parades.", "g")}
{Q("1", "Type")}
{A("Architecture <b>distribuée</b> : plusieurs serveurs distants, de technologies différentes, qui coopèrent via des API / un middleware (comme l'exemple de la carte de crédit du cours).")}
{Q("2-3", "Schéma et protocoles")}
<div class="calc">Librairie (Java / PostgreSQL) ──REST + JSON (HTTPS)──► Centre monétique (C# / SQL Server) ──SOAP (XML)──► Banque (COBOL / DB2)</div>
{T(["Lien", "Choix", "Justification"], [["Librairie → centre monétique", "<b>REST / JSON</b>", "Léger, simple à intégrer en Java, standard du web"],
 ["Centre monétique → banque", "<b>SOAP</b>", "Contrat strict (WSDL), sécurité et transactions, très utilisé par les banques et systèmes anciens"],
 ["Si les deux côtés étaient en Java", "<b>RMI</b> possible", "Appel de méthodes d'objets Java distants"]], [32, 18, 50], cls="t ct")}
{Q("4", "Singleton côté librairie")}
{A("Un <b>ClientPaiement</b> Singleton qui garde la configuration (URL, clé API) et la connexion HTTP vers le centre monétique : créée une fois, partagée par toutes les commandes. Ou un <b>Journal</b> Singleton des transactions.")}
{Q("5", "Risques et parades")}
{T(["Risque", "Parade"], [["Réseau lent ou coupé", "Délai maximal (timeout), nouvel essai limité, message clair au client"],
 ["Double débit si la requête est renvoyée", "Identifiant unique de paiement (idempotence) vérifié par le centre monétique"],
 ["Interception des données de carte", "HTTPS / TLS, jamais stocker le numéro complet"]], [36, 64], cls="t ct")}
""")

# =================================================================== S patterns expliqués
SP = "S · Les patterns expliqués un par un (complément)"


def FICHE(fam, defn, analog, prob, sol):
    return T(["Rubrique", "Explication"], [["<b>Famille</b>", fam], ["<b>Définition</b>", defn], ["<b>Analogie</b>", analog],
                                          ["<b>Problème</b>", prob], ["<b>Solution</b>", sol]], [18, 82])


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
{KEY("Les plus demandés après le Singleton : Factory, Observer, Strategy, Adapter, Facade, Decorator (pages suivantes).")}
""")

J_FACT2 = """interface Notification { void envoyer(String msg); }                 // PRODUIT
class EmailNotification implements Notification {                     // PRODUITS CONCRETS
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
n.envoyer("Stock faible");                                            // SMS : Stock faible"""


def _uml_factory():
    b = _cls(8, 40, 82, "Client", [], ["+ main()"])
    b += _cls(120, 32, 150, "NotificationFactory", [], ["_+ creer(type) : Notification"])
    b += _itf(330, 10, 170, "Notification", ["+ envoyer(msg) : void"])
    b += _cls(300, 96, 100, "EmailNotification", [], ["+ envoyer(msg)"]) + _cls(410, 96, 100, "SmsNotification", [], ["+ envoyer(msg)"])
    b += _assoc(90, 56, 118, 56, "", True) + _assoc(270, 50, 328, 30, "crée", True)
    b += _real(350, 96, 390, 58) + _real(460, 96, 440, 58)
    return _svg(520, 148, b)


add("S3", SP, "Factory (fabrique) — créer sans connaître la classe concrète", f"""
{CLAIR("Au lieu d'écrire <b>new EmailNotification()</b> partout, on demande à une <b>fabrique</b> : « donne-moi une notification de type SMS ». Le client ne connaît que l'<b>interface</b> ; ajouter un type ne touche qu'à la fabrique.")}
{FICHE("Création", "Le pattern Factory confie la <b>création des objets</b> à une méthode ou une classe dédiée, qui choisit la classe concrète à instancier selon un paramètre.",
 "Au restaurant, on commande « un menu » ; c'est la cuisine qui sait comment le préparer.",
 "Des new de classes concrètes partout : ajouter un type oblige à modifier tout le code client.", "Une méthode creer(type) qui renvoie un objet de l'interface commune.")}
{_uml_factory()}
<p class="sm"><b>Participants</b> : Produit (interface Notification) · Produits concrets (EmailNotification, SmsNotification) · Fabrique (NotificationFactory.creer) · Client (utilise l'objet sans faire new).</p>
{CODE(J_FACT2)}
{QUAND(["Le type exact n'est connu qu'à l'exécution (choix de l'utilisateur, fichier de configuration)", "On veut centraliser la création"],
 ["Simple Factory (switch) : ajouter un type modifie la fabrique", "Factory <b>Method</b> (GoF) : une méthode abstraite redéfinie par chaque sous-classe"])}
""")

J_BUILD = """public class Commande {
    private final String client;  private final List<String> articles;
    private final boolean express;
    private Commande(Builder b) { client = b.client; articles = b.articles; express = b.express; }

    public static class Builder {                                   // le CONSTRUCTEUR pas à pas
        private String client;  private boolean express;
        private final List<String> articles = new ArrayList<>();
        public Builder client(String c)  { client = c; return this; }      // return this : chaînage
        public Builder ajouter(String a) { articles.add(a); return this; }
        public Builder express()         { express = true; return this; }
        public Commande build() {
            if (client == null) throw new IllegalStateException("client obligatoire");
            return new Commande(this);
        }
    }
}
Commande c = new Commande.Builder().client("Ali").ajouter("PC").ajouter("Souris").express().build();"""

add("S4", SP, "Builder et Abstract Factory — créer des objets complexes", f"""
{CLAIR("<b>Builder</b> : on construit un objet qui a beaucoup d'options <b>étape par étape</b>, puis on appelle build(). <b>Abstract Factory</b> : une fabrique qui crée toute une <b>famille</b> d'objets qui vont ensemble.")}
{FICHE("Création", "Le Builder sépare la <b>construction</b> d'un objet complexe de sa représentation : on fixe les parties une à une, puis on obtient l'objet final, valide.",
 "Composer son burger : pain, steak, fromage, sauce… puis « c'est prêt ».", "Un constructeur avec 8 paramètres (dont beaucoup facultatifs) : illisible et source d'erreurs.",
 "Une classe Builder avec une méthode par option (qui renvoie this) et build() qui vérifie et crée l'objet.")}
{CODE(J_BUILD)}
{H("Abstract Factory en bref")}
{T(["Élément", "Exemple : interface graphique Windows / Mac"], [["Fabrique abstraite", "interface FabriqueUI { Bouton creerBouton(); Menu creerMenu(); }"],
 ["Fabriques concrètes", "FabriqueWindows, FabriqueMac"], ["Produits", "BoutonWindows + MenuWindows, ou BoutonMac + MenuMac"], ["Garantie", "Les objets créés sont toujours de la <b>même famille</b>"]], [28, 72])}
{QUAND(["Objet avec beaucoup de paramètres facultatifs (Builder)", "Familles d'objets à garder cohérentes (Abstract Factory)"], ["Objet simple : un constructeur suffit", "Plus de classes à écrire"])}
""")

J_ADAPT = """interface Paiement { void payer(double montantDH); }        // CIBLE : ce qu'attend notre code

class PayPlusAPI {                                            // ADAPTÉ : bibliothèque externe
    void envoyerTransaction(long centimes) {                  // (on ne peut pas la modifier)
        System.out.println("PayPlus : " + centimes + " centimes");
    }
}
class AdaptateurPayPlus implements Paiement {                 // ADAPTATEUR
    private final PayPlusAPI api = new PayPlusAPI();          // composition
    public void payer(double montantDH) {
        api.envoyerTransaction(Math.round(montantDH * 100));  // traduction DH → centimes
    }
}
Paiement p = new AdaptateurPayPlus();
p.payer(80.5);                                                // PayPlus : 8050 centimes"""


def _uml_adapter():
    b = _cls(8, 34, 80, "Client", [], ["+ commander()"])
    b += _itf(118, 10, 150, "Paiement", ["+ payer(montantDH)"])
    b += _cls(118, 92, 150, "AdaptateurPayPlus", ["- api : PayPlusAPI"], ["+ payer(montantDH)"])
    b += _cls(330, 92, 170, "PayPlusAPI (externe)", [], ["+ envoyerTransaction(centimes)"])
    b += _assoc(88, 46, 116, 34, "", True) + _real(193, 92, 193, 58) + _assoc(268, 118, 328, 118, "délègue")
    return _svg(520, 150, b)


add("S5", SP, "Adapter (adaptateur) — rendre compatibles deux interfaces", f"""
{CLAIR("Notre code attend <b>payer(montant en DH)</b> ; la bibliothèque du prestataire propose <b>envoyerTransaction(centimes)</b>. L'<b>adaptateur</b> se branche entre les deux et traduit l'appel, sans modifier ni notre code ni la bibliothèque.")}
{FICHE("Structure", "L'Adapter convertit l'interface d'une classe existante en l'interface attendue par le client, pour faire travailler ensemble des classes incompatibles.",
 "L'adaptateur de prise : la prise française entre dans la prise marocaine ou anglaise.", "Une classe utile (bibliothèque, ancien code) n'a pas la bonne interface et on ne peut pas la modifier.",
 "Une classe qui implémente l'interface cible et <b>délègue</b> à l'objet adapté en traduisant les appels.")}
{_uml_adapter()}
{T(["Participant", "Rôle"], [["Cible", "Paiement : interface attendue par le client"], ["Adapté", "PayPlusAPI : classe existante incompatible"], ["Adaptateur", "AdaptateurPayPlus : traduit"], ["Client", "N'utilise que Paiement"]], [26, 74])}
{CODE(J_ADAPT)}
{QUAND(["Intégrer une API externe ou un ancien système", "Changer de prestataire sans toucher au code client"], ["Ne pas confondre avec Facade (simplifier) ni Decorator (ajouter des fonctions)"])}
""")

J_FACADE = """class StockFacade {                                         // FAÇADE
    private final ArticleService articles = new ArticleService();
    private final SortieService  sorties  = new SortieService();
    private final FactureService factures = new FactureService();

    public void livrer(int idArticle, int qte, String client) {   // 1 seule méthode simple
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
{T(["", "Facade", "Decorator"], [["Famille", "Structure", "Structure"],
 ["Définition", "Fournit une <b>interface unifiée et simplifiée</b> à un ensemble de classes d'un sous-système", "Ajoute <b>dynamiquement</b> des responsabilités à un objet en l'enveloppant"],
 ["Analogie", "L'accueil d'un hôtel : une personne gère chambre, taxi, restaurant", "Un café auquel on ajoute lait, puis sucre"],
 ["Problème", "Le client doit appeler 3 services dans le bon ordre", "Ajouter une fonction à certains objets sans créer une sous-classe par combinaison"],
 ["Solution", "Une classe qui fait les appels à sa place", "Un décorateur qui implémente la même interface et délègue à l'objet enveloppé"]], [16, 42, 42])}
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
    Article(String nom, int stock, int seuil) { this.nom = nom; this.stock = stock; this.seuil = seuil; }
    void abonner(Observateur o)    { observateurs.add(o); }
    void desabonner(Observateur o) { observateurs.remove(o); }
    void sortir(int q) {
        stock -= q;
        if (stock < seuil) for (Observateur o : observateurs) o.alerter(nom, stock);   // NOTIFICATION
    }
}
class Acheteur implements Observateur {
    public void alerter(String a, int s) { System.out.println("Acheteur : commander " + a); }
}
class Gestionnaire implements Observateur {
    public void alerter(String a, int s) { System.out.println("Gestionnaire : stock faible " + a); }
}
Article clavier = new Article("Clavier", 12, 10);
clavier.abonner(new Acheteur());  clavier.abonner(new Gestionnaire());
clavier.sortir(5);   // Acheteur : commander Clavier  puis  Gestionnaire : stock faible Clavier"""


def _uml_observer():
    b = _cls(8, 20, 170, "Article (sujet)", ["- observateurs : List", "- stock : int"], ["+ abonner(o)", "+ sortir(q)"])
    b += _itf(300, 20, 190, "Observateur", ["+ alerter(article, stock)"])
    b += _cls(290, 100, 100, "Acheteur", [], ["+ alerter(…)"]) + _cls(400, 100, 110, "Gestionnaire", [], ["+ alerter(…)"])
    b += _ar("M178,40 L298,40", "notifie   1 → *", 238, 34) + _real(340, 100, 370, 68) + _real(455, 100, 430, 68)
    return _svg(520, 152, b)


add("S7", SP, "Observer (observateur) — prévenir automatiquement", f"""
{CLAIR("Des objets s'<b>abonnent</b> à un autre objet. Quand celui-ci change (le stock passe sous le seuil), il <b>prévient tous ses abonnés</b> automatiquement, sans savoir qui ils sont exactement.")}
{FICHE("Comportement", "L'Observer définit une relation <b>un-à-plusieurs</b> : quand le sujet change d'état, tous ses observateurs sont <b>notifiés</b> et mis à jour automatiquement.",
 "S'abonner à une chaîne YouTube : à chaque nouvelle vidéo, tous les abonnés reçoivent une notification.",
 "L'article devrait appeler lui-même l'acheteur, le gestionnaire, l'e-mail… : couplage fort, et ajouter un destinataire oblige à modifier Article.",
 "Le sujet garde une liste d'Observateur (interface) ; abonner / désabonner ; à chaque changement il appelle alerter() sur chacun.")}
{_uml_observer()}
{CODE(J_OBS2)}
{QUAND(["Notifications, alertes, événements d'interface (clic)", "Mettre à jour plusieurs vues quand les données changent (MVC)"], ["Ordre de notification non garanti", "Oublier de désabonner → fuite mémoire"])}
""")

J_STRAT = """interface Remise { double appliquer(double montant); }            // STRATÉGIE

class SansRemise     implements Remise { public double appliquer(double m) { return m; } }
class RemiseFidelite implements Remise { public double appliquer(double m) { return m * 0.90; } }
class RemiseSolde    implements Remise { public double appliquer(double m) { return m * 0.70; } }

class Panier {                                                      // CONTEXTE
    private Remise remise = new SansRemise();
    private double montant;
    void ajouter(double prix)   { montant += prix; }
    void setRemise(Remise r)    { remise = r; }                      // changement à l'exécution
    double total()              { return remise.appliquer(montant); } // délégation
}
Panier p = new Panier(); p.ajouter(200);
p.setRemise(new RemiseFidelite());  System.out.println(p.total());  // 180.0
p.setRemise(new RemiseSolde());     System.out.println(p.total());  // 140.0"""


def _uml_strategy():
    b = _cls(8, 20, 150, "Panier (contexte)", ["- remise : Remise"], ["+ setRemise(r)", "+ total()"])
    b += _itf(250, 14, 190, "Remise", ["+ appliquer(montant) : double"])
    for i, n in enumerate(("SansRemise", "RemiseFidelite", "RemiseSolde")):
        x = 200 + i * 105
        b += _cls(x, 96, 98, n, [], ["+ appliquer(m)"]) + _real(x + 49, 96, 345, 62)
    b += _ar("M158,40 L248,36", "utilise", 204, 32)
    return _svg(520, 148, b)


add("S8", SP, "Strategy (stratégie) — changer d'algorithme facilement", f"""
{CLAIR("Le panier doit calculer une remise, mais la règle change (fidélité, soldes, aucune). Au lieu d'un gros <b>if / else</b>, chaque règle devient une <b>classe</b> ; le panier reçoit la bonne et l'utilise. On peut en <b>changer à l'exécution</b>.")}
{FICHE("Comportement", "Le Strategy définit une famille d'<b>algorithmes interchangeables</b>, chacun dans sa classe, derrière une même interface ; le contexte délègue le calcul à la stratégie choisie.",
 "Pour aller au travail : voiture, bus ou vélo. Le trajet est le même, la façon change.",
 "Un if / else géant dans total() : chaque nouvelle remise oblige à modifier Panier (viole ouvert / fermé).", "Interface Remise + une classe par règle ; Panier contient une Remise et lui délègue.")}
{_uml_strategy()}
{CODE(J_STRAT)}
{QUAND(["Plusieurs variantes d'un calcul (prix, tri, livraison, paiement)", "Remplacer un long switch sur un type"], ["Peu de variantes stables : un if suffit", "Le client doit connaître les stratégies pour choisir"])}
{KEY("Strategy ≠ State : en Strategy, c'est le CLIENT qui choisit l'algorithme ; en State, l'objet change TOUT SEUL de comportement selon son état.")}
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

add("S9", SP, "Command, State, Template Method, Iterator, Proxy, Composite", f"""
{CLAIR("Ces patterns sont moins demandés, mais il faut savoir <b>les définir en une phrase</b> et donner un exemple.")}
{T(["Pattern", "Définition", "Exemple concret", "Participants clés"], [
 ["<b>Command</b>", "Encapsule une demande dans un <b>objet</b> : on peut la mettre en file, la journaliser, l'<b>annuler</b>", "Bouton « Annuler » d'un éditeur ; file de commandes", "Commande (executer, annuler), Invocateur, Récepteur"],
 ["<b>State</b>", "L'objet change de comportement quand son <b>état</b> change, comme s'il changeait de classe", "Commande : En attente → Payée → Livrée ; feu tricolore", "Contexte, interface Etat, états concrets"],
 ["<b>Template Method</b>", "Une méthode définit le <b>squelette</b> d'un traitement ; les sous-classes redéfinissent certaines étapes", "Générer un rapport : en-tête et pied fixes, corps variable", "Classe abstraite, sous-classes"],
 ["<b>Iterator</b>", "Parcourir les éléments d'une collection sans exposer sa structure", "for (Article a : liste) ; Iterator de Java", "Iterator (hasNext, next), collection"],
 ["<b>Proxy</b>", "Un objet <b>remplaçant</b> contrôle l'accès à l'objet réel (sécurité, cache, chargement différé)", "Vérifier les droits avant d'appeler le service ; image chargée à la demande", "Sujet, SujetRéel, Proxy"],
 ["<b>Composite</b>", "Organiser des objets en <b>arbre</b> et traiter un élément et un groupe de la même façon", "Catégorie qui contient des articles et des sous-catégories ; dossiers", "Composant, Feuille, Composite"]], [16, 34, 28, 22], cls="t ct")}
{H("Template Method — exemple")}
{CODE(J_TEMPLATE)}
<div class="calc">ESTEM - rapport<br>Stock total : 120 articles<br>Fin du rapport</div>
{KEY("Template Method utilise l'HÉRITAGE (classe abstraite) ; Strategy utilise la COMPOSITION (interface). Les deux font varier un algorithme.")}
""")

J_DAO = """interface ArticleDAO {                                           // DAO : contrat d'accès aux données
    void ajouter(Article a);
    Article trouver(int id);
}
class ArticleDAOOracle implements ArticleDAO {
    private final Connection con = ConnexionBD.getInstance().getConnection();   // SINGLETON
    public void ajouter(Article a) {
        try (PreparedStatement ps = con.prepareStatement("INSERT INTO article VALUES (?, ?, ?)")) {
            ps.setInt(1, a.getId()); ps.setString(2, a.getNom()); ps.setInt(3, a.getStock());
            ps.executeUpdate();
        } catch (SQLException e) { throw new RuntimeException(e); }
    }
    public Article trouver(int id) { /* SELECT … WHERE id = ? */ return null; }
}
class ArticleService {                                           // code métier
    private final ArticleDAO dao;                                // dépend de l'INTERFACE
    ArticleService(ArticleDAO dao) { this.dao = dao; }
    void creer(Article a) { if (a.getStock() < 0) throw new IllegalArgumentException(); dao.ajouter(a); }
}"""


def _mvc():
    b = _rect(80, 40, 130, 40, ["VUE", "affichage (HTML, écran)"], "#fff", fs=8.2)
    b += _rect(260, 40, 130, 40, ["CONTRÔLEUR", "reçoit les actions"], "#000", "#fff", fs=8.2)
    b += _rect(440, 40, 130, 40, ["MODÈLE", "données + règles métier"], "#e6e6e6", fs=8.2)
    b += _ar("M145,32 L195,32", "action", 170, 26) + _ar("M325,32 L375,32", "met à jour", 350, 26)
    b += _ar("M440,60 L440,82 L80,82 L80,62", "le modèle a changé → la vue se rafraîchit (Observer)", 260, 94)
    return _svg(520, 100, b)


add("S10", SP, "DAO et MVC — les patterns d'architecture du quotidien", f"""
{CLAIR("<b>DAO</b> : toutes les requêtes SQL d'une table sont rangées dans une classe dédiée, derrière une interface. <b>MVC</b> : on sépare l'<b>affichage</b> (Vue), les <b>actions</b> (Contrôleur) et les <b>données</b> (Modèle).")}
{T(["", "DAO (Data Access Object)", "MVC (Modèle – Vue – Contrôleur)"], [
 ["Définition", "Objet qui <b>isole l'accès aux données</b> (SQL, fichier) du code métier, via une interface", "Pattern d'architecture qui sépare <b>données</b>, <b>présentation</b> et <b>contrôle</b>"],
 ["Problème", "SQL mélangé au code métier ; changer de base oblige à tout réécrire", "Écrans qui contiennent la logique et les requêtes : impossible à maintenir"],
 ["Avantage", "Changer Oracle → MySQL = nouvelle classe DAO seulement ; tests faciles", "Plusieurs vues pour un même modèle ; équipes séparées"],
 ["Exemples", "ArticleDAO, ArticleDAOOracle", "Spring MVC, Angular, JSF"]], [16, 42, 42])}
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
        if (instance == null) { System.out.println("creation objet"); instance = new Produit(c, l, p); }
        else                  { System.out.println("objet deja cree"); }
        return instance;
    }
    public void afficher() { System.out.println(code + " " + libelle + " " + prix); }
}
public class Prog {
    public static void main(String[] a) {
        Produit p1 = Produit.getInstance(1, "PC", 8000);    p1.afficher();
        Produit p2 = Produit.getInstance(2, "Ecran", 1500); p2.afficher();
    }
}"""

add("V2", V, "Examen 1 — corrigé", f"""
{Q("I.1", "Monolithique", "2 pts")}
{A("Toutes les fonctions (Article, Entrée, Sortie) dans <b>un seul projet</b> déployé sur un serveur. Inconvénient : <b>point de panne unique</b> ; si un bug touche le module de user1, user2 et user3 sont bloqués, et la correction impose de redéployer toute l'application.")}
{Q("I.2", "Gateway et Eureka", "2 pts")}
{A("<b>Gateway</b> : point d'entrée unique, reçoit les requêtes et les route vers le bon service (8081, 8082, 8083). <b>Eureka</b> : annuaire où chaque service s'enregistre avec IP + port + nom ; la gateway l'interroge pour trouver le service.")}
{Q("I.3-4", "Protocoles · design pattern", "2 pts")}
{A("SOAP, REST, JSON, RMI (ou RPC). Design pattern : solution éprouvée et réutilisable à un problème de conception récurrent ; familles : <b>création, structure, comportement</b>.")}
{Q("II.1", "UML", "3 pts")}
{_uml_singleton("Produit", ("_- instance : Produit", "- code : int", "- libelle : String", "- prix : double"), ("- Produit(int, String, double)", "_+ getInstance(int, String, double) : Produit", "+ afficher() : void"))}
{Q("II.2-3", "Code et affichage", "9 pts")}
{CODE(J_PROD)}
<div class="calc">creation objet<br>1 PC 8000.0<br>objet deja cree<br>1 PC 8000.0      ← p2 = p1 : 2, Ecran, 1500 ignorés</div>
{Q("II.4", "Justifications", "2 pts")}
{A("Constructeur <b>privé</b> : empêche new Produit(…) hors de la classe. Attribut <b>static</b> : appartient à la classe, il mémorise l'unique instance et est accessible depuis la méthode static getInstance().")}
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
{A("Non : le constructeur est <b>public</b>, donc new Logger() crée une 2e instance (l1 ≠ l3). Correction : <b>private Logger()</b> ; la ligne l3 = new Logger() ne compile plus.")}
{Q("II.4", "Concurrence", "2 pts")}
{A("Les deux threads voient log == null et créent <b>deux</b> loggers. Solutions : <b>public static synchronized Logger getInstance()</b> ; ou instance créée au chargement / idiome holder ; ou enum.")}
{Q("III", "ConnexionMySQL", "6 pts")}
{CODE('''public class ConnexionMySQL {
    private static ConnexionMySQL instance;
    private Connection con;
    private ConnexionMySQL() {
        try { con = DriverManager.getConnection("jdbc:mysql://localhost:3306/stock", "root", System.getenv("DB_PWD")); }
        catch (SQLException e) { System.out.println("err de connexion"); }
    }
    public static synchronized ConnexionMySQL getInstance() {
        if (instance == null) instance = new ConnexionMySQL();
        return instance;
    }
    public Connection getConnection() { return con; }
}
// Client : Connection c1 = ConnexionMySQL.getInstance().getConnection();
//          Connection c2 = ConnexionMySQL.getInstance().getConnection();   c1 == c2 → true''')}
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
 ["Catalogue", "8081", "BD produits"], ["Panier", "8082", "BD paniers (ou cache)"], ["Commande", "8083", "BD commandes"], ["Paiement", "8084", "BD transactions ; appelle la banque"],
 ["Livraison", "8085", "BD expéditions ; appelle le transporteur"]], [26, 14, 60], cls="t ct")}
<div class="calc">Client → Gateway → (Eureka : où est « paiement » ?) → Service Paiement :8084 → Banque<br>Communication entre services : REST / JSON (ou messages asynchrones)</div>
{Q("3", "Black Friday", "2 pts")}
{A("On lance <b>plusieurs copies</b> du seul service Paiement (montée en charge ciblée) ; s'il sature quand même, catalogue et panier <b>restent disponibles</b> (isolation des pannes) ; une correction ne redéploie que Paiement.")}
{Q("4", "Échanges externes", "3 pts")}
{A("Architecture <b>distribuée</b> (systèmes distants, langages et bases différents). Banque : <b>SOAP</b> (contrat strict, sécurité, transactions). Transporteur : <b>REST / JSON</b> (léger, simple pour PHP).")}
{Q("5", "Singleton Configuration", "5 pts")}
{CODE('''public class Configuration {
    private static Configuration instance;
    private final double tva;  private final String urlBase;
    private Configuration() { tva = 0.20; urlBase = "jdbc:oracle:thin:@db:1521:xe"; }   // lus une fois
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
{A("SOAP : protocole normé, XML, contrat WSDL, lourd mais strict. REST : style sur HTTP, ressources + verbes, JSON, léger. Architecture = organisation des <b>gros blocs</b> du système ; design pattern = solution pour organiser des <b>classes</b>.")}
{Q("II", "GestionnaireImpression", "6 pts")}
{CODE(J_IMP)}
<div class="calc">Impression : devis<br>Impression : facture       ← g1 == g2 : une seule file<br>(g2.imprimerTout() n'affiche rien : file vidée)</div>
{Q("III", "Factory", "5 pts")}
{A("Interface <b>Notification</b> { envoyer(String) } ; classes EmailNotification, SmsNotification, PushNotification ; <b>NotificationFactory.creer(type)</b> avec un switch qui renvoie la bonne classe (code complet en S3). Type inconnu : <b>IllegalArgumentException</b> (ou une notification par défaut, à justifier).")}
{Q("IV", "Observer", "5 pts")}
{A("Interface <b>Observateur</b> { alerter(article, stock) } ; Acheteur et Gestionnaire l'implémentent ; <b>Article</b> garde une List&lt;Observateur&gt;, abonner(o), et sortir(q) notifie tous les abonnés si stock &lt; seuil (code en S7).")}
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

DOC.index = [
 ("Abstract Factory", "S4"), ("Adapter", "S5 M2"), ("Analogies des patterns", "S2"), ("API", "E1 L1"), ("Architecture distribuée", "E4 G6"),
 ("Architecture monolithique", "E2 G5"), ("Architecture microservices", "E3 G5 V6"), ("Builder", "S4"), ("Choisir une architecture", "E5"),
 ("Command", "S9"), ("Comparatif des architectures", "E5 V8"), ("Composite", "S9"), ("Configuration (Singleton)", "G3 V6"), ("Connexion Oracle", "T2 T3"),
 ("Connexion MySQL", "V4"), ("Couplage / cohésion", "B3 L3"), ("DAO", "S10"), ("Decorator", "S6"), ("Design pattern (définition)", "E6 S1"),
 ("Etudiant (exercice)", "T1"), ("Eureka", "E3 V2"), ("Examens probables", "V1-V8"), ("Facade", "S6"), ("Factory", "S3 V8"),
 ("Familles GoF", "E6 S2"), ("Fiche type d'un pattern", "S1"), ("Gateway", "E3 V2"), ("Générateur de tickets", "G2"), ("Holder (idiome)", "E9 G3"),
 ("Interface, héritage, polymorphisme", "B1"), ("Iterator", "S9"), ("Journal / logger", "G1 V4"), ("Lexique", "L1-L3"), ("Middleware", "E4"),
 ("Multiton", "G4"), ("Multithread", "E9 G2"), ("MVC", "S10"), ("Observer", "S7 V8"), ("Paiement distribué", "G6 E4"),
 ("Produit (examen)", "V1 V2"), ("Proxy", "S9"), ("Reconnaître le pattern", "M2"), ("REST / SOAP", "E4 V8"), ("RMI / RPC", "E4"),
 ("Singleton (code)", "E8"), ("Singleton (UML)", "E7 A2"), ("Singleton : erreurs", "G4 V4"), ("Singleton : pièges", "E9 M1"), ("SOLID", "B3"),
 ("State", "S9"), ("Strategy", "S8"), ("Stratégie du prof", "A1 A2"), ("synchronized", "E9 G2"), ("Template Method", "S9"),
 ("Trace d'exécution", "E8 T1 V4"), ("TP générés", "G1-G6"), ("UML : relations", "B2"),
]
