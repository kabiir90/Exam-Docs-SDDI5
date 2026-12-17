# -*- coding: utf-8 -*-
"""Aide-mémoire Deep Learning (SDDI 5 · Pr Adil Chergui, Pr Nabil Lamii). Build: py make_pdf.py dl

Sources : cours « YOLO : You Only Look Once » (Pr Chergui), TP DCGAN Fashion-MNIST (PyTorch), TP YOLO trafic
(Ultralytics), examen DL 1er semestre 2025-26 (Pr Lamii, CNN + LSTM), DS 1er semestre 2026-27 (Pr Chergui, Keras).
Code corrigé et commenté : DeepLearning/TP-corriges/. Les examens corrigés sont en fin de document (X, Y).
"""
from pdfgen import BOX, CALC, COVER, Doc, FLOW, GLOSS, H, KEY, METHODE, OL, PIEGES, REF, RESUME, SUJET, T, UL

DOC = Doc(
    title="Deep Learning · aide-mémoire",
    footer="Deep Learning · aide-mémoire",
    pdf="DL_Deep_Learning_Aide_Examen.pdf",
    toc_panels=2,
    flow=True,
    cover=COVER(
        kicker="Révision · documents autorisés", year="2026 – 2027",
        title="DEEP<br>LEARNING", badge="DL", title_size="46", title_lh=".95", title_ls="-.03", badge_ls="-.02",
        subtitle="GAN · DCGAN · deepfake · YOLO (boîtes, IoU, NMS, mAP) · CNN · LSTM · Colab · 2 TP corrigés et commentés · 2 examens corrigés · 4 sujets blancs + calculs pas à pas",
        boxes=("<b>5e année SDDI</b><br>Pr. Adil CHERGUI · Pr. Nabil LAMII", "<b>2 h · documents autorisés</b><br>questions de cours + analyse de code"),
        howto_title="MODE D'EMPLOI",
        howto="(1) Lis la question → (2) cherche le mot-clé dans l'<b>INDEX</b> ou le <b>SOMMAIRE</b> → (3) va au <b>code</b> en haut à droite (ex. <b>D3</b> = formules des boîtes) → (4) recopie la définition, puis l'exemple. Chaque partie commence par <b>x0</b> = résumé (schéma + essentiel). Les pages <b>xS</b> = sujet SANS réponse (vrais examens, TP, examens blancs) → fais-le seul AVANT le corrigé ; la méthode donne des indices, le renvoi « → corrigé » donne la page. Calculs pas à pas : <b>B6 B7 D9 D10 E6</b>.",
        legend="<b>x0</b> résumé de la partie · <b>xS</b> sujet sans réponse · <b>A</b> Méthode · <b>B</b> Bases du DL · <b>C</b> Classification / détection · <b>D</b> YOLO · <b>E</b> GAN · DCGAN · deepfake · <b>F</b> TP DCGAN · <b>G</b> TP YOLO · <b>L</b> Lexique · <b>X</b> Examen 2025-26 · <b>Y</b> DS 2026-27",
    ),
    extra_css="""
svg.dg{display:block;width:100%;height:auto;margin:.4mm 0 1.4mm}
svg.dg text{font-family:"Segoe UI",Arial,sans-serif}
.ans p{margin:.3mm 0}
.calc{font-family:Consolas,"Courier New",monospace;font-size:6.9pt;background:#efefef;padding:1mm 1.6mm;margin:0 0 1.6mm;line-height:1.3}
pre.code{font-family:Consolas,"Courier New",monospace;font-size:6.1pt;line-height:1.18;background:#efefef;padding:1mm 1.4mm;margin:0 0 1.4mm;white-space:pre-wrap}
table.ct td{font-size:7.2pt;line-height:1.2;padding:.35mm .9mm}
.calc{font-size:7.2pt}
pre.code{font-size:6.9pt;line-height:1.2}
table.t th,.clc th,.clc td,table.gl td,.prac th,.rt,.ref,.sujet .sf,.flow .st{font-size:7.2pt}
.ans ul{margin:.2mm 0 0;padding-left:4mm}.ans li{margin:0 0 .2mm}
table.gl td{padding:.75mm 1.1mm;line-height:1.25}
""",
)
add = DOC.add


# ------------------------------------------------------------------ helpers
def Q(n, title):
    return f'<div class="q">{n}. {title}</div>'


def A(html):
    return f'<div class="ans">{html}</div>'


def AN(answer, details=()):
    """Corrigé : réponse courte en gras d'abord, puis les justifications en puces."""
    ul = ("<ul>" + "".join(f"<li>{d}</li>" for d in details) + "</ul>") if details else ""
    return f'<div class="ans"><p><b>{answer}</b></p>{ul}</div>'


def CLAIR(t):
    return BOX("En clair", t, "k")


def REFS(*pairs):
    """Ligne de renvois : REFS(("X1", "corrigé"), ("B3", "cours")) — numéros de page calculés au montage."""
    return '<p class="sm" style="margin:.4mm 0 1.4mm">' + " ".join(REF(c, l) for c, l in pairs) + "</p>"


def CODE(s):
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return f'<pre class="code">{s}</pre>'


ARROW = '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#000"/></marker></defs>'


def _box(x, y, w, h, lines, fill="#fff", fg="#000", fs=8.8, dash=False):
    d = ' stroke-dasharray="3 2"' if dash else ""
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{fill}" stroke="#000" stroke-width="1.1"{d}/>']
    n = len(lines)
    for i, t in enumerate(lines):
        ty = y + h / 2 + (i - (n - 1) / 2) * (fs + 2) + fs / 3
        wgt = "700" if i == 0 else "400"
        out.append(f'<text x="{x + w / 2}" y="{ty:.1f}" font-size="{fs if i == 0 else fs - 1}" font-weight="{wgt}" text-anchor="middle" fill="{fg}">{t}</text>')
    return "".join(out)


def _ar(x1, y1, x2, y2, label="", lx=None, ly=None, dash=False):
    d = ' stroke-dasharray="3 2"' if dash else ""
    s = f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#000" stroke-width="1.1" marker-end="url(#ah)"{d}/>'
    if label:
        s += f'<text x="{lx if lx is not None else (x1 + x2) / 2}" y="{ly if ly is not None else (y1 + y2) / 2 - 3}" font-size="7.8" text-anchor="middle">{label}</text>'
    return s


def _svg(w, h, body):
    return f'<svg class="dg" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">{ARROW}{body}</svg>'


SVG_GAN = _svg(400, 150, "".join([
    _box(4, 14, 62, 34, ["Bruit z", "N(0,1), dim 100"]),
    _ar(66, 31, 96, 31),
    _box(96, 8, 84, 46, ["GÉNÉRATEUR G", "ConvTranspose", "bruit → image"], fill="#000", fg="#fff"),
    _ar(180, 31, 214, 31, "G(z)"),
    _box(214, 14, 60, 34, ["Image", "générée (faux)"], dash=True),
    _box(214, 92, 60, 34, ["Image réelle", "dataset (x)"]),
    _ar(274, 31, 300, 62), _ar(274, 109, 300, 82),
    _box(300, 50, 96, 44, ["DISCRIMINATEUR D", "Conv2d → 1 logit", "réel (1) ou faux (0) ?"], fill="#000", fg="#fff"),
    _ar(348, 94, 348, 136),
    '<text x="348" y="146" font-size="7.8" text-anchor="middle" font-weight="700">perte BCE</text>',
    '<path d="M300,140 L138,140 L138,58" fill="none" stroke="#000" stroke-width="1" stroke-dasharray="3 2" marker-end="url(#ah)"/>',
    '<text x="200" y="135" font-size="7.8" text-anchor="middle">gradient : G apprend à tromper D</text>',
]))

SVG_BBOX = _svg(400, 170, "".join([
    '<rect x="30" y="18" width="250" height="140" fill="#f4f4f4" stroke="#000" stroke-width="1.2"/>',
    '<text x="30" y="12" font-size="7.8" font-weight="700">(0, 0) origine = coin HAUT-GAUCHE</text>',
    _ar(30, 18, 300, 18), '<text x="306" y="21" font-size="8" font-weight="700">x →</text>',
    _ar(30, 18, 30, 166), '<text x="12" y="166" font-size="8" font-weight="700">y ↓</text>',
    '<rect x="100" y="55" width="110" height="70" fill="none" stroke="#000" stroke-width="2"/>',
    '<circle cx="155" cy="90" r="2.6" fill="#000"/><text x="160" y="88" font-size="7.8">(xc, yc)</text>',
    '<text x="100" y="51" font-size="7.8">(xmin, ymin)</text>', '<text x="214" y="131" font-size="7.8">(xmax, ymax)</text>',
    '<line x1="100" y1="139" x2="210" y2="139" stroke="#000" stroke-dasharray="2 2"/><text x="132" y="151" font-size="7.8">w = xmax − xmin</text>',
    '<line x1="218" y1="55" x2="218" y2="125" stroke="#000" stroke-dasharray="2 2"/><text x="222" y="80" font-size="7.8">h</text>',
    '<text x="290" y="60" font-size="7.8" font-weight="700">Image W × H</text>',
    '<text x="290" y="74" font-size="7.8">x croît vers la droite</text>',
    '<text x="290" y="86" font-size="7.8">y croît vers le BAS</text>',
    '<text x="290" y="98" font-size="7.8">(inverse du repère</text>',
    '<text x="290" y="108" font-size="7.8">mathématique)</text>',
]))

# ------------------------------------------------------------------ schémas des pages résumé (x0)
SVG_NEURON = _svg(400, 98, "".join(
    [f'<circle cx="22" cy="{y}" r="10" fill="#fff" stroke="#000" stroke-width="1.1"/><text x="22" y="{y + 3}" font-size="8" text-anchor="middle" font-weight="700">x{i + 1}</text>'
     for i, y in enumerate((16, 44, 72))]
    + [_ar(32, y, 146, 44) for y in (16, 44, 72)]
    + ['<text x="86" y="22" font-size="7.8">w1</text>', '<text x="86" y="41" font-size="7.8">w2</text>', '<text x="86" y="66" font-size="7.8">w3</text>',
       '<circle cx="164" cy="44" r="17" fill="#000" stroke="#000"/><text x="164" y="47" font-size="8" text-anchor="middle" fill="#fff" font-weight="700">Σ + b</text>',
       _ar(181, 44, 222, 44, "z"),
       _box(222, 28, 74, 32, ["f(z)", "activation"]),
       _ar(296, 44, 334, 44),
       '<text x="340" y="48" font-size="10" font-weight="700">ŷ</text>',
       '<text x="200" y="94" font-size="7.8" text-anchor="middle">z = w1·x1 + w2·x2 + w3·x3 + b     puis     ŷ = f(z)  (ReLU, sigmoïde, softmax…)</text>']))

SVG_TASKS = _svg(400, 122, "".join([
    '<text x="67" y="11" font-size="7.8" text-anchor="middle" font-weight="700">CLASSIFICATION</text>',
    '<text x="200" y="11" font-size="7.8" text-anchor="middle" font-weight="700">LOCALISATION</text>',
    '<text x="333" y="11" font-size="7.8" text-anchor="middle" font-weight="700">DÉTECTION</text>',
    '<rect x="5" y="16" width="124" height="78" fill="#f4f4f4" stroke="#000" stroke-width="1.1"/>',
    '<rect x="138" y="16" width="124" height="78" fill="#f4f4f4" stroke="#000" stroke-width="1.1"/>',
    '<rect x="271" y="16" width="124" height="78" fill="#f4f4f4" stroke="#000" stroke-width="1.1"/>',
    '<ellipse cx="67" cy="58" rx="22" ry="16" fill="#bbb"/><text x="67" y="36" font-size="7.8" text-anchor="middle">« chat » 0,92</text>',
    '<ellipse cx="200" cy="58" rx="22" ry="16" fill="#bbb"/><rect x="175" y="39" width="50" height="38" fill="none" stroke="#000" stroke-width="1.8"/>',
    '<text x="200" y="35" font-size="7.8" text-anchor="middle">chat</text>',
    '<ellipse cx="305" cy="62" rx="18" ry="13" fill="#bbb"/><rect x="284" y="46" width="42" height="32" fill="none" stroke="#000" stroke-width="1.8"/>',
    '<text x="305" y="42" font-size="7.8" text-anchor="middle">chat 0,91</text>',
    '<ellipse cx="363" cy="58" rx="16" ry="18" fill="#888"/><rect x="344" y="37" width="38" height="42" fill="none" stroke="#000" stroke-width="1.8" stroke-dasharray="4 2"/>',
    '<text x="363" y="33" font-size="7.8" text-anchor="middle">chien 0,88</text>',
    '<text x="67" y="105" font-size="7.8" text-anchor="middle">QUOI ? → 1 étiquette</text>',
    '<text x="200" y="105" font-size="7.8" text-anchor="middle">QUOI + OÙ ? → 1 boîte</text>',
    '<text x="333" y="105" font-size="7.8" text-anchor="middle">QUOI + OÙ pour CHAQUE objet</text>',
    '<text x="200" y="118" font-size="7.8" text-anchor="middle">segmentation (en plus) : le masque exact, pixel par pixel</text>',
]))

SVG_GRID = _svg(400, 104, "".join(
    [f'<line x1="{10 + 30 * i}" y1="8" x2="{10 + 30 * i}" y2="98" stroke="#000" stroke-width="{1.2 if i in (0, 3) else .6}"/>' for i in range(4)]
    + [f'<line x1="10" y1="{8 + 30 * i}" x2="100" y2="{8 + 30 * i}" stroke="#000" stroke-width="{1.2 if i in (0, 3) else .6}"/>' for i in range(4)]
    + ['<rect x="70" y="38" width="30" height="30" fill="#ddd" stroke="#000" stroke-width="1.4"/>',
       '<rect x="52" y="22" width="56" height="48" fill="none" stroke="#000" stroke-width="1.6" stroke-dasharray="4 2"/>',
       '<circle cx="80" cy="46" r="2.8" fill="#000"/>',
       _ar(110, 53, 146, 53)]
    + [_box(146 + 34 * k, 40, 32, 24, [t], fs=8.4) for k, t in enumerate(("Pc", "bx", "by", "bh", "bw", "c1", "c2"))]
    + ['<text x="265" y="32" font-size="7.8" text-anchor="middle">la cellule grise contient le CENTRE de l\'objet → elle le prédit</text>',
       '<text x="265" y="80" font-size="7.8" text-anchor="middle" font-weight="700">1 cellule = B × 5 + C valeurs (ici 1 × 5 + 2 = 7)</text>',
       '<text x="265" y="94" font-size="7.8" text-anchor="middle">sortie du réseau = S × S × (B × 5 + C) (YOLOv1)</text>']))

# =================================================================== A méthode
add("A0", "A · Méthode", "Carte du module · comment réviser avec ce document", f"""
{H("La carte du module (de la base à l'examen)")}
{FLOW([("B Bases", "neurone, perte, CNN, LSTM"), ("C Tâches", "classer · localiser · détecter"), ("D YOLO", "grille, boîtes, IoU, NMS, mAP"), ("E GAN", "G contre D, DCGAN, deepfake"), ("F · G TP", "code PyTorch / Ultralytics")], dark=(2, 3))}
{H("Chaque partie suit le même ordre")}
{FLOW([("x0 Résumé", "schéma + l'essentiel"), ("xS Sujet", "énoncé SANS réponse"), ("Méthode", "indices, pas la solution"), ("Corrigé", "réponse rédigée"), ("Calculs", "pas à pas, vérifiés")], dark=(1,))}
{RESUME(["Un réseau de neurones = des couches de <b>neurones</b> (somme pondérée + activation) ; il apprend en <b>minimisant une perte</b> par rétropropagation (B).",
 "Le <b>CNN</b> lit les images (filtres → feature maps → pooling → dense) ; le <b>LSTM</b> lit les séquences (mémoire + 3 portes) (B3, B4).",
 "<b>Détection</b> = classification + localisation ; <b>YOLO</b> le fait en un seul passage (one-stage) (C1, D1).",
 "YOLO : grille S × S → boîtes + confiance + classes → seuil → <b>NMS</b> ; on évalue avec <b>IoU</b> et <b>mAP</b> (D2-D5).",
 "<b>GAN</b> : un générateur fabrique, un discriminateur juge ; le <b>DCGAN</b> le fait avec des convolutions (E1-E3).",
 "Les calculs tombent toujours sur les mêmes formules : taille de sortie, nombre de paramètres, IoU, précision / rappel, tenseur YOLO (B6, B7, D9, D10, E6).",
 "Les deux vrais sujets (X : CNN + LSTM, Y : 20 questions Keras) sont reproduits <b>sans réponse</b> en XS1, YS1, YS2."])}
{PIEGES(["Lire le corrigé avant d'avoir essayé : on croit savoir, mais on ne sait pas le rédiger le jour J.",
 "Recopier une définition sans <b>exemple</b> : le correcteur attend un chiffre ou un cas du TP (128 × 128, 640, Fashion-MNIST).",
 "Oublier l'<b>unité</b> ou la <b>forme</b> d'un résultat : « 126 × 126 × 32 », pas « 126 »."])}
{KEY("Ordre de travail conseillé : lire x0 → faire xS seul (chronomètre) → relire la méthode → comparer avec le corrigé → refaire les calculs sans regarder.")}
""")

add("A1", "A · Méthode", "Les examens · comment répondre · plan du document", f"""
{T(["Sujet réel", "Contenu", "Corrigé"], [
 ["<b>Examen S1 2025-26</b> · Pr Nabil LAMII · 2 h · documents autorisés", "Ex. 1 étude de cas <b>CNN</b> (images 128 × 128, pièce conforme / défectueuse) · Ex. 2 étude de cas <b>LSTM</b> (ventes journalières, séquences de 30 jours)", "<b>X1-X2</b>"],
 ["<b>DS S1 2026-27</b> · Pr Adil CHERGUI · 2 h · documents autorisés", "Partie 1 : 11 questions de compréhension (perceptron, dense, dropout, flatten, époque, frameworks, perte, filtre, feature map, augmentation) · Partie 2 : 9 questions d'<b>analyse de code Keras</b>", "<b>Y1-Y4</b>"]], [28, 58, 14])}
{H("Gabarit d'une bonne réponse (4 à 6 lignes)")}
{OL(["<b>Définition</b> précise (une phrase avec les mots du cours).", "<b>Rôle / fonctionnement</b> : à quoi ça sert, comment ça marche.", "<b>Exemple</b> chiffré ou tiré du TP (Fashion-MNIST, trafic, 640 × 640…).", "<b>Comparaison / limite</b> : avec quoi ne pas confondre, quand ça échoue."])}
{H("Où trouver quoi")}
{T(["Thème de la liste de révision", "Page"], [
 ["Définition, architecture, fonctionnement, éléments d'un GAN", "E1 E2"], ["GAN vs DCGAN", "E3"], ["Deepfake, application des GAN", "E5"],
 ["YOLO : définition, rôle, avantages · YOLO vs MediaPipe vs OpenCV", "D1 D8"], ["Fonctionnement de YOLO et source de son entraînement", "D2"],
 ["Bounding boxes : origine, direction des axes · formules xmin, xmax, ymin, ymax, xc, yc", "D3"], ["IoU · NMS · mAP", "D4 D5"],
 ["Pourquoi YOLO ne détecte pas certains objets", "D6"], ["Personnaliser YOLO (nouvelles classes) étape par étape", "D7"],
 ["Google Colab : définition et rôles", "B5"], ["Classification vs détection", "C1"], ["Code DCGAN et YOLO expliqué + réponses du TP", "F1-F5 · G1-G3"]], [80, 20])}
{KEY("Documents autorisés ne veut pas dire « pas besoin d'apprendre » : 2 h passent vite. Connais les définitions D, E et B par cœur ; garde ce document pour les formules et le code.")}
""")

# =================================================================== B bases
B = "B · Bases du Deep Learning"

add("B0", B, "Résumé : du neurone au réseau qui apprend", f"""
{H("1 neurone")}
{SVG_NEURON}
{H("La boucle d'apprentissage (répétée à chaque lot, pendant plusieurs époques)")}
{FLOW([("Lot", "128 exemples + vraies étiquettes y"), ("Propagation", "couche par couche → prédiction ŷ"), ("Perte", "L(y, ŷ) : BCE, CCE ou MSE"), ("Rétro-propagation", "gradients ∂L/∂w"), ("Optimiseur", "w ← w − η · ∂L/∂w")], dark=(2,))}
{H("Les deux familles du module")}
{FLOW([("CNN image", "Conv + ReLU"), ("Pooling", "÷ 2 la taille"), ("Flatten", "3D → vecteur"), ("Dense", "décider"), ("Sortie", "sigmoïde / softmax")], dark=(0,))}
{FLOW([("LSTM séquence", "30 jours × 1"), ("Portes", "oubli · entrée · sortie"), ("Mémoire", "c<sub>t</sub> mise à jour par +"), ("Dense", "combiner"), ("Sortie", "linéaire (régression)")], dark=(0,))}
{RESUME(["<b>Neurone</b> : somme pondérée + biais, puis activation non linéaire (B1).",
 "<b>Sortie</b> : sigmoïde = binaire · softmax = multiclasse · linéaire = régression. La perte va avec : BCE · CCE · MSE.",
 "<b>Époque</b> = 1 passage sur toutes les données ; itérations = dataset ÷ batch (B2).",
 "<b>Overfitting</b> → dropout, data augmentation, plus de données, early stopping.",
 "<b>CNN</b> : filtres partagés → peu de paramètres ; profondeur 32 → 64 → 128 (B3).",
 "<b>LSTM</b> : corrige la disparition du gradient des RNN grâce à la cellule mémoire (B4)."])}
{REFS(("B6", "calculs CNN"), ("B7", "calculs activations / LSTM"), ("BS1", "examen blanc"))}
{KEY("Retiens les 3 couples sortie / perte : sigmoïde + binary CE · softmax + categorical CE · linéaire + MSE. Ils tombent à chaque examen.")}
""")

add("BS1", B, "Sujet blanc 1 — calculs CNN (tailles, paramètres)", f"""
{SUJET("Examen blanc · Deep Learning · ≈ 30 min · documents autorisés · calculatrice", '''
<p>Une entreprise classe des images industrielles en niveaux de gris <b>128 × 128</b> (classe 0 conforme, classe 1 défectueuse). On propose le CNN suivant (convolutions : stride 1, sans padding ; pooling 2 × 2, stride 2) :</p>
<p style="font-family:Consolas,monospace;font-size:7pt">Input(128, 128, 1) → Conv2D(32, 3×3) → MaxPool(2×2) → Conv2D(64, 3×3) → MaxPool(2×2) → Conv2D(128, 3×3) → MaxPool(2×2) → Flatten → Dense(128) → Dense(1, sigmoïde)</p>
<p><b>Exercice 1 (6 pts).</b> (1) Donner la forme de sortie (H × W × C) de chaque couche. (2) Combien de valeurs sort la couche Flatten ?</p>
<p><b>Exercice 2 (6 pts).</b> (1) Calculer le nombre de paramètres de chaque Conv2D et de chaque Dense. (2) Quelle couche a le plus de paramètres ? Pourquoi ?</p>
<p><b>Exercice 3 (4 pts).</b> On remplace tout le CNN par un MLP : Flatten puis Dense(512) directement sur l'image. Nombre de poids de cette couche ? Conclure : pourquoi un CNN ?</p>
<p><b>Exercice 4 (4 pts).</b> (1) Taille de sortie de Conv2D(32, 3×3) avec <b>padding = « same »</b> (P = 1) ? (2) Et d'une Conv2d(1, 64, kernel 4, stride 2, padding 1) sur une image 28 × 28 ? (3) 60 000 images, batch 128, drop_last : combien d'itérations par époque ?</p>''')}
{METHODE(["<b>Ex. 1</b> : applique O = (W − K + 2P) / S + 1 à chaque convolution ; le pooling 2 × 2 <b>divise par 2</b> (partie entière). La profondeur C = nombre de filtres. Flatten = H × W × C.",
 "<b>Ex. 2</b> : Conv : (K × K × C<sub>entrée</sub> + 1) × nb_filtres — C<sub>entrée</sub> = profondeur de la couche <b>précédente</b> (1, puis 32, puis 64). Dense : (n<sub>entrée</sub> + 1) × n<sub>sortie</sub>. Pooling et Flatten : 0 paramètre.",
 "<b>Ex. 3</b> : 128 × 128 = nombre d'entrées ; multiplie par 512. Compare avec la Conv2D(32) de l'ex. 2 (idée : poids partagés).",
 "<b>Ex. 4</b> : même formule avec P = 1 ; puis avec K = 4, S = 2, P = 1 (c'est la 1re couche du discriminateur DCGAN, F2). Itérations = 60 000 ÷ 128, partie entière."])}
{REFS(("B6", "corrigé"), ("B6B", "suite"), ("B3", "cours CNN"), ("X1", "examen réel"))}
""")

add("BS2", B, "Sujet blanc 2 — activations, pertes, LSTM, régression", f"""
{SUJET("Examen blanc · Deep Learning · ≈ 30 min · documents autorisés · calculatrice", '''
<p><b>Exercice 1 (5 pts) — activations.</b> (1) Calculer σ(0), σ(2) et σ(−1) avec σ(x) = 1 / (1 + e<sup>−x</sup>). (2) Un réseau à 3 classes sort les scores (logits) [2 ; 1 ; 0,1]. Calculer les probabilités softmax. Quelle classe est prédite ?</p>
<p><b>Exercice 2 (4 pts) — pertes.</b> (1) Vraie classe y = 1. Calculer la binary cross-entropy pour ŷ = 0,9 puis pour ŷ = 0,1. Que constatez-vous ? (2) Sortie softmax [0,05 ; 0,85 ; 0,07 ; 0,03], vraie classe = 1 (one-hot [0, 1, 0, 0]) : calculer la categorical cross-entropy.</p>
<p><b>Exercice 3 (6 pts) — LSTM.</b> On prédit la vente du jour J + 1 à partir de <b>30 jours</b> (1 variable). Modèle : Input(30, 1) → LSTM(64, return_sequences=True) → Dropout(0,2) → LSTM(32) → Dense(16, ReLU) → Dense(1). (1) Nombre de paramètres de chaque couche. (2) Pourquoi la dernière couche n'a-t-elle pas d'activation ?</p>
<p><b>Exercice 4 (5 pts) — métriques.</b> Ventes réelles y = [100 ; 120 ; 90], prédites ŷ = [110 ; 115 ; 90]. Calculer MAE, MSE et RMSE. Laquelle s'exprime en « nombre de ventes » ?</p>''')}
{METHODE(["<b>Ex. 1</b> : e<sup>0</sup> = 1, e<sup>−2</sup> ≈ 0,135, e<sup>1</sup> ≈ 2,718. Softmax : calcule chaque e<sup>score</sup>, fais la somme, divise. Vérifie que la somme des probabilités vaut 1.",
 "<b>Ex. 2</b> : BCE avec y = 1 → L = −ln(ŷ). CCE avec un one-hot → seule la vraie classe compte : L = −ln(ŷ<sub>vraie</sub>).",
 "<b>Ex. 3</b> : LSTM = 4 × (n<sub>h</sub> × (n<sub>h</sub> + n<sub>x</sub>) + n<sub>h</sub>) — 4 car 3 portes + 1 candidat. n<sub>x</sub> = taille de l'entrée de la couche (1, puis 64). Dropout : 0. Dense : (n<sub>entrée</sub> + 1) × n<sub>sortie</sub>.",
 "<b>Ex. 4</b> : écris le tableau des erreurs (y − ŷ), puis |erreur| et erreur². Moyenne, puis racine pour RMSE."])}
{REFS(("B7", "corrigé 1-2"), ("B7B", "corrigé 3-4"), ("B4", "cours LSTM"), ("X2", "examen réel"))}
""")

add("B1", B, "Neurone, perceptron, MLP, couche dense, activations", f"""
{CLAIR("Le <b>Deep Learning</b> (apprentissage profond) = branche du machine learning qui utilise des <b>réseaux de neurones à plusieurs couches</b>.<br>Il apprend <b>seul</b> des représentations à partir des données brutes (images, texte, son), sans extraction manuelle des caractéristiques.")}
{T(["Notion", "Définition", "Formule / exemple"], [
 ["<b>Neurone artificiel</b>", "Fait une somme pondérée de ses entrées, ajoute un biais, puis applique une fonction d'activation", "y = f(Σ w<sub>i</sub>x<sub>i</sub> + b)"],
 ["<b>Perceptron</b> (Rosenblatt, 1958)", "Le neurone le plus simple : 1 couche, sortie binaire par une fonction seuil ; classifieur <b>linéaire</b> (ne résout pas XOR)", "y = 1 si w·x + b &gt; 0 sinon 0"],
 ["<b>MLP</b> (perceptron multicouche)", "Couche d'entrée + couches <b>cachées</b> + couche de sortie, entièrement connectées ; les activations non linéaires lui permettent d'apprendre des frontières non linéaires", "784 → 128 → 10"],
 ["<b>Couche dense</b> (entièrement connectée)", "Chaque neurone est relié à <b>tous</b> les neurones de la couche précédente ; nombre de poids = entrées × neurones + biais", "Dense(128) après 3 136 entrées : 3 136 × 128 + 128 = 401 536 paramètres"]], [18, 52, 30], cls="t ct")}
{H("Fonctions d'activation (non-linéarité)")}
{T(["Fonction", "Formule", "Sortie", "Usage"], [
 ["<b>ReLU</b>", "max(0, x)", "[0, +∞[", "Couches cachées (rapide, limite la disparition du gradient)"],
 ["<b>LeakyReLU</b>", "x si x &gt; 0, sinon 0,2x", "]−∞, +∞[", "Discriminateur des GAN (gradient jamais nul)"],
 ["<b>Sigmoïde</b>", "1 / (1 + e<sup>−x</sup>)", "]0, 1[", "Sortie <b>binaire</b> (probabilité d'une classe)"],
 ["<b>Softmax</b>", "exp(x<sub>i</sub>) / Σ exp(x<sub>j</sub>)", "probabilités, somme = 1", "Sortie <b>multiclasse</b> (une classe parmi K)"],
 ["<b>Tanh</b>", "(e<sup>x</sup> − e<sup>−x</sup>) / (e<sup>x</sup> + e<sup>−x</sup>)", "]−1, 1[", "Sortie du générateur GAN, cellules LSTM"],
 ["<b>Linéaire</b>", "x", "ℝ", "Sortie de <b>régression</b> (prédire une valeur)"]], [15, 30, 20, 35], cls="t ct")}
{KEY("Sans activation non linéaire, empiler des couches revient à une seule couche linéaire : c'est la non-linéarité qui rend le réseau « profond » utile.")}
""")

add("B2", B, "Apprentissage : perte, optimiseur, époque, surapprentissage", f"""
{T(["Notion", "Définition"], [
 ["<b>Fonction de perte</b> (loss)", "Mesure l'écart entre prédiction et vérité ; l'entraînement cherche à la <b>minimiser</b>.<br>Binaire : <b>binary cross-entropy</b> · multiclasse : <b>categorical cross-entropy</b> · régression : <b>MSE</b> / MAE"],
 ["<b>Rétropropagation</b>", "Calcule le gradient de la perte par rapport à chaque poids, de la sortie vers l'entrée (règle de dérivation en chaîne)"],
 ["<b>Optimiseur</b>", "Met à jour les poids avec ces gradients : w ← w − η · ∂L/∂w. <b>SGD</b> (pas fixe), <b>Adam</b> (pas adaptatif par poids, le plus utilisé)"],
 ["<b>Taux d'apprentissage</b> η", "Taille du pas : trop grand → diverge ; trop petit → très lent (DCGAN : 0,0002)"],
 ["<b>Batch</b> (lot)", "Nombre d'exemples traités avant une mise à jour des poids (ex. 128)"],
 ["<b>Itération</b>", "Une mise à jour = un batch. Itérations par époque = taille du dataset ÷ batch (60 000 ÷ 128 = 468)"],
 ["<b>Époque</b> (epoch)", "<b>Un passage complet</b> du réseau sur toutes les données d'entraînement"],
 ["<b>Surapprentissage</b> (overfitting)", "Le modèle apprend par cœur l'entraînement : très bon sur train, mauvais sur validation / test.<br><b>Remèdes</b> : plus de données, <b>data augmentation</b>, <b>dropout</b>, régularisation, early stopping (arrêt anticipé), modèle plus petit"],
 ["<b>Sous-apprentissage</b>", "Modèle trop simple ou trop peu entraîné : mauvais partout"],
 ["<b>Dropout</b>", "Pendant l'entraînement, <b>désactive aléatoirement</b> une fraction des neurones (ex. 50 %) à chaque itération.<br>→ le réseau ne dépend d'aucun neurone en particulier → moins de surapprentissage. Désactivé en prédiction"],
 ["<b>Data augmentation</b>", "Créer de nouvelles images d'entraînement par transformations (rotation, zoom, décalage, retournement, luminosité).<br><b>Quand</b> : données <b>peu nombreuses</b> ou <b>déséquilibrées</b>, ou pour rendre le modèle robuste"],
 ["<b>Batch Normalization</b>", "Normalise les activations de chaque couche sur le lot (moyenne 0, variance 1, puis γ, β appris) → apprentissage plus rapide et plus stable"],
 ["<b>Train / validation / test</b>", "Train = apprendre les poids · validation = régler les hyperparamètres et surveiller l'overfitting · test = note finale, jamais vue"]], [22, 78])}
""")

add("B3", B, "CNN : convolution, filtre, feature map, pooling, flatten", f"""
{CLAIR("Un <b>CNN</b> (réseau de neurones convolutif) est un réseau spécialisé pour les images : des <b>filtres</b> glissent sur l'image pour détecter des motifs locaux (bords → textures → formes → objets), puis des couches denses décident de la classe.")}
<div class="flow"><div class="st"><b>Entrée</b>H × W × C</div><div class="ar">→</div><div class="st"><b>Conv + ReLU</b>extraire des motifs</div><div class="ar">→</div><div class="st"><b>Pooling</b>réduire la taille</div><div class="ar">→</div><div class="st"><b>Flatten</b>3D → vecteur</div><div class="ar">→</div><div class="st"><b>Dense</b>combiner</div><div class="ar">→</div><div class="st"><b>Sortie</b>sigmoïde / softmax</div></div>
{T(["Élément", "Rôle"], [
 ["<b>Filtre / kernel</b>", "Petite matrice de poids <b>appris</b> (3 × 3, 5 × 5) qui glisse sur l'image ; chaque filtre détecte <b>un motif</b> (bord vertical, coin, texture). Ses poids sont partagés sur toute l'image"],
 ["<b>Convolution</b>", "Produit terme à terme filtre × zone de l'image, sommé, en tout point → une carte de réponses"],
 ["<b>Feature map</b> (carte de caractéristiques)", "Sortie d'un filtre : indique <b>où</b> dans l'image le motif est présent. 32 filtres → 32 feature maps"],
 ["<b>Stride / padding</b>", "Pas de déplacement du filtre / bordure de zéros ajoutée (« same » garde la taille)"],
 ["<b>Pooling</b> (max / average)", "Réduit la taille des cartes (2 × 2 → divise par 2) en gardant l'information forte : moins de calcul, invariance aux petits décalages"],
 ["<b>Flatten</b>", "Aplatit les cartes 3D (H × W × C) en un <b>vecteur 1D</b> pour les couches denses (7 × 7 × 64 → 3 136)"],
 ["<b>Couche dense finale</b>", "Combine toutes les caractéristiques pour décider ; dernière couche = autant de neurones que de classes"]], [24, 76])}
<div class="calc">Taille de sortie d'une convolution : O = (W − K + 2P) / S + 1     ex. W = 128, K = 3, P = 0, S = 1 → 126<br>Paramètres d'une Conv2D : (K × K × C<sub>entrée</sub> + 1) × nb_filtres     ex. Conv2D(32, (3,3)) sur RGB : (3·3·3 + 1) × 32 = 896</div>
{KEY("Plusieurs couches de convolution = hiérarchie : les premières voient des bords, les suivantes des formes, les dernières des objets. On augmente souvent le nombre de filtres (32 → 64 → 128) quand la taille spatiale diminue.")}
""")

add("B4", B, "RNN et LSTM : séquences et séries temporelles", f"""
{T(["", "RNN classique", "LSTM (Long Short-Term Memory)"], [
 ["Principe", "Une boucle : l'état caché h<sub>t</sub> = f(W·x<sub>t</sub> + U·h<sub>t−1</sub>) transporte la mémoire d'un pas à l'autre", "RNN avec une <b>cellule mémoire</b> c<sub>t</sub> et 3 <b>portes</b> qui décident quoi oublier, ajouter et sortir"],
 ["Limite", "<b>Disparition / explosion du gradient</b> : en rétropropageant sur beaucoup de pas, le gradient est multiplié de nombreuses fois → il tend vers 0 (ou explose) → oublie le passé lointain", "La cellule est mise à jour par <b>addition</b> (c<sub>t</sub> = f·c<sub>t−1</sub> + i·c̃) → le gradient circule sur de longues séquences"],
 ["Usage", "Séquences courtes", "Séries temporelles, texte, parole (dépendances longues)"]], [12, 44, 44])}
{H("Les 3 portes d'une cellule LSTM (σ = sigmoïde, valeurs entre 0 et 1)")}
<div class="calc">f<sub>t</sub> = σ(W<sub>f</sub>·[h<sub>t−1</sub>, x<sub>t</sub>] + b<sub>f</sub>)          porte d'OUBLI : 0 = tout oublier, 1 = tout garder de c<sub>t−1</sub><br>i<sub>t</sub> = σ(W<sub>i</sub>·[h<sub>t−1</sub>, x<sub>t</sub>] + b<sub>i</sub>) ; c̃<sub>t</sub> = tanh(W<sub>c</sub>·[h<sub>t−1</sub>, x<sub>t</sub>] + b<sub>c</sub>)   porte d'ENTRÉE + candidat<br>c<sub>t</sub> = f<sub>t</sub> ⊙ c<sub>t−1</sub> + i<sub>t</sub> ⊙ c̃<sub>t</sub>                  nouvelle mémoire<br>o<sub>t</sub> = σ(W<sub>o</sub>·[h<sub>t−1</sub>, x<sub>t</sub>] + b<sub>o</sub>) ; h<sub>t</sub> = o<sub>t</sub> ⊙ tanh(c<sub>t</sub>)   porte de SORTIE</div>
{T(["Porte", "Question qu'elle se pose", "Exemple ventes"], [
 ["<b>Forget gate</b>", "Que faut-il effacer de la mémoire ?", "Oublier un pic exceptionnel ancien"], ["<b>Input gate</b>", "Quelle nouvelle information stocker ?", "Retenir une hausse due à une promotion"],
 ["<b>Output gate</b>", "Quelle partie de la mémoire sortir maintenant ?", "Exposer la tendance utile pour prédire demain"]], [18, 42, 40])}
{H("Métriques de régression")}
{T(["Métrique", "Formule", "Lecture"], [["<b>MAE</b>", "(1/n) Σ |y − ŷ|", "Erreur moyenne dans l'unité (ex. 12 ventes)"], ["<b>MSE</b>", "(1/n) Σ (y − ŷ)²", "Pénalise fort les grosses erreurs (perte d'entraînement)"],
 ["<b>RMSE</b>", "√MSE", "Comme MSE mais dans l'unité de y"], ["<b>MAPE</b>", "(100/n) Σ |y − ŷ| / |y|", "Erreur en % (attention si y ≈ 0)"], ["<b>R²</b>", "1 − SS<sub>res</sub> / SS<sub>tot</sub>", "Part de variance expliquée (1 = parfait)"]], [14, 32, 54])}
""")

add("B5", B, "Frameworks (TensorFlow/Keras, PyTorch) · Google Colab", f"""
{T(["Framework", "Créé par", "Particularité"], [
 ["<b>TensorFlow + Keras</b>", "Google", "Keras = API haut niveau simple (Sequential, compile, fit) ; déploiement mobile / web / serveur (TF Lite, TF Serving) ; utilisé dans le DS (Conv2D, Dense, ImageDataGenerator)"],
 ["<b>PyTorch</b>", "Meta (Facebook)", "Graphe <b>dynamique</b>, code très « Python », boucle d'entraînement écrite à la main ; dominant en recherche ; utilisé dans le TP DCGAN"],
 ["<b>Ultralytics</b>", "Ultralytics (sur PyTorch)", "Bibliothèque YOLO prête à l'emploi : train / val / predict / export en une ligne ; utilisée dans le TP YOLO"],
 ["<b>OpenCV</b>", "Intel (1999)", "Traitement d'images (lecture, dessin, redimensionnement), pas un framework d'apprentissage profond"]], [20, 16, 64])}
{H("Google Colab (Colaboratory) : définition")}
<p class="sm"><b>Google Colab</b> est un service <b>gratuit</b> de Google, dans le <b>cloud</b>, qui permet d'écrire et d'exécuter des <b>notebooks Jupyter</b> (cellules de code Python + texte) directement dans le navigateur, sans rien installer, avec accès à des <b>GPU / TPU</b>.</p>
{T(["Rôle", "Dans nos TP"], [
 ["<b>Fournir un GPU gratuit</b> (ex. NVIDIA T4)", "Entraîner un DCGAN ou YOLO en minutes au lieu d'heures : Exécution → Modifier le type d'exécution → T4 GPU"],
 ["<b>Environnement prêt</b>", "Python, PyTorch, TensorFlow, OpenCV préinstallés ; le reste avec <i>!pip install ultralytics</i>"],
 ["<b>Stockage via Google Drive</b>", "<i>drive.mount('/content/drive')</i> : datasets et poids (best.pt) gardés après la session"],
 ["<b>Partage et collaboration</b>", "Notebook partagé comme un Google Doc, commentaires, versions"],
 ["<b>Mélanger code, résultats et explications</b>", "Courbes, images générées, tableaux affichés sous chaque cellule"]], [34, 66])}
{KEY("Limites de Colab : session limitée (≈ 12 h, coupure si inactif), fichiers de /content effacés à la fin (d'où Drive), GPU non garanti en version gratuite.")}
""")

add("B6", B, "Calculs CNN pas à pas (corrigé du sujet BS1)", f"""
{CALC([("Ex. 1.2 Flatten", "<b>14 × 14 × 128 = 25 088 valeurs</b>"),
 ("Ex. 2.2 Maximum", "<b>Dense(128) : 3 211 392 paramètres</b> — (25 088 + 1) × 128 : chaque entrée est reliée aux 128 neurones"),
 ("Ex. 3 MLP", "<b>8 388 608 poids</b> (≈ 8,4 millions) contre 320 pour Conv2D(32)"),
 ("Ex. 4", "<b>128 × 128</b> (same) · <b>14 × 14 × 64</b> (stride 2) · <b>468 itérations</b>")], title="Réponses du sujet BS1 (détails ci-dessous et en B6B)")}
{H("Ex. 1.1 et 2.1 — sortie et paramètres de chaque couche")}
{T(["Couche", "Calcul de la taille", "Sortie", "Paramètres"], [
 ["Input", "—", "128 × 128 × 1", "0"],
 ["Conv2D(32, 3×3)", "(128 − 3 + 0) / 1 + 1 = 126", "<b>126 × 126 × 32</b>", "(3·3·1 + 1) × 32 = <b>320</b>"],
 ["MaxPool 2×2", "⌊(126 − 2) / 2⌋ + 1 = 63", "<b>63 × 63 × 32</b>", "0"],
 ["Conv2D(64, 3×3)", "(63 − 3) / 1 + 1 = 61", "<b>61 × 61 × 64</b>", "(3·3·32 + 1) × 64 = <b>18 496</b>"],
 ["MaxPool 2×2", "⌊(61 − 2) / 2⌋ + 1 = 30", "<b>30 × 30 × 64</b>", "0"],
 ["Conv2D(128, 3×3)", "(30 − 3) / 1 + 1 = 28", "<b>28 × 28 × 128</b>", "(3·3·64 + 1) × 128 = <b>73 856</b>"],
 ["MaxPool 2×2", "28 / 2 = 14", "<b>14 × 14 × 128</b>", "0"],
 ["Flatten", "14 × 14 × 128", "<b>25 088</b>", "0"],
 ["Dense(128)", "—", "<b>128</b>", "(25 088 + 1) × 128 = <b>3 211 392</b>"],
 ["Dense(1, sigmoïde)", "—", "<b>1</b>", "(128 + 1) × 1 = <b>129</b>"]], [22, 32, 20, 26], cls="t ct")}
{CALC([("Formule", "O = (W − K + 2P) / S + 1     pooling : O = ⌊(W − K) / S⌋ + 1"),
 ("Remplacer", "Conv2D(32) : W = 128, K = 3 (filtre 3 × 3), P = 0 (pas de bordure), S = 1 (pas de 1)"),
 ("Calculer", "(128 − 3 + 0) / 1 + 1 = 125 + 1 = 126"),
 ("Conclure", "sortie <b>126 × 126 × 32</b> (32 filtres → 32 feature maps)")], title="Calcul 1 — taille de sortie d'une convolution")}
""")

add("B6B", B, "Calculs CNN pas à pas (corrigé BS1, suite)", f"""
{CALC([("Réponse", "<b>Conv2D(64) : 18 496 paramètres</b> · la plus lourde : <b>Dense(128), 3&nbsp;211&nbsp;392</b>"),
 ("Formule", "Conv : (K × K × C<sub>entrée</sub> + 1) × C<sub>sortie</sub>     Dense : (n<sub>entrée</sub> + 1) × n<sub>sortie</sub>"),
 ("Remplacer", "Conv2D(64) après 32 cartes : (3 × 3 × 32 + 1) × 64"),
 ("Calculer", "(288 + 1) × 64 = 289 × 64 = 18 496"),
 ("Conclure", "la Dense(128) (3 211 392) pèse plus que toutes les convolutions réunies (92 672) : c'est elle qui surapprend → Dropout")], title="Calcul 2 — nombre de paramètres (ex. 2)")}
{CALC([("MLP (ex. 3)", "<b>8 388 608 poids</b> (+ 512 biais) ≈ 8,4 millions : 16 384 entrées × 512 — contre 320 pour Conv2D(32)"),
 ("Same (ex. 4.1)", "<b>128 × 128</b> : (128 − 3 + 2 × 1) / 1 + 1 = 128 → la taille est conservée"),
 ("Stride 2 = pas de 2 (ex. 4.2)", "<b>14 × 14 × 64</b> : (28 − 4 + 2 × 1) / 2 + 1 = 26 / 2 + 1 = 14 ; paramètres (4·4·1 + 1) × 64 = 1 088"),
 ("Itérations (4.3)", "<b>468</b> : 60 000 / 128 = 468,75 → 468 lots complets (drop_last jette les 96 dernières images)")], title="Calcul 3 — MLP, padding, stride, itérations (ex. 3 et 4)")}
{BOX("Conclusion de l'ex. 3 — pourquoi un CNN ?", UL(["<b>Poids partagés</b> : un filtre 3 × 3 sert sur toute l'image → 320 paramètres au lieu de 8,4 millions.", "Moins de paramètres → moins de surapprentissage et de calcul ; le CNN garde aussi le <b>voisinage</b> des pixels (X1 q. 1)."]))}
{KEY("Contrôle rapide : la profondeur de sortie = nombre de filtres ; le « + 1 » = le biais de chaque filtre ; pooling et flatten n'ont aucun paramètre.")}
""")

add("B7", B, "Calculs activations, pertes, LSTM (corrigé BS2)", f"""
{CALC([("Réponse", "<b>σ(0) = 0,5 · σ(2) = 0,881 · σ(−1) = 0,269 · softmax = [0,659 ; 0,242 ; 0,099] → 1re classe</b>"),
 ("Sigmoïde", "σ(0) = 1 / (1 + 1) = 0,5 · σ(2) = 1 / (1 + 0,135) = 0,881 · σ(−1) = 1 / (1 + 2,718) = 0,269"),
 ("Softmax : exp", "e<sup>2</sup> = 7,389 · e<sup>1</sup> = 2,718 · e<sup>0,1</sup> = 1,105 → somme = 11,212"),
 ("Softmax : diviser", "7,389 / 11,212 = 0,659 · 2,718 / 11,212 = 0,242 · 1,105 / 11,212 = 0,099 (somme = 1)"),
 ("Conclure", "classe prédite = la 1re (argmax, 65,9 %) ; le plus grand score donne la plus grande probabilité")], title="Ex. 1 — sigmoïde et softmax")}
{CALC([("Réponse", "<b>BCE = 0,105 (ŷ = 0,9) et 2,303 (ŷ = 0,1) · CCE = 0,163</b>"),
 ("Formule BCE", "L = −[ y·ln(ŷ) + (1 − y)·ln(1 − ŷ) ] ; avec y = 1 → L = −ln(ŷ)"),
 ("Calculer", "ŷ = 0,9 → −ln(0,9) = 0,105 · ŷ = 0,1 → −ln(0,1) = 2,303"),
 ("Constater", "une erreur confiante coûte 22 fois plus : la perte punit fort les prédictions sûres et fausses"),
 ("CCE (Y4)", "L = −Σ y<sub>k</sub>·ln(ŷ<sub>k</sub>) = −ln(0,85) = 0,163 (seule la vraie classe compte)")], title="Ex. 2 — valeurs de pertes")}
{KEY("Couples à ne pas mélanger : sigmoïde + binary cross-entropy (binaire) · softmax + categorical cross-entropy (multiclasse).")}
""")

add("B7B", B, "Calculs LSTM et métriques (corrigé BS2, suite)", f"""
{CALC([("Réponse", "<b>LSTM(64) 16 896 · Dropout 0 · LSTM(32) 12 416 · Dense(16) 528 · Dense(1) 17 · total 29 857</b>"),
 ("Formule", "LSTM : 4 × (n<sub>h</sub> × (n<sub>h</sub> + n<sub>x</sub>) + n<sub>h</sub>)   (4 = portes f, i, o + candidat c̃)"),
 ("LSTM(64), n<sub>x</sub> = 1", "4 × (64 × 65 + 64) = 4 × (4 160 + 64) = 4 × 4 224 = 16 896"),
 ("LSTM(32), n<sub>x</sub> = 64", "4 × (32 × 96 + 32) = 4 × (3 072 + 32) = 4 × 3 104 = 12 416"),
 ("Dense", "Dropout : 0 · Dense(16) : (32 + 1) × 16 = 528 · Dense(1) : (16 + 1) × 1 = 17 · total 29 857"),
 ("Sortie (q. 2)", "<b>Dense(1) linéaire</b> : on prédit un nombre réel de ventes (régression), pas une probabilité")], title="Ex. 3 — paramètres du LSTM de l'examen X2")}
{CALC([("Réponse", "<b>MAE = 5 ventes · MSE = 41,67 (ventes²) · RMSE = 6,45 ventes</b>"),
 ("Erreurs", "y − ŷ = (−10 ; 5 ; 0) → |e| = (10 ; 5 ; 0) · e² = (100 ; 25 ; 0)"),
 ("MAE", "(10 + 5 + 0) / 3 = 5 ventes"),
 ("MSE · RMSE", "(100 + 25 + 0) / 3 = 41,67 (ventes²) · √41,67 = 6,45 ventes"),
 ("Conclure", "<b>MAE et RMSE</b> sont en ventes ; RMSE &gt; MAE car elle pénalise davantage la grosse erreur de 10")], title="Ex. 4 — métriques de régression")}
{KEY("Paramètres d'un LSTM : 4 × (n<sub>h</sub> × (n<sub>h</sub> + n<sub>x</sub>) + n<sub>h</sub>). Le « 4 » = 3 portes + 1 candidat ; n<sub>x</sub> = taille de l'entrée de la couche.")}
""")

# =================================================================== C classification / détection
add("C0", "C · Classification et détection", "Résumé : classer, localiser, détecter", f"""
{SVG_TASKS}
{FLOW([("Deux étapes", "1) proposer des régions (RPN)"), ("Puis", "2) classer chaque région"), ("Lent", "Faster R-CNN ≈ 5-17 FPS")], per_row=3)}
{FLOW([("Une étape", "boîtes + classes en 1 passage"), ("YOLO · SSD", "un seul CNN"), ("Temps réel", "YOLO ≈ 40-91 FPS")], dark=(0,), per_row=3)}
{RESUME(["<b>Classification</b> = QUOI (1 étiquette pour toute l'image, softmax).",
 "<b>Localisation</b> = QUOI + OÙ pour <b>un</b> objet (1 boîte).",
 "<b>Détection</b> = classification + localisation pour <b>chaque</b> objet (0, 1 ou plusieurs boîtes).",
 "<b>Segmentation</b> = le masque exact, pixel par pixel.",
 "Annotation : un dossier par classe (classification) contre un fichier .txt de boîtes par image (détection).",
 "Évaluation : accuracy / F1 (classification) contre IoU et <b>mAP</b> (détection)."])}
{PIEGES(["Dire que YOLO « classe l'image » : il <b>détecte</b> (boîtes + classes + confiance).", "Confondre one-stage (YOLO, SSD) et two-stage (R-CNN, Faster R-CNN)."])}
{REFS(("C1", "cours"), ("D1", "YOLO"))}
{KEY("Formule du cours à écrire telle quelle : détection = classification + localisation.")}
""")

add("C1", "C · Classification et détection", "Classification vs détection · détecteurs à 1 ou 2 étapes", f"""
{T(["Tâche", "Question", "Sortie", "Exemple"], [
 ["<b>Classification</b>", "QUOI est dans l'image ?", "Une étiquette + probabilité pour toute l'image", "« chat, 0,92 »"],
 ["<b>Localisation</b>", "OÙ est l'objet (un seul) ?", "Classe + une boîte", "chat + (x, y, w, h)"],
 ["<b>Détection d'objets</b>", "QUOI et OÙ, pour CHAQUE objet ?", "Liste de (boîte, classe, confiance)", "« cat 0,91 » encadré, + chien encadré"],
 ["<b>Segmentation</b>", "Quels PIXELS appartiennent à l'objet ?", "Masque pixel par pixel", "silhouette exacte du chat"]], [18, 26, 30, 26])}
{KEY("Détection = classification + localisation (formule du cours), pour un nombre variable d'objets dans la même image.")}
{T(["Critère", "Classification", "Détection"], [
 ["Nombre d'objets", "Un seul label pour l'image", "0, 1 ou plusieurs objets, chacun encadré"], ["Annotation des données", "Un nom de classe par image (dossier)", "Une boîte + classe par objet (fichier .txt)"],
 ["Sortie du réseau", "Vecteur de K probabilités (softmax)", "Boîtes + scores de confiance + classes"], ["Évaluation", "Accuracy, précision, rappel, F1", "IoU, précision, rappel, <b>mAP</b>"],
 ["Modèles", "CNN (VGG, ResNet), Dense(4, softmax)", "YOLO, SSD, Faster R-CNN"]], [22, 39, 39])}
{H("Détecteurs à deux étapes vs une étape (cours)")}
{T(["", "Deux étapes (two-stage)", "Une étape (one-stage)"], [
 ["Principe", "1) proposer des régions candidates (RPN) 2) classer et ajuster chaque région", "Prédiction <b>directe</b> des boîtes et classes en un seul passage"],
 ["Exemples", "R-CNN, Fast / Faster R-CNN, R-FCN, Mask R-CNN", "<b>YOLO</b>, SSD"],
 ["Vitesse", "Lente (Faster R-CNN ≈ 5-17 FPS)", "<b>Temps réel</b> (YOLO ≈ 40-91 FPS)"], ["Précision", "Historiquement plus précis, petits objets", "Aujourd'hui comparable (YOLO11s : mAP50 74,7 %)"]], [14, 43, 43])}
""")

# =================================================================== D YOLO
D = "D · YOLO (You Only Look Once)"

add("D0", D, "Résumé : YOLO de l'image aux boîtes finales", f"""
{FLOW([("Image", "640 × 640, normalisée"), ("Grille S × S", "la cellule du centre est responsable"), ("Boîtes", "Pc, bx, by, bh, bw + classes"), ("Seuil", "Pc &lt; conf → éliminée"), ("NMS", "IoU &gt; 0,5 → doublon supprimé"), ("Résultat", "boîte + classe + score")], dark=(4,), per_row=6)}
{SVG_GRID}
{RESUME(["<b>YOLO</b> = détecteur <b>one-stage</b> temps réel : un seul passage d'un CNN prédit boîtes, classes et confiances (D1).",
 "Architecture : <b>backbone</b> (extraire) → <b>neck</b> (fusionner les échelles) → <b>head</b> (prédire) ; poids pré-entraînés sur <b>COCO</b> (80 classes) (D2).",
 "Repère image : origine en <b>haut-gauche</b>, x vers la droite, y vers le <b>bas</b> ; format YOLO = classe xc yc w h <b>normalisés</b> (D3).",
 "<b>IoU</b> = intersection / union ; détection valide si IoU ≥ 0,5. <b>NMS</b> garde la boîte la plus sûre et supprime ses doublons (D4).",
 "<b>Précision</b> = TP / (TP + FP) · <b>rappel</b> = TP / (TP + FN) · <b>mAP</b> = moyenne des AP des classes (D5).",
 "Nouvelles classes → annoter, YAML (nc, names), partir de poids pré-entraînés, entraîner, évaluer le mAP (D7)."])}
{PIEGES(["Mettre y vers le haut : en image, y <b>descend</b>.", "Oublier de multiplier par la largeur <b>et</b> par la hauteur (image 640 × 480 : pas le même facteur).",
 "Union = A1 + A2 − intersection : ne pas oublier le « − intersection »."])}
{REFS(("DS1", "sujet blanc"), ("D9", "calculs boîtes / IoU"), ("D10", "calculs NMS / mAP"))}
{KEY("Phrase type : « YOLO découpe l'image en grille ; chaque cellule prédit des boîtes avec une confiance et des probabilités de classes ; un seuil puis la NMS donnent les détections finales. »")}
""")

add("DS1", D, "Sujet blanc 3 — YOLO : boîtes, IoU, NMS, mAP", f"""
{SUJET("Examen blanc · Deep Learning (partie YOLO) · ≈ 40 min · documents autorisés · calculatrice", '''
<p><b>Exercice 1 (4 pts) — format YOLO.</b> Image de <b>640 × 480</b> pixels (largeur × hauteur). (1) Le fichier d'annotation contient la ligne <span style="font-family:Consolas,monospace">2 0.50 0.25 0.20 0.40</span>. Donner xc, yc, w, h en pixels puis xmin, ymin, xmax, ymax. (2) Inversement, une boîte a pour coins (100, 50) et (300, 250) : écrire sa ligne au format YOLO.</p>
<p><b>Exercice 2 (5 pts) — IoU.</b> Vérité terrain V = (50, 50, 150, 150) au format (xmin, ymin, xmax, ymax). Deux prédictions : P1 = (100, 100, 200, 200) et P2 = (60, 60, 160, 150). Calculer l'IoU de chacune avec V. Lesquelles sont des détections valides au seuil 0,5 ?</p>
<p><b>Exercice 3 (4 pts) — NMS.</b> Pour un même objet, le modèle donne : A (Pc = 0,90) · B (0,75 ; IoU avec A = 0,70) · C (0,55 ; IoU avec A = 0,10) · D (0,40 ; IoU avec A = 0,60). Seuil de confiance 0,5, seuil IoU 0,5. (1) Appliquer la NMS étape par étape. (2) Que change un seuil IoU de 0,75 ?</p>
<p><b>Exercice 4 (4 pts) — métriques.</b> Sur la validation : 8 TP, 2 FP, 4 FN. (1) Précision, rappel, F1. (2) AP50 : voiture 0,80, bus 0,70, camion 0,60 → mAP50 ? (3) Points (rappel ; précision) : (0,2 ; 1,0) (0,4 ; 0,9) (0,6 ; 0,8) (0,8 ; 0,6) (1,0 ; 0,4) : estimer l'AP par rectangles.</p>
<p><b>Exercice 5 (3 pts) — tenseur.</b> YOLOv1 : grille 7 × 7, 2 boîtes par cellule, 20 classes. Taille de la sortie ? Même question pour 3 classes.</p>''')}
{METHODE(["<b>Ex. 1</b> : x se multiplie par la <b>largeur</b> (640), y par la <b>hauteur</b> (480). Puis xmin = xc − w/2, ymin = yc − h/2… Pour l'inverse : centre = milieu des coins, puis divise (D3).",
 "<b>Ex. 2</b> : intersection = [max des xmin ; min des xmax] × [max des ymin ; min des ymax] (0 si négatif). Union = A1 + A2 − intersection. Compare à 0,5 (D4).",
 "<b>Ex. 3</b> : d'abord le seuil de confiance ; puis garde la plus forte ; supprime celles qui la chevauchent trop ; recommence avec celles qui restent (D4).",
 "<b>Ex. 4</b> : formules D5 ; F1 = 2PR / (P + R). AP ≈ Σ (R<sub>i</sub> − R<sub>i−1</sub>) × P<sub>i</sub> (largeur 0,2 à chaque fois).",
 "<b>Ex. 5</b> : S × S × (B × 5 + C) — 5 = Pc + 4 coordonnées."])}
{REFS(("D9", "corrigé 1, 2"), ("D9B", "corrigé 5 + toutes les réponses"), ("D10", "corrigé 3, 4"))}
""")

add("D1", D, "Définition, rôle, avantages, évolution", f"""
{CLAIR("<b>YOLO (You Only Look Once)</b> = algorithme de <b>détection d'objets en temps réel</b> fondé sur un <b>CNN</b>, de type <b>one-stage</b> (une seule étape).<br>Il regarde l'image <b>une seule fois</b> (un seul passage dans le réseau) et prédit en même temps les <b>boîtes englobantes</b>, les <b>classes</b> et les <b>scores de confiance</b> de tous les objets.")}
{H("Rôle et avantages (cours)")}
{UL(["<b>Détection en temps réel</b> : grande vitesse d'inférence (FPS élevé) → vidéo, caméras.", "<b>Approche unifiée (end-to-end)</b> : classification + localisation dans un seul modèle.",
 "<b>Efficacité</b> : tailles n, s, m, l, x → compromis vitesse / précision / coût (YOLOv8n ≈ 3,2 M paramètres).", "<b>Haute précision</b> sur de nombreux jeux de données.",
 "<b>Polyvalence</b> : conduite autonome, surveillance, robotique, inspection industrielle, imagerie médicale ; tâches de détection, classification, segmentation (selon version)."])}
{T(["Année", "Version", "Innovation clé", "Dataset"], [
 ["2015", "YOLOv1", "Détection en un seul passage, régression globale, grille 7 × 7", "PASCAL VOC (20 classes)"], ["2016", "YOLOv2", "Boîtes d'ancrage (anchors), batch norm", "VOC + COCO"],
 ["2018", "YOLOv3", "Darknet-53, prédiction à <b>3 échelles</b>", "MS COCO (80 classes)"], ["2020", "YOLOv4 / v5", "CSPDarknet, PANet ; v5 en PyTorch (Ultralytics)", "COCO"],
 ["2022-23", "v6, v7, <b>YOLOv8</b>", "<b>Anchor-free</b>, tête découplée, détection + classif + segmentation", "COCO"], ["2024", "v9, <b>v10</b>, YOLO11", "v10 : sans NMS (end-to-end)", "COCO"],
 ["2025-26", "v12, <b>YOLO26</b>", "Attention ; YOLO26 : end-to-end sans NMS, simplifié (modèle du TP)", "COCO"]], [10, 18, 48, 24], cls="t ct")}
{KEY("Phrase d'examen : « YOLO est un détecteur one-stage qui, en un seul passage d'un CNN, prédit simultanément les boîtes, les classes et les confiances : c'est un excellent compromis vitesse / précision. »")}
""")

add("D2", D, "Fonctionnement : grille, vecteur, backbone / neck / head", f"""
{OL(["<b>Image d'entrée</b> redimensionnée (ex. 640 × 640) et normalisée.", "<b>Grille</b> : l'image est divisée en S × S cellules (7 × 7 en v1 ; 80×80, 40×40, 20×20 aujourd'hui). La cellule qui contient le <b>centre</b> d'un objet est responsable de le détecter.",
 "<b>Prédiction</b> : chaque cellule prédit des boîtes, une confiance et les probabilités de classes.", "<b>Post-traitement</b> : seuil de confiance puis <b>NMS</b> (supprime les doublons).", "<b>Résultat</b> : boîtes finales + classe + score."])}
<div class="calc">Vecteur d'une cellule (cours, 2 classes) : y = [ Pc, bx, by, bh, bw, c1, c2 ]<br>Pc = probabilité qu'un objet soit présent · bx, by = centre (relatif à la cellule, entre 0 et 1) · bh, bw = hauteur / largeur (peuvent dépasser 1) · c1, c2 = probabilités des classes<br>YOLOv1 : sortie 7 × 7 × (2 boîtes × 5 + 20 classes) = 7 × 7 × 30</div>
{T(["Composant", "Rôle", "Exemples"], [
 ["<b>Backbone</b>", "<b>Extraction</b> des caractéristiques (CNN profond)", "Darknet-53, CSPDarknet"], ["<b>Neck</b>", "<b>Fusion multi-échelles</b> des cartes (petits + grands objets)", "FPN, PANet"],
 ["<b>Head</b>", "<b>Prédiction</b> des boîtes, classes et scores à 3 échelles", "80 × 80 petits objets · 40 × 40 moyens · 20 × 20 grands"]], [16, 50, 34])}
{H("Source de son entraînement (d'où vient ce que YOLO « sait »)")}
{UL(["<b>Apprentissage supervisé</b> sur des images <b>annotées</b> (une boîte + une classe par objet).",
 "Poids fournis (<i>yolo26n.pt</i>, <i>yolov8n.pt</i>) <b>pré-entraînés sur MS COCO</b> : ≈ 118 000 images, <b>80 classes</b> (personne, voiture, chien…).",
 "Premières versions : <b>PASCAL VOC</b> (20 classes) et un backbone (extracteur de caractéristiques) pré-entraîné sur <b>ImageNet</b>.",
 "Nouvelles classes : on part de ces poids (<b>transfert d'apprentissage</b>) et on ré-entraîne sur son propre dataset (D7)."])}
""")

add("D3", D, "Bounding boxes : origine, sens des axes, formules", f"""
{CLAIR("Une <b>bounding box</b> (boîte englobante) est le plus petit rectangle qui contient l'objet. En vision par ordinateur, l'<b>origine (0, 0) est le coin haut-gauche</b> de l'image : <b>x augmente vers la droite</b>, <b>y augmente vers le bas</b>.")}
{SVG_BBOX}
{T(["Passer de…", "Formules"], [
 ["Coins → centre", "<b>xc = (xmin + xmax) / 2</b> · <b>yc = (ymin + ymax) / 2</b> · <b>w = xmax − xmin</b> · <b>h = ymax − ymin</b>"],
 ["Centre → coins", "<b>xmin = xc − w/2</b> · <b>xmax = xc + w/2</b> · <b>ymin = yc − h/2</b> · <b>ymax = yc + h/2</b>"],
 ["Pixels → format YOLO", "x<sub>n</sub> = xc / W<sub>img</sub> · y<sub>n</sub> = yc / H<sub>img</sub> · w<sub>n</sub> = w / W<sub>img</sub> · h<sub>n</sub> = h / H<sub>img</sub> (tout entre 0 et 1)"],
 ["Anchor-free (YOLOv8+)", "le réseau prédit, depuis un point P(p<sub>x</sub>, p<sub>y</sub>), les distances l, t, r, b : <b>xmin = p<sub>x</sub> − l</b> · <b>xmax = p<sub>x</sub> + r</b> · <b>ymin = p<sub>y</sub> − t</b> · <b>ymax = p<sub>y</sub> + b</b>"]], [22, 78])}
{H("Exemple du cours (image 640 × 640, ligne « 0 0.45 0.52 0.30 0.20 »)")}
{CALC([("Réponse", "<b>classe 0 · coins (192 ; 268,8) et (384 ; 396,8)</b>"),
 ("Pixels", "xc = 0,45 × 640 = 288 · yc = 0,52 × 640 = 332,8 · w = 0,30 × 640 = 192 · h = 0,20 × 640 = 128"),
 ("Coins", "xmin = 288 − 96 = 192 · xmax = 288 + 96 = 384 · ymin = 332,8 − 64 = 268,8 · ymax = 332,8 + 64 = 396,8"),
 ("Anchor-free", "P = (288 ; 332,8), l = r = 96, t = b = 64 → même boîte (xc, yc, w, h) = (288 ; 332,8 ; 192 ; 128)")], title="Calcul du cours — ligne YOLO → pixels")}
{KEY("Pour dessiner avec OpenCV : cv2.rectangle(image, (xmin, ymin), (xmax, ymax), couleur, épaisseur) — coin haut-gauche puis bas-droit, en pixels entiers.")}
""")

add("D4", D, "IoU et NMS (suppression des non-maxima)", f"""
{H("IoU — Intersection over Union")}
<div class="calc">IoU = aire de l'intersection / aire de l'union          0 = aucune superposition · 1 = boîtes identiques · objet détecté si IoU ≥ 0,5<br>Union = A1 + A2 − Intersection</div>
{CALC([("Réponse", "<b>IoU = 0,333 → détection invalide (&lt; 0,5)</b>"),
 ("Données", "vérité B1 = (100, 50, 200, 150), prédiction B2 = (150, 50, 250, 150) au format (xmin, ymin, xmax, ymax)"),
 ("Aires", "A1 = 100 × 100 = 10 000 · A2 = 100 × 100 = 10 000"),
 ("Inter · union", "intersection : largeur 200 − 150 = 50, hauteur 100 → 5 000 · union = 10 000 + 10 000 − 5 000 = 15 000"),
 ("IoU", "5 000 / 15 000 = 0,333")], title="Exemple du cours — IoU")}
{H("NMS — Non-Maximum Suppression")}
<p class="sm">YOLO produit <b>plusieurs boîtes pour le même objet</b> ; la NMS ne garde que la meilleure.</p>
{OL(["Éliminer toutes les boîtes de confiance <b>Pc &lt; seuil</b> (cours : 0,6).", "Prendre la boîte de <b>plus grand Pc</b> et la garder ; calculer son IoU avec toutes les autres.", "Supprimer les boîtes avec <b>IoU &gt; 0,5</b> (elles se chevauchent trop : même objet).", "Recommencer avec les boîtes restantes jusqu'à ce qu'il n'y en ait plus."])}
{T(["Boîte", "Score", "IoU avec la boîte 4", "Décision"], [["4", "<b>0,94</b>", "—", "<b>gardée</b> (meilleur score)"], ["n", "0,47", "0,90", "supprimée"], ["2", "0,59", "0,84", "supprimée"], ["5", "0,11", "0,66", "supprimée"],
 ["3 · 1 · 6", "0,28 · 0,65 · 0,39", "0,49 · 0,05 · 0,23", "restent → on recommence avec la 1 (0,65)"]], [14, 22, 26, 38], cls="t ct")}
{T(["Limite de la NMS", "Réponse des versions récentes"], [["Deux objets proches qui se chevauchent (foule, voitures en file) : la NMS peut supprimer un vrai objet.<br>Seuil à régler ; étape de post-traitement en plus (lenteur)", "<b>YOLOv10</b> : architecture end-to-end <b>sans NMS</b> (assignation duale) · <b>YOLO26</b> : les deux voies possibles · v1-v9, v11, v12 : NMS classique"]], [50, 50])}
""")

add("D5", D, "Précision, rappel, AP et mAP", f"""
{T(["Terme", "Définition", "Formule"], [
 ["<b>TP</b> (vrai positif)", "Détection correcte : bonne classe et IoU ≥ seuil", "—"], ["<b>FP</b> (faux positif)", "Détection fausse ou en double", "—"], ["<b>FN</b> (faux négatif)", "Objet réel non détecté", "—"],
 ["<b>Précision</b>", "Parmi ce que le modèle a détecté, la part correcte", "P = TP / (TP + FP)"], ["<b>Rappel</b> (recall)", "Parmi les objets réels, la part trouvée", "R = TP / (TP + FN)"],
 ["<b>AP</b> (Average Precision)", "<b>Aire sous la courbe précision-rappel</b> d'une classe", "obtenue en faisant varier le seuil de confiance"],
 ["<b>mAP</b> (mean AP)", "Moyenne des AP de toutes les classes", "mAP = (1/N) Σ AP<sub>i</sub>"],
 ["<b>mAP50</b>", "mAP avec un seuil d'IoU de 0,50", "mAP calculé à IoU = 0,50"], ["<b>mAP50-95</b>", "Moyenne des mAP pour IoU = 0,50 ; 0,55 ; … ; 0,95 (plus exigeant)", "(mAP<sub>0,50</sub> + … + mAP<sub>0,95</sub>) / 10"]], [20, 52, 28], cls="t ct")}
{H("Calcul de l'AP (méthode du cours)")}
{OL(["Fixer le seuil d'IoU (ex. 0,50 pour AP50).", "Faire varier le seuil de confiance : 0,10 ; 0,20 ; 0,30 ; 0,50 ; 0,70 ; 0,90.", "Pour chaque seuil, calculer précision et rappel.", "Tracer les couples (rappel, précision) : l'AP est l'aire sous cette courbe."])}
{CALC([("mAP50 (cours)", "AP50(chats) = 0,95 · AP50(chiens) = 0,85 → mAP50 = (0,95 + 0,85) / 2 = <b>0,90</b>"),
 ("P et R", "1 TP, 1 FP, 2 FN → P = 1 / 2 = <b>0,5</b> · R = 1 / 3 = <b>0,333</b>")], title="Exemples chiffrés")}
{KEY("Plus le mAP est proche de 1 (100 %), meilleur est le détecteur. Seuil de confiance haut → précision ↑, rappel ↓ (et inversement).")}
""")

add("D6", D, "Anchor-free · pourquoi un objet n'est pas détecté", f"""
{T(["", "Anchor box (YOLOv2 → v7)", "Anchor-free (YOLOv8 → YOLO26)"], [
 ["Principe", "Chaque cellule a des <b>boîtes d'ancrage prédéfinies</b> (tailles et ratios fixes, ex. 2:1, 1:1, 1:2) ; le modèle prédit des <b>corrections</b> de ces ancres", "Pas d'ancres : depuis un point de référence, le modèle prédit directement les <b>distances (l, t, r, b)</b> aux 4 côtés"],
 ["Inconvénient / avantage", "Ancres à régler selon le dataset", "Plus simple, moins d'hyperparamètres, généralise mieux"]], [16, 42, 42])}
{H("Pourquoi YOLO ne détecte pas certains objets")}
{T(["Cause", "Explication", "Solution"], [
 ["<b>Classe inconnue</b>", "Le modèle ne connaît que les classes de son entraînement (80 de COCO) : un « panneau marocain » ou un « défaut de pièce » n'existe pas pour lui", "Entraînement personnalisé (D7)"],
 ["<b>Confiance sous le seuil</b>", "Détection de score 0,20 supprimée si conf = 0,25", "Baisser conf (au prix de faux positifs)"],
 ["<b>Objet trop petit / trop loin</b>", "Peu de pixels après redimensionnement en 640", "Augmenter imgsz, modèle plus grand, découpage de l'image"],
 ["<b>Occlusion, objets collés</b>", "Objet caché, ou supprimé par la NMS (IoU &gt; seuil avec un voisin)", "Régler le seuil IoU de la NMS, plus de données de foule"],
 ["<b>Conditions différentes</b>", "Nuit, pluie, flou, angle inhabituel, autre domaine que l'entraînement", "Data augmentation, images de ces conditions"],
 ["<b>Données insuffisantes / mal annotées</b>", "Peu d'exemples d'une classe, boîtes oubliées ou fausses", "Plus d'images équilibrées, vérifier les labels"],
 ["<b>Entraînement trop court</b>", "Peu d'époques, mAP faible", "Plus d'époques, modèle s / m"]], [20, 50, 30], cls="t ct")}
""")

add("D7", D, "Personnaliser YOLO pour de nouveaux objets (étape par étape)", f"""
{OL([
 "<b>Définir les classes</b> à détecter (ex. 21 types de véhicules ; Clean / Dusty).",
 "<b>Collecter des images</b> variées (angles, lumières, distances) : quelques centaines par classe minimum.",
 "<b>Annoter</b> chaque objet par une boîte et sa classe (Roboflow, LabelImg, CVAT) et exporter au <b>format YOLO</b> : un fichier .txt par image, une ligne par objet « classe xc yc w h » normalisés entre 0 et 1.",
 "<b>Organiser</b> le dataset : images/train, images/val, images/test et labels/… avec les mêmes noms de fichiers (≈ 70 / 20 / 10 %).",
 "<b>Écrire le fichier YAML</b> : chemins train / val / test, <b>nc</b> (nombre de classes) et <b>names</b> (ID → nom).",
 "<b>Choisir un modèle pré-entraîné</b> (yolo26n.pt, yolov8s.pt…) : transfert d'apprentissage depuis COCO = moins de données et de temps.",
 "<b>Entraîner</b> : model.train(data=…yaml, epochs, imgsz=640, batch=16) sur GPU (Colab).",
 "<b>Évaluer</b> sur la validation : mAP50, mAP50-95, précision, rappel, matrice de confusion, courbes de perte (results.png).",
 "<b>Prédire</b> sur de nouvelles images avec best.pt (meilleurs poids) : model.predict(source, conf=0.25).",
 "<b>Améliorer / déployer</b> : plus de données ou d'époques si mAP faible ; export ONNX / TFLite pour une application."])}
<div class="calc">Ligne d'un fichier labels/img1.txt :   5 0.4531 0.6120 0.2210 0.1405   → classe 5 (car), centre (0,45 ; 0,61), largeur 22 %, hauteur 14 % de l'image</div>
{KEY("Mots-clés à placer : annotation, format YOLO normalisé, YAML (nc, names), transfert d'apprentissage, best.pt, mAP.")}
""")

add("D8", D, "YOLO vs MediaPipe vs OpenCV", f"""
{T(["Critère", "YOLO (Ultralytics)", "MediaPipe (Google)", "OpenCV"], [
 ["Nature", "<b>Modèle</b> de deep learning (CNN) de détection d'objets", "<b>Framework</b> de pipelines ML prêts à l'emploi", "<b>Bibliothèque</b> de traitement d'images et de vision"],
 ["Rôle principal", "Détecter et localiser <b>plusieurs objets</b> de nombreuses classes (80 COCO ou classes perso)", "Suivre des <b>points clés</b> : visage (468 points), mains (21), pose (33), segmentation de selfie", "Lire / écrire images et vidéos, filtres, contours, dessin, redimensionnement, caméra"],
 ["Entraînement perso", "<b>Oui</b>, facile (dataset annoté + YAML)", "Limité (modèles fournis, personnalisation réduite)", "Pas d'apprentissage profond intégré (module DNN pour exécuter un modèle déjà entraîné)"],
 ["Sortie", "Boîtes + classes + confiances", "Coordonnées de points (landmarks)", "Images transformées, contours, rectangles"],
 ["Matériel", "GPU conseillé (CPU possible)", "Optimisé CPU / mobile, temps réel", "CPU"],
 ["Exemple", "Compter les véhicules d'un carrefour", "Reconnaître un geste de la main", "Lire une vidéo, convertir BGR → RGB, dessiner les boîtes"]], [14, 30, 29, 27], cls="t ct")}
{KEY("Ils sont complémentaires : dans le TP, OpenCV lit l'image et dessine les boîtes, YOLO fait la détection. MediaPipe serait choisi pour le squelette d'une personne, pas pour détecter des camions.")}
""")

add("D9", D, "Calculs boîtes, IoU, tenseur (corrigé DS1)", f"""
{CALC([("Réponse", "<b>xc = 320 · yc = 120 · w = 128 · h = 192 → coins (256 ; 24) et (384 ; 216)</b> · inverse : <b>&lt;classe&gt; 0.3125 0.3125 0.3125 0.4167</b>"),
 ("Pixels", "xc = 0,50 × 640 = 320 · yc = 0,25 × 480 = 120 · w = 0,20 × 640 = 128 · h = 0,40 × 480 = 192"),
 ("Coins", "xmin = 320 − 64 = 256 · xmax = 320 + 64 = 384 · ymin = 120 − 96 = 24 · ymax = 120 + 96 = 216"),
 ("Inverse : centre", "xc = (100 + 300) / 2 = 200 · yc = (50 + 250) / 2 = 150 · w = 200 · h = 200"),
 ("Inverse : normaliser", "200 / 640 = 0,3125 · 150 / 480 = 0,3125 · 200 / 640 = 0,3125 · 200 / 480 = 0,4167")], title="Ex. 1 — format YOLO ↔ pixels (image 640 × 480)")}
{CALC([("Réponse", "<b>IoU(P1) = 0,143 → non valide · IoU(P2) = 0,743 → valide</b> (seuil 0,5)"),
 ("Formule", "inter = max(0, min(xmax) − max(xmin)) × max(0, min(ymax) − max(ymin)) · union = A1 + A2 − inter"),
 ("V et P1", "A<sub>V</sub> = 100 × 100 = 10 000 · A<sub>P1</sub> = 10 000 · inter = (150 − 100) × (150 − 100) = 2 500"),
 ("IoU P1", "union = 10 000 + 10 000 − 2 500 = 17 500 → IoU = 2 500 / 17 500 = 0,143 &lt; 0,5"),
 ("V et P2", "A<sub>P2</sub> = 100 × 90 = 9 000 · inter = (150 − 60) × (150 − 60) = 90 × 90 = 8 100"),
 ("IoU P2", "union = 10 000 + 9 000 − 8 100 = 10 900 → IoU = 8 100 / 10 900 = 0,743 ≥ 0,5")], title="Ex. 2 — IoU (format xmin, ymin, xmax, ymax)")}
""")

add("D9B", D, "Tenseur de sortie YOLO · réponses DS1 (suite)", f"""
{CALC([("Réponse", "<b>20 classes : 7 × 7 × 30 = 1 470 valeurs · 3 classes : 7 × 7 × 13 = 637 valeurs</b>"),
 ("Formule", "taille de sortie = S × S × (B × 5 + C)   (S = grille, B = boîtes par cellule, C = classes)"),
 ("YOLOv1, 20 classes", "7 × 7 × (2 × 5 + 20) = 7 × 7 × 30 = 1 470 valeurs"),
 ("3 classes", "7 × 7 × (2 × 5 + 3) = 7 × 7 × 13 = 637 valeurs"),
 ("Cours (2 classes, 1 boîte)", "1 cellule = [Pc, bx, by, bh, bw, c1, c2] = 1 × 5 + 2 = <b>7</b> valeurs")], title="Ex. 5 — tenseur de sortie YOLO")}
{PIEGES(["À partir de YOLOv2, chaque <b>ancre</b> (boîte d'ancrage) a ses propres classes : S × S × B × (5 + C) (ex. 13 × 13 × 5 × 25 pour VOC). Indique la version utilisée."])}
{H("Toutes les réponses du sujet DS1 (à recopier)")}
{T(["Ex.", "Réponse", "Page"], [
 ["1", "xc = 320 · yc = 120 · w = 128 · h = 192 · coins (256 ; 24) – (384 ; 216) · inverse : 0.3125 0.3125 0.3125 0.4167", "D9"],
 ["2", "IoU(P1) = 0,143 non valide · IoU(P2) = 0,743 valide", "D9"],
 ["3", "NMS → <b>A et C</b> gardées ; seuil IoU 0,75 → A, B, C", "D10"],
 ["4", "P = 0,80 · R = 0,667 · F1 = 0,727 · mAP50 = 0,70 · AP ≈ 0,74", "D10"],
 ["5", "7 × 7 × 30 (1 470) · 7 × 7 × 13 (637)", "D9B"]], [8, 80, 12], cls="t ct")}
""")

add("D10", D, "Calculs NMS, précision, rappel, mAP (corrigé DS1)", f"""
{CALC([("Réponse", "<b>A et C gardées</b> (2 détections) · seuil IoU 0,75 → <b>A, B, C</b>"),
 ("Seuil confiance", "D (0,40 &lt; 0,5) est éliminée → restent A, B, C"),
 ("Garder le max", "A (0,90) est gardée"),
 ("Comparer à A", "B : IoU 0,70 &gt; 0,5 → supprimée (même objet) · C : IoU 0,10 ≤ 0,5 → reste"),
 ("Recommencer", "C est seule → gardée. Résultat : A et C (2 détections)"),
 ("Seuil IoU 0,75", "B (0,70 ≤ 0,75) n'est plus supprimée → A, B, C : plus de doublons, mais moins d'objets proches perdus")], title="Ex. 3 — NMS étape par étape")}
{CALC([("Réponse", "<b>P = 0,80 · R = 0,667 · F1 = 0,727 · mAP50 = 0,70 · AP ≈ 0,74</b>"),
 ("Précision", "P = TP / (TP + FP) = 8 / (8 + 2) = 0,80"),
 ("Rappel", "R = TP / (TP + FN) = 8 / (8 + 4) = 0,667"),
 ("F1", "2 × 0,80 × 0,667 / (0,80 + 0,667) = 1,067 / 1,467 = 0,727 (= 2TP / (2TP + FP + FN) = 16 / 22)"),
 ("mAP50", "(0,80 + 0,70 + 0,60) / 3 = 2,10 / 3 = 0,70"),
 ("AP (rectangles)", "0,2 × (1,0 + 0,9 + 0,8 + 0,6 + 0,4) = 0,2 × 3,7 = 0,74")], title="Ex. 4 — précision, rappel, F1, mAP, AP")}
{T(["Si…", "alors…"], [["on monte le seuil de confiance", "moins de boîtes : précision ↑, rappel ↓"], ["on baisse le seuil de confiance", "plus de boîtes : rappel ↑, précision ↓"],
 ["on monte le seuil IoU de la NMS", "moins de suppressions : plus de doublons possibles"], ["on exige IoU ≥ 0,75 pour un TP", "moins de TP : le mAP baisse (d'où mAP50-95 &lt; mAP50)"]], [44, 56])}
{KEY("Toujours écrire la formule, puis les nombres, puis le résultat arrondi à 3 chiffres, puis une phrase de conclusion (valide / non valide, bon / mauvais).")}
""")

# =================================================================== E GAN
E = "E · GAN · DCGAN · deepfake"

add("E0", E, "Résumé : générateur contre discriminateur", f"""
{FLOW([("Bruit z", "N(0, 1), dim 100"), ("Générateur G", "ConvTranspose → image"), ("Deux lots", "faux G(z) + réels x"), ("Discriminateur D", "Conv → réel ou faux ?"), ("Perte BCE", "gradients vers D puis G")], dark=(1, 3))}
{H("Une itération d'entraînement (TP DCGAN)")}
{FLOW([("1. Étape D", "réel → 1, faux détaché → 0"), ("2. Mise à jour D", "optimizer_D.step()"), ("3. Étape G", "faux NON détaché → cible 1"), ("4. Mise à jour G", "optimizer_G.step()")], dark=(0, 2), per_row=4)}
{RESUME(["<b>GAN</b> (Goodfellow, 2014) : deux réseaux en compétition, G fabrique, D juge (faussaire contre policier) (E1).",
 "Éléments : bruit z, générateur, discriminateur, données réelles, perte BCE, <b>deux optimiseurs</b> (E2).",
 "<b>DCGAN</b> (Radford, 2015) = GAN <b>convolutif</b> : ConvTranspose dans G, Conv à pas 2 dans D, BatchNorm, ReLU / LeakyReLU, Tanh (E3).",
 "Problèmes : <b>mode collapse</b>, instabilité, gradient nul pour G ; évaluation par FID / IS (E4).",
 "<b>Deepfake</b> = application des GAN : G produit le faux visage, D juge son réalisme (E5).",
 "Équilibre idéal : D(x) = 0,5 partout, il ne distingue plus le vrai du faux."])}
{PIEGES(["Dire que D est gardé après l'entraînement : c'est <b>G</b> qu'on garde.", "Oublier que G vise la cible <b>1</b> (tromper D), pas 0.", "Confondre GAN (couches denses) et DCGAN (convolutions)."])}
{REFS(("ES1", "sujet blanc"), ("E6", "calculs DCGAN"), ("F3", "boucle de code"))}
{KEY("Phrase type : « Un GAN oppose un générateur, qui transforme un bruit en donnée, et un discriminateur, qui classe réel / faux ; leur compétition rend les données générées réalistes. »")}
""")

add("ES1", E, "Sujet blanc 4 — GAN, DCGAN, deepfake", f"""
{SUJET("Examen blanc · Deep Learning (partie GAN) · ≈ 45 min · documents autorisés", '''
<p><b>Question 1 (3 pts).</b> Définir un GAN. Dessiner son architecture et expliquer son fonctionnement.</p>
<p><b>Question 2 (3 pts).</b> Citer et expliquer les éléments de l'architecture d'un GAN.</p>
<p><b>Question 3 (3 pts).</b> Quelle est la différence entre un GAN et un DCGAN ?</p>
<p><b>Question 4 (3 pts).</b> Qu'est-ce qu'un deepfake ? Pourquoi est-ce une application des GAN ? Citer un risque et un moyen de détection.</p>
<p><b>Question 5 (2 pts).</b> Qu'est-ce que le mode collapse ? Comment le repérer ?</p>
<p><b>Question 6 (4 pts) — calcul.</b> Le générateur du TP enchaîne : ConvTranspose2d(100, 128, k = 7, s = 1, p = 0) → ConvTranspose2d(128, 64, k = 4, s = 2, p = 1) → ConvTranspose2d(64, 1, k = 4, s = 2, p = 1). L'entrée z a la forme (100, 1, 1). (1) Donner la forme de sortie de chaque couche. (2) Combien de poids a la 1re couche (sans biais) ?</p>
<p><b>Question 7 (2 pts) — calcul.</b> À l'équilibre, D répond 0,5 pour toutes les images. Calculer la perte BCE de D (réel + faux) et celle de G.</p>''')}
{METHODE(["<b>Q1-Q2</b> : définition en une phrase (deux réseaux en compétition), puis le schéma z → G → G(z) → D ← x, puis les 4 étapes d'une itération (E1, E2).",
 "<b>Q3</b> : fais un tableau critère par critère : couches, réduction, normalisation, activations, optimiseur, stabilité (E3).",
 "<b>Q4</b> : qui joue le rôle de G, qui joue le rôle de D dans un deepfake ? Puis usages / risques / détection (E5).",
 "<b>Q5</b> : regarde la diversité de la grille d'images (E4, F5 q. 14).",
 "<b>Q6</b> : H<sub>out</sub> = (H<sub>in</sub> − 1) × S − 2P + K ; profondeur = nombre de filtres de sortie. Poids = C<sub>in</sub> × C<sub>out</sub> × K × K.",
 "<b>Q7</b> : BCE avec ŷ = 0,5 : −ln(0,5) pour chaque terme ; D a deux termes (réel + faux), G un seul."])}
{REFS(("E1", "corrigé Q1"), ("E3", "Q3"), ("E5", "Q4"), ("E6", "Q6-Q7"))}
""")

add("E1", E, "GAN : définition, architecture, fonctionnement", f"""
{CLAIR("Un <b>GAN</b> (Generative Adversarial Network, réseau antagoniste génératif, <b>Goodfellow et al., 2014</b>) = modèle <b>génératif</b> fait de <b>deux réseaux de neurones en compétition</b> :<br>• le <b>générateur</b> fabrique de fausses données à partir d'un bruit aléatoire ;<br>• le <b>discriminateur</b> essaie de distinguer les vraies données des fausses.<br>En s'affrontant, le générateur apprend à produire des données <b>réalistes</b> (images, sons…).")}
{SVG_GAN}
{T(["Analogie", "Générateur", "Discriminateur"], [["Faussaire vs policier", "Le <b>faussaire</b> fabrique de faux billets", "Le <b>policier</b> apprend à repérer les faux ; chacun force l'autre à progresser"]], [20, 40, 40])}
{H("Fonctionnement (une itération d'entraînement)")}
{OL(["Tirer un lot d'images <b>réelles</b> x et un lot de <b>bruits</b> z ; G produit des images G(z).", "<b>Entraîner D</b> : cible 1 pour x, cible 0 pour G(z) ; mettre à jour D seul (G figé, detach).",
 "<b>Entraîner G</b> : nouvelles images G(z) avec la cible 1 (« fais croire que c'est réel ») ; le gradient traverse D jusqu'à G ; mettre à jour G seul.", "Répéter sur toutes les époques. À l'équilibre idéal, D répond 0,5 partout : il ne sait plus distinguer."])}
<div class="calc">Jeu minimax :  min<sub>G</sub> max<sub>D</sub>  V(D, G) = E<sub>x</sub>[ log D(x) ] + E<sub>z</sub>[ log(1 − D(G(z))) ]<br>D maximise : bien classer réel (D(x) → 1) et faux (D(G(z)) → 0) · G minimise : rendre D(G(z)) → 1</div>
""")

add("E2", E, "Les éléments de l'architecture d'un GAN", f"""
{T(["Élément", "Rôle", "Dans le TP DCGAN"], [
 ["<b>Espace latent / bruit z</b>", "Vecteur aléatoire, source de variété : chaque z donne une image différente", "z ~ N(0, 1), dimension 100, forme (B, 100, 1, 1)"],
 ["<b>Générateur G</b>", "Réseau qui transforme z en une donnée de même forme que les vraies", "ConvTranspose2d + BatchNorm + ReLU, sortie Tanh → (1, 28, 28)"],
 ["<b>Discriminateur D</b>", "Classifieur binaire réel / faux ; fournit le signal d'apprentissage de G", "Conv2d + LeakyReLU(0,2) + BatchNorm, sortie 1 logit"],
 ["<b>Données réelles</b>", "Exemples de la distribution à imiter (non étiquetés)", "Fashion-MNIST, 60 000 images 28 × 28, normalisées dans [−1, 1]"],
 ["<b>Fonction de perte</b>", "Entropie croisée binaire (perte adversariale)", "BCEWithLogitsLoss (sigmoïde intégrée)"],
 ["<b>Deux optimiseurs</b>", "Un pour G, un pour D, mises à jour alternées", "Adam, lr = 0,0002, β1 = 0,5"],
 ["<b>Boucle adversariale</b>", "Alterner étape D puis étape G à chaque lot", "train_dcgan()"],
 ["<b>Bruit fixe</b>", "Même z à chaque époque pour suivre les progrès", "fixed_noise (16 images)"]], [22, 42, 36], cls="t ct")}
{T(["", "Générateur", "Discriminateur"], [["Entrée", "Bruit z", "Image (réelle ou générée)"], ["Sortie", "Image", "Probabilité / logit « réel »"], ["Objectif", "Tromper D", "Ne pas se faire tromper"],
 ["Couches typiques", "Convolutions transposées (agrandissent)", "Convolutions (réduisent)"], ["Après l'entraînement", "<b>Conservé</b> : il génère de nouvelles données", "En général jeté"]], [22, 39, 39])}
""")

add("E3", E, "GAN vs DCGAN : quelle différence ?", f"""
{CLAIR("Le <b>DCGAN</b> (Deep Convolutional GAN, <b>Radford, Metz et Chintala, 2015</b>) est un GAN dont le générateur et le discriminateur sont des <b>réseaux convolutifs</b>, avec des règles d'architecture qui rendent l'entraînement <b>stable</b> et les images bien meilleures.")}
{T(["Critère", "GAN original (2014)", "DCGAN (2015)"], [
 ["Couches", "<b>Entièrement connectées</b> (MLP)", "<b>Convolutives</b> : Conv2d dans D, <b>ConvTranspose2d</b> dans G, pas de couches denses cachées"],
 ["Réduction / agrandissement", "—", "<b>Convolutions à pas 2</b> au lieu du pooling (D) ; convolutions transposées à pas 2 (G)"],
 ["Normalisation", "Aucune", "<b>BatchNorm</b> dans G et D (sauf sortie de G et entrée de D)"],
 ["Activations", "Variables", "G : <b>ReLU</b> + <b>Tanh</b> en sortie · D : <b>LeakyReLU</b> (0,2)"],
 ["Optimisation", "SGD", "<b>Adam</b>, lr = 0,0002, β1 = 0,5 · poids initialisés N(0 ; 0,02)"],
 ["Données adaptées", "Petites données simples", "<b>Images</b> (structure spatiale exploitée)"],
 ["Stabilité / qualité", "Instable, images floues, mode collapse fréquent", "Plus stable, images plus nettes ; espace latent « arithmétique » (homme à lunettes − homme + femme = femme à lunettes)"]], [20, 32, 48], cls="t ct")}
{KEY("Réponse courte : un DCGAN est un GAN convolutif. Même principe adversarial (G contre D), mais des CNN avec convolutions à pas, ConvTranspose, BatchNorm, ReLU / LeakyReLU et Tanh, sans couches denses.")}
""")

add("E4", E, "Difficultés des GAN · évaluation · variantes", f"""
{T(["Problème", "Description", "Remèdes"], [
 ["<b>Mode collapse</b>", "G produit toujours les mêmes images (ou une seule classe) quel que soit z", "Mini-batch discrimination, WGAN, vérifier la diversité"],
 ["<b>Instabilité / non-convergence</b>", "Les pertes oscillent, G et D ne s'équilibrent pas", "Règles DCGAN, lr bas, β1 = 0,5, BatchNorm"],
 ["<b>Disparition du gradient de G</b>", "D trop fort trop tôt → D(G(z)) ≈ 0 → gradient nul pour G", "Perte « non saturante » (G vise la cible 1, comme dans le TP), WGAN"],
 ["<b>Artefacts en damier</b>", "Motifs en grille dus au chevauchement inégal des ConvTranspose", "Upsample + Conv2d, kernel multiple du stride"],
 ["<b>Évaluation difficile</b>", "Pas de « bonne réponse » ; la perte ne mesure pas la qualité", "FID, Inception Score, inspection visuelle"]], [20, 46, 34], cls="t ct")}
{T(["Métrique", "Principe"], [["<b>FID</b> (Fréchet Inception Distance)", "Distance entre les statistiques des images réelles et générées (vues par Inception) ; plus bas = mieux"], ["<b>IS</b> (Inception Score)", "Images nettes (classe sûre) et variées ; plus haut = mieux"]], [30, 70])}
{T(["Variante", "Idée"], [["<b>cGAN</b> (conditionnel)", "On donne aussi la classe à G et D → générer « une chaussure » à la demande"], ["<b>WGAN / WGAN-GP</b>", "Distance de Wasserstein, entraînement plus stable"],
 ["<b>CycleGAN</b>", "Traduction d'images sans paires (cheval ↔ zèbre, été ↔ hiver)"], ["<b>StyleGAN</b>", "Visages photoréalistes haute résolution (thispersondoesnotexist)"], ["<b>Pix2Pix</b>", "Traduction d'images avec paires (croquis → photo)"]], [24, 76])}
{T(["Applications des GAN"], [["Génération d'images, augmentation de données, super-résolution, restauration et colorisation, traduction d'images, art, création de visages, <b>deepfakes</b> (E5)"]])}
""")

add("E5", E, "Deepfake : définition et lien avec les GAN", f"""
{CLAIR("Un <b>deepfake</b> (de <i>deep learning</i> + <i>fake</i>) = <b>contenu synthétique</b> (vidéo, image, voix) créé ou modifié par deep learning pour faire dire ou faire à une personne, de façon réaliste, ce qu'elle n'a <b>jamais</b> dit ou fait.<br>Formes : remplacement de visage (face swap), synchronisation des lèvres, clonage de voix, visage totalement inventé.")}
{H("Pourquoi c'est une application des GAN")}
{OL(["Le <b>générateur</b> produit le faux visage (ou la voix) ; le <b>discriminateur</b>, entraîné sur de vraies vidéos de la personne, rejette tout ce qui semble artificiel.", "Le jeu adversarial pousse G à corriger les défauts visibles (peau, éclairage, contours) jusqu'à tromper D… et l'œil humain.",
 "En face swap, un <b>auto-encodeur</b> (encodeur commun + un décodeur par personne) reconstruit le visage de A avec les expressions de B.<br>Une <b>perte adversariale</b> (GAN) rend le résultat net et crédible.", "<b>StyleGAN</b> génère des visages de personnes qui n'existent pas ; des GAN audio (vocodeurs) clonent des voix."])}
{T(["Usages légitimes", "Risques", "Détection et protection"], [[UL(["Cinéma (rajeunir un acteur, doublage)", "Éducation, musées, art", "Anonymiser un témoin"]), UL(["Désinformation politique", "Fraude (fausse voix d'un directeur)", "Atteinte à la réputation, harcèlement"]),
 UL(["Détecteurs entraînés (souvent des CNN)", "Indices : clignements, contours, lumière, synchronisation lèvres-son", "Filigranes, traçabilité (C2PA), loi et éducation"])]], [33, 33, 34])}
{KEY("Phrase d'examen : « Le deepfake est une application directe des GAN : le générateur fabrique un visage ou une voix synthétique, le discriminateur juge son réalisme ; leur compétition produit des faux de plus en plus difficiles à distinguer du réel. »")}
""")

add("E6", E, "Calculs DCGAN : tailles, poids, pertes (corrigé ES1)", f"""
{CALC([("Réponse", "<b>128 × 7 × 7 → 64 × 14 × 14 → 1 × 28 × 28</b>"),
 ("Formule", "ConvTranspose2d : H<sub>out</sub> = (H<sub>in</sub> − 1) × S − 2P + K   (S = stride, pas · P = padding, bordure · K = kernel)"),
 ("Couche 1", "(1 − 1) × 1 − 2 × 0 + 7 = 7 → 128 × 7 × 7"),
 ("Couche 2", "(7 − 1) × 2 − 2 × 1 + 4 = 12 − 2 + 4 = 14 → 64 × 14 × 14"),
 ("Couche 3", "(14 − 1) × 2 − 2 × 1 + 4 = 26 − 2 + 4 = 28 → 1 × 28 × 28 (puis Tanh)"),
 ("Conclure", "le générateur agrandit 1 → 7 → 14 → 28 : la taille d'une image Fashion-MNIST")], title="Q6.1 — générateur : ConvTranspose2d")}
{CALC([("Réponse", "<b>64 × 14 × 14 → 128 × 7 × 7 → 1 logit</b>"),
 ("Formule", "Conv2d : H<sub>out</sub> = (H<sub>in</sub> + 2P − K) / S + 1"),
 ("Couche 1", "(28 + 2 − 4) / 2 + 1 = 13 + 1 = 14 → 64 × 14 × 14"),
 ("Couche 2", "(14 + 2 − 4) / 2 + 1 = 6 + 1 = 7 → 128 × 7 × 7"),
 ("Couche 3", "(7 + 0 − 7) / 1 + 1 = 1 → 1 logit (score brut) par image"),
 ("Conclure", "le discriminateur fait le chemin inverse : 28 → 14 → 7 → 1")], title="Discriminateur : Conv2d (vérification)")}
{CALC([("Réponse", "<b>627 200 poids</b> (1re ConvTranspose, sans biais)"),
 ("Poids ConvTranspose", "C<sub>in</sub> × C<sub>out</sub> × K × K = 100 × 128 × 7 × 7 = 12 800 × 49 = 627 200 (pas de biais : BatchNorm suit)"),
 ("Poids Conv2d de D", "(K × K × C<sub>in</sub> + 1) × C<sub>out</sub> = (4 × 4 × 1 + 1) × 64 = 17 × 64 = <b>1 088</b>")], title="Q6.2 — nombre de poids")}
{CALC([("Réponse", "<b>perte D = 1,386 · perte G = 0,693</b>"),
 ("Perte D à l'équilibre", "−ln(0,5) − ln(1 − 0,5) = 0,693 + 0,693 = 1,386"),
 ("Perte G à l'équilibre", "−ln(0,5) = 0,693"),
 ("Lire les courbes", "loss_D ≈ 1,39 et loss_G ≈ 0,69 → équilibre ; loss_D → 0 et loss_G qui monte → D trop fort, G n'apprend plus")], title="Q7 — valeurs de perte à l'équilibre")}
{KEY("Les deux formules sont « inverses » : Conv réduit (division par S), ConvTranspose agrandit (multiplication par S). Vérifie toujours que tu retombes sur 28.")}
""")

# =================================================================== F TP DCGAN
F = "F · TP DCGAN Fashion-MNIST (PyTorch)"

add("F0", F, "Résumé : le TP DCGAN en un coup d'œil", f"""
{FLOW([("Données", "Fashion-MNIST 60 000 · [−1, 1]"), ("Réseaux", "G : 1→7→14→28 · D : 28→14→7→1"), ("Init.", "N(0 ; 0,02) · BCEWithLogits"), ("Entraîner", "D puis G, Adam 0,0002"), ("Comparer", "réf. · sans BN · Upsample"), ("Sauver", "state_dict (poids) → recharger")], dark=(3,), per_row=6)}
{T(["Variante", "Générateur", "Époques", "Ce qu'on observe"], [
 ["<b>Référence</b>", "ConvTranspose + BatchNorm", "15", "images nettes, apprentissage stable"],
 ["<b>Sans BatchNorm</b>", "ConvTranspose seul", "8", "plus bruité, risque de mode collapse"],
 ["<b>Upsample + Conv2d</b>", "agrandir sans poids puis Conv 3 × 3", "8", "pas de damier, mais plus flou"]], [22, 34, 12, 32], cls="t ct")}
{RESUME(["But : générer des vêtements 28 × 28 avec un DCGAN PyTorch sur Colab (F1).",
 "Les pixels réels sont mis dans <b>[−1, 1]</b> pour correspondre à la sortie <b>Tanh</b> de G (F4 R4, q. 5).",
 "D sort un <b>logit</b> (score brut, avant sigmoïde) : BCEWithLogitsLoss contient la sigmoïde (F2, q. 7).",
 "Étape D : <b>fake.detach()</b> ; étape G : <b>pas</b> de detach, cible 1 (F3, q. 9-10).",
 "Les pertes G et D <b>oscillent</b> : on juge la qualité sur les images, pas sur la perte (q. 11).",
 "Comparaison honnête : mêmes époques, même graine, même bruit fixe, métrique FID (S3)."])}
{REFS(("FS1", "questions sans réponse"), ("E6", "calculs de tailles"), ("F4", "corrigé"))}
{KEY("Ordre à retenir : D d'abord (réel → 1, faux détaché → 0), puis G (faux non détaché → 1).")}
""")

add("FS1", F, "Sujet du TP — remarques R1-R4 et questions 1 à 8", f"""
{SUJET("TP DCGAN Fashion-MNIST · questions de compréhension · réponses courtes (2 à 4 lignes)", '''
<p><b>Remarques à tenir (section 2, données).</b></p>
<p><b>R1.</b> Pourquoi mélanger les exemples avec <span style="font-family:Consolas,monospace">shuffle=True</span> ? · <b>R2.</b> Pourquoi <span style="font-family:Consolas,monospace">drop_last=True</span> est-il pratique ici ? · <b>R3.</b> Pourquoi les étiquettes ne sont-elles pas nécessaires pour ce GAN ? · <b>R4.</b> Que se passerait-il si les vraies images étaient dans [0, 1] alors que la sortie du générateur est dans [−1, 1] ?</p>
<p><b>Section 16 — questions d'analyse (à compléter par l'étudiant).</b></p>
<p><b>1.</b> Quelle est la différence entre un CNN de classification et un DCGAN ?<br><b>2.</b> Quel est le rôle du vecteur latent ?<br><b>3.</b> Pourquoi utilise-t-on ConvTranspose2d dans le générateur ?<br><b>4.</b> Pourquoi ConvTranspose2d n'est-elle pas une inversion exacte de Conv2d ?<br><b>5.</b> Pourquoi normaliser les images réelles entre −1 et 1 ?<br><b>6.</b> Quel est le rôle de Tanh à la sortie du générateur ?<br><b>7.</b> Pourquoi BCEWithLogitsLoss permet-elle de se passer d'une sigmoïde explicite dans le discriminateur ?<br><b>8.</b> Pourquoi utilise-t-on deux optimiseurs ?</p>''')}
{METHODE(["<b>R1-R2</b> : pense à la composition de chaque lot et à 60 000 ÷ 128 (le reste n'est pas nul) ; regarde aussi BatchNorm.",
 "<b>R3-R4</b> : quelles sont les <b>seules</b> étiquettes dont un GAN a besoin ? Si les plages de pixels diffèrent, D peut-il tricher ?",
 "<b>1-2</b> : supervisé contre génératif ; que se passe-t-il si on change z ? (E2, F2).",
 "<b>3-4</b> : tailles 1 → 7 → 14 → 28 (E6) ; « inverse en taille » ne veut pas dire « inverse en valeurs ».",
 "<b>5-6</b> : plage de sortie de Tanh = ? (B1). <b>7</b> : stabilité numérique de log(sigmoïde). <b>8</b> : deux réseaux, deux objectifs opposés."])}
{REFS(("F4", "corrigé"), ("FS2", "suite du sujet"))}
""")

add("FS2", F, "Sujet du TP — questions 9 à 15 et synthèse", f"""
{SUJET("TP DCGAN Fashion-MNIST · questions d'analyse et de synthèse", '''
<p><b>9.</b> Quel est le rôle de <span style="font-family:Consolas,monospace">detach()</span> lors de la mise à jour du discriminateur ?<br><b>10.</b> Pourquoi ne doit-on pas détacher les images générées lors de la mise à jour du générateur ?<br><b>11.</b> Les pertes G et D diminuent-elles nécessairement ensemble ? Justifier.<br><b>12.</b> Quelle variante semble produire les échantillons les plus reconnaissables ? Sur quels éléments fondez-vous votre réponse ?<br><b>13.</b> Avez-vous observé des artefacts en damier ? Dans quelle variante ?<br><b>14.</b> Les images générées sont-elles diversifiées ? Existe-t-il un indice de mode collapse ?<br><b>15.</b> Quelles limites présente une évaluation uniquement visuelle ?</p>
<p><b>Synthèse.</b> <b>S1.</b> Quel est l'apport expérimental de BatchNormalization dans vos résultats ? · <b>S2.</b> Dans votre expérience, quel est l'avantage ou l'inconvénient de ConvTranspose2d par rapport à Upsample + Conv2d ? · <b>S3.</b> Que faudrait-il contrôler pour rendre la comparaison plus rigoureuse ?</p>''')}
{METHODE(["<b>9-10</b> : par où passe le gradient ? Qui doit apprendre à cette étape ? (F3).",
 "<b>11</b> : un jeu à deux joueurs : si l'un gagne, l'autre… ? Pense aux valeurs d'équilibre 1,39 / 0,69 (E6).",
 "<b>12-14</b> : réponds avec <b>tes</b> grilles d'images ; cite le nombre d'époques de chaque variante (15 contre 8).",
 "<b>15</b> : subjectif ? combien d'images ? diversité ? quelle métrique objective (E4) ?",
 "<b>S1-S3</b> : compare les courbes et grilles ; liste tout ce qui doit être <b>identique</b> entre deux expériences."])}
{REFS(("F5", "corrigé"), ("E4", "FID / IS"))}
""")

C_GEN = """class Generator(nn.Module):
    def __init__(self, latent_dim=100, use_batchnorm=True):
        super().__init__()
        layers = [nn.ConvTranspose2d(latent_dim, 128, 7, 1, 0,      # 100x1x1 -> 128x7x7
                                     bias=not use_batchnorm)]      # biais inutile avant BatchNorm
        if use_batchnorm:
            layers.append(nn.BatchNorm2d(128))                      # normalise les activations
        layers += [nn.ReLU(True),
                   nn.ConvTranspose2d(128, 64, 4, 2, 1,             # 128x7x7 -> 64x14x14
                                      bias=not use_batchnorm)]
        if use_batchnorm:
            layers.append(nn.BatchNorm2d(64))
        layers += [nn.ReLU(True),
                   nn.ConvTranspose2d(64, 1, 4, 2, 1),              # 64x14x14 -> 1x28x28
                   nn.Tanh()]                                       # pixels dans [-1, 1]
        self.model = nn.Sequential(*layers)

    def forward(self, z):
        return self.model(z)                                        # bruit -> image

class Discriminator(nn.Module):
    def __init__(self):
        super().__init__()
        self.model = nn.Sequential(
            nn.Conv2d(1, 64, 4, 2, 1),                # 1x28x28 -> 64x14x14 (pas de BatchNorm)
            nn.LeakyReLU(0.2, inplace=True),          # gradient non nul pour x < 0
            nn.Conv2d(64, 128, 4, 2, 1, bias=False),  # -> 128x7x7
            nn.BatchNorm2d(128),
            nn.LeakyReLU(0.2, inplace=True),
            nn.Conv2d(128, 1, 7, 1, 0))               # -> 1x1x1 : un logit par image

    def forward(self, image):
        return self.model(image).view(-1)             # (B,1,1,1) -> (B,)"""

C_LOOP = """for real, _ in train_loader:                      # étiquettes de classe ignorées
    real = real.to(device)
    batch = real.size(0)
    real_targets = torch.ones(batch, device=device)   # 1 = réel
    fake_targets = torch.zeros(batch, device=device)  # 0 = généré

    # 1) Discriminateur
    optimizer_D.zero_grad(set_to_none=True)          # remet les gradients à zéro
    loss_real = criterion(discriminator(real), real_targets)
    z = torch.randn(batch, LATENT_DIM, 1, 1, device=device)
    fake = generator(z)
    loss_fake = criterion(discriminator(fake.detach()), fake_targets)  # detach : G figé
    loss_D = loss_real + loss_fake
    loss_D.backward(); optimizer_D.step()            # met à jour D seulement

    # 2) Générateur
    optimizer_G.zero_grad(set_to_none=True)
    for p in discriminator.parameters(): p.requires_grad_(False)       # gèle D
    z = torch.randn(batch, LATENT_DIM, 1, 1, device=device)
    fake = generator(z)                               # PAS de detach
    loss_G = criterion(discriminator(fake), real_targets)  # cible 1 : tromper D
    loss_G.backward(); optimizer_G.step()            # gradient traverse D puis G
    for p in discriminator.parameters(): p.requires_grad_(True)        # dégèle D"""

add("F1", F, "Objectif, déroulé, corrections apportées au code", f"""
{UL(["<b>But du TP</b> : générer des vêtements 28 × 28 (Fashion-MNIST) avec un DCGAN en PyTorch sur Colab.",
 "<b>Comparer 3 générateurs</b> : <b>référence</b> (ConvTranspose + BatchNorm, 15 époques), <b>sans BatchNorm</b> et <b>Upsample + Conv2d</b> (8 époques).",
 "Fichier corrigé et commenté ligne par ligne : <i>DeepLearning/TP-corriges/DCGAN_FashionMNIST_corrige.py</i>."])}
{T(["Étape (section du notebook)", "Ce que fait le code"], [
 ["0. Préparation", "Imports, graine 42 (reproductible), choix GPU / CPU, cuDNN déterministe"],
 ["1. Hyperparamètres", "BATCH_SIZE 128 · LATENT_DIM 100 · LR 0,0002 · BETA1 0,5 · 15 et 8 époques"],
 ["2. Données", "ToTensor (→ [0, 1]) puis Normalize(0,5 ; 0,5) (→ [−1, 1]) ; DataLoader shuffle, drop_last"],
 ["3-4. Réseaux", "Generator, GeneratorUpsample, Discriminator + tests de forme (assert)"],
 ["5. Initialisation", "weights_init (N(0 ; 0,02)), BCEWithLogitsLoss, bruit fixe de 16 images"],
 ["6. Entraînement", "train_dcgan() : 2 optimiseurs Adam, étape D puis étape G, historique des pertes, instantanés"],
 ["7-13. Expériences", "3 entraînements, courbes, grilles, tableau récapitulatif, diversité pixel"],
 ["14-15. Sauvegarde", "torch.save(state_dict) → rechargement → 64 nouvelles images"]], [28, 72])}
{T(["Correction", "Pourquoi"], [
 ["Une seule fonction d'affichage show_image_grid (grid.permute(1, 2, 0))", "Le fichier avait 2 versions de la même fonction.<br>make_grid rend déjà 3 canaux (C, H, W) → il suffit de permuter en (H, W, C) pour Matplotlib"],
 ["Même correction dans la comparaison visuelle (section 10)", "Cohérence ; le <i>squeeze()</i> et le <i>cmap</i> étaient inutiles sur une image RGB"],
 ["<i>from IPython.display import display</i> ajouté", "<i>display(summary_df)</i> provoquait NameError hors Colab"],
 ["Apostrophes parasites supprimées, commentaires uniformisés", "Lisibilité"],
 ["Réponses aux 4 remarques, 15 questions, 3 questions de synthèse ajoutées", "Demandé par le TP (pages F4, F5)"]], [44, 56], cls="t ct")}
{KEY("La logique du TP (architectures, boucle, pertes) était correcte : elle est conservée telle quelle.")}
""")

add("F2", F, "Le générateur et le discriminateur expliqués", f"""
{CODE(C_GEN)}
<div class="calc">ConvTranspose2d : H<sub>out</sub> = (H<sub>in</sub> − 1) × stride − 2 × padding + kernel   1 → 7 → 14 → 28<br>Conv2d : H<sub>out</sub> = (H<sub>in</sub> + 2 × padding − kernel) / stride + 1        28 → 14 → 7 → 1</div>
{T(["Choix", "Raison"], [["Pas de BatchNorm sur la 1re couche de D et la sortie de G", "Règle DCGAN : garder la vraie distribution des pixels d'entrée / de sortie"],
 ["bias = not use_batchnorm", "BatchNorm soustrait la moyenne : un biais avant elle ne sert à rien"], ["Pas de Sigmoid à la fin de D", "BCEWithLogitsLoss l'applique elle-même (stable)"],
 ["Variante Upsample + Conv2d", "Upsample double la taille sans poids (plus proche voisin), puis une Conv2d 3 × 3 apprend à affiner → pas de damier, images plus lisses"]], [36, 64])}
""")

add("F3", F, "La boucle d'entraînement expliquée", f"""
{CODE(C_LOOP)}
{T(["Instruction", "Explication"], [
 ["<b>zero_grad</b>", "PyTorch additionne les gradients : il faut les remettre à zéro avant chaque calcul"],
 ["<b>fake.detach()</b> (étape D)", "Coupe le graphe : la perte de D ne remonte pas dans G"],
 ["<b>requires_grad_(False)</b> sur D (étape G)", "Évite de calculer des gradients pour D, qui n'est pas mis à jour ici"],
 ["<b>criterion(D(fake), real_targets)</b>", "G est récompensé quand D se trompe et dit « réel » (perte non saturante)"],
 ["<b>backward()</b> / <b>step()</b>", "Calcule les gradients / applique la mise à jour d'Adam"],
 ["<b>generator.eval()</b> + <b>torch.no_grad()</b>", "Mode inférence (BatchNorm figée), pas de graphe : pour les images de suivi"],
 ["<b>torch.save(state_dict())</b>", "Sauvegarde des <b>poids</b> seulement : il faut recréer Generator(...) avant load_state_dict"]], [34, 66])}
{KEY("Ordre à retenir : D d'abord (réel → 1, faux détaché → 0), puis G (faux non détaché → 1). Deux optimiseurs, deux pertes, mises à jour alternées.")}
""")

add("F4", F, "Réponses : remarques de la section 2 et questions 1 à 8", f"""
{Q("R1", "Pourquoi mélanger les exemples avec shuffle=True ?")}{A("<b>Pour que chaque lot soit représentatif de toutes les classes</b> et que l'ordre du fichier n'influence pas l'apprentissage (gradients moins biaisés, pas de cycles).")}
{Q("R2", "Pourquoi drop_last=True est-il pratique ici ?")}{A("<b>Tous les lots ont la même taille</b> → cibles de taille fixe, statistiques de BatchNorm stables. Car 60 000 / 128 n'est pas entier : le dernier lot (96 images) serait plus petit.")}
{Q("R3", "Pourquoi les étiquettes ne sont-elles pas nécessaires ?")}{A("<b>GAN non conditionnel : il apprend la distribution des images, pas leur classe.</b> Ses seules étiquettes sont réel (1) / généré (0), créées dans la boucle.")}
{Q("R4", "Et si les vraies images étaient dans [0, 1] et la sortie de G dans [−1, 1] ?")}{A("<b>L'entraînement échoue ou ralentit fortement.</b> D séparerait trivialement réel et faux par la plage des pixels (aucun pixel réel négatif) ; il gagnerait sans apprendre les formes, G recevrait des gradients inutiles.")}
{Q(1, "Différence entre un CNN de classification et un DCGAN ?")}{A("<b>CNN de classification : image → étiquette (supervisé). DCGAN : génératif, bruit → image.</b> Deux CNN en compétition : G transforme un bruit en image (convolutions transposées), D classe réel / généré ; aucune étiquette de classe.")}
{Q(2, "Rôle du vecteur latent ?")}{A("<b>Source d'aléa et « graine » de l'image</b> : chaque z (100 valeurs de N(0, 1)) donne une image différente ; G apprend à transformer cet espace simple en distribution de vêtements ; des z proches donnent des images proches.")}
{Q(3, "Pourquoi ConvTranspose2d dans le générateur ?")}{A("<b>Pour agrandir les cartes avec des filtres appris</b> (1 → 7 → 14 → 28) : c'est l'inverse, en taille, des convolutions à pas 2 de D.")}
{Q(4, "Pourquoi n'est-elle pas une inversion exacte de Conv2d ?")}{A("<b>Elle n'inverse que les dimensions, pas les valeurs</b> : ses poids sont appris indépendamment, et une convolution perd de l'information (plusieurs entrées → même sortie), donc n'est pas inversible.")}
{Q(5, "Pourquoi normaliser les images réelles entre −1 et 1 ?")}{A("<b>Même plage que la sortie Tanh de G</b> (voir R4) ; des données centrées sur 0 facilitent aussi l'optimisation.")}
{Q(6, "Rôle de Tanh à la sortie du générateur ?")}{A("<b>Borner chaque pixel dans [−1, 1]</b>, la plage des vraies images ; fonction centrée et à bons gradients (recommandée par l'article DCGAN).")}
{Q(7, "Pourquoi BCEWithLogitsLoss permet-elle de se passer de la sigmoïde dans D ?")}{A("<b>Elle applique elle-même la sigmoïde puis la BCE</b>, en un seul calcul numériquement stable (log-sum-exp) : pas de log(0) ni de saturation. D sort donc un logit brut.")}
{Q(8, "Pourquoi deux optimiseurs ?")}{A("<b>G et D sont deux réseaux aux objectifs opposés</b> : chacun met à jour ses propres paramètres avec sa propre perte, à tour de rôle, avec ses propres états Adam.")}
""")

add("F5", F, "Réponses : questions 9 à 15 et synthèse", f"""
{Q(9, "Rôle de detach() lors de la mise à jour de D ?")}{A("<b>Couper le graphe</b> pour que la perte de D ne calcule pas de gradients dans G (G n'est pas entraîné à cette étape ; économie de calcul).")}
{Q(10, "Pourquoi ne pas détacher les images générées lors de la mise à jour de G ?")}{A("<b>Détacher bloquerait le gradient : G n'apprendrait rien.</b> G apprend grâce au gradient qui traverse D jusqu'à lui.")}
{Q(11, "Les pertes G et D diminuent-elles nécessairement ensemble ?")}{A("<b>Non : c'est un jeu à somme nulle.</b> Quand D progresse, la perte de G monte, et inversement ; les courbes oscillent autour d'un équilibre. La qualité se juge sur les images.")}
{Q(12, "Quelle variante produit les échantillons les plus reconnaissables ?")}{A("<b>En général la référence (ConvTranspose + BatchNorm)</b> — à rédiger d'après l'exécution : silhouettes nettes de chaussures, pantalons, sacs. Justifier avec la grille finale et préciser qu'elle a 15 époques contre 8 (comparaison inégale).")}
{Q(13, "Artefacts en damier ? Dans quelle variante ?")}{A("<b>Possibles dans les variantes ConvTranspose2d (référence, sans BatchNorm) ; pas avec Upsample + Conv2d.</b> Ils viennent du chevauchement inégal des noyaux ; ici kernel 4 et stride 2 le limitent. Upsample + Conv2d les évite, mais donne des images plus floues.")}
{Q(14, "Images diversifiées ? Indice de mode collapse ?")}{A("<b>Vérifier que la grille contient plusieurs types de vêtements</b> et que la diversité pixel (section 13) n'est pas proche de 0. Mode collapse = mêmes images quels que soient les z.")}
{Q(15, "Limites d'une évaluation uniquement visuelle ?")}{A("<b>Subjective et sur peu d'images</b> : ne mesure ni la diversité globale ni la couverture des 10 classes, ne permet pas de comparer finement → utiliser FID, IS, précision / rappel génératifs.")}
{Q("S1", "Apport expérimental de BatchNormalization ?")}{A("<b>Stabilise la distribution des activations de G</b> : apprentissage plus rapide et stable ; sans elle, images plus bruitées ou mode collapse (à confirmer avec ses courbes).")}
{Q("S2", "ConvTranspose2d vs Upsample + Conv2d ?")}{A("<b>ConvTranspose2d</b> : agrandissement appris, détails plus nets, risque de damier.<br><b>Upsample + Conv2d</b> : pas de damier, interpolation sans poids, images plus lisses.")}
{Q("S3", "Que contrôler pour une comparaison rigoureuse ?")}{A("<b>Tout garder identique sauf la variante testée</b> : même nombre d'époques (15 partout), même graine et même initialisation, même bruit fixe, plusieurs exécutions (moyenne ± écart-type) et une métrique objective (FID).")}
""")

# =================================================================== G TP YOLO
G = "G · TP YOLO trafic (Ultralytics)"

C_YAML = """path: /content/drive/MyDrive/MyDataset   # racine du dataset
train: images/train                       # images d'entraînement
val: images/val                           # validation (choix de best.pt)
test: images/test                         # test (optionnel)
nc: 2                                     # nombre de classes
names:                                    # ID (1er nombre du .txt) -> nom
  0: Clean
  1: Dusty"""

C_DRAW = """xc, yc, bw, bh = map(float, values[1:])   # normalisés entre 0 et 1
xc, bw = xc * width, bw * width           # -> pixels (x vers la droite)
yc, bh = yc * height, bh * height         # -> pixels (y vers le BAS)
x1, y1 = int(xc - bw / 2), int(yc - bh / 2)   # xmin, ymin (haut-gauche)
x2, y2 = int(xc + bw / 2), int(yc + bh / 2)   # xmax, ymax (bas-droit)
cv2.rectangle(image, (x1, y1), (x2, y2), (0, 255, 0), 2)   # cadre vert
cv2.putText(image, class_names.get(class_id, str(class_id)),
            (x1, max(y1 - 10, 15)), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)"""

C_TRAIN = """model = YOLO("yolo26n.pt")            # poids pré-entraînés COCO (n = nano)
results = model.train(data=DATA_YAML,  # fichier YAML du dataset
                      epochs=10,       # passages complets sur les données
                      imgsz=640,       # images redimensionnées en 640 x 640
                      batch=16,        # 16 images par mise à jour
                      project=PROJECT, name=RUN_NAME, exist_ok=True)
BEST = f"{PROJECT}/{RUN_NAME}/weights/best.pt"   # meilleurs poids (meilleur mAP)

model = YOLO(BEST)
metrics = model.val(data=DATA_YAML)              # mAP50 = metrics.box.map50
results = model.predict(source=PREDICT_IMAGE, conf=0.25, imgsz=640, save=True)
display(Image.fromarray(results[0].plot()[:, :, ::-1]))   # BGR -> RGB
for box in results[0].boxes:
    print(model.names[int(box.cls[0])], float(box.conf[0]),
          box.xyxy[0].tolist(), box.xywh[0].tolist())"""

add("G0", G, "Résumé : le TP YOLO trafic en un coup d'œil", f"""
{FLOW([("Installer", "pip ultralytics · Drive"), ("YAML", "path, train, val, nc, names"), ("Vérifier", "1 .txt par image"), ("Visualiser", "boîtes OpenCV"), ("Entraîner", "yolo26n.pt · 10 époques · 640"), ("Évaluer", "model.val() → mAP"), ("Prédire", "best.pt · conf 0,25")], dark=(4,), per_row=4)}
{RESUME(["But : détecter <b>21 types de véhicules</b> avec YOLO26 nano, en partant de poids pré-entraînés COCO (G1).",
 "Le <b>YAML</b> dit où sont les images et combien de classes il y a (nc) avec leurs noms (names) (G2).",
 "Annotation : <b>classe xc yc w h</b> normalisés entre 0 et 1, un fichier .txt par image (G2, D3).",
 "Dessin : multiplier par la largeur / hauteur, puis coins = centre ± moitié ; OpenCV lit en <b>BGR</b> (G2B).",
 "<b>best.pt</b> = meilleure époque sur la validation ; <b>last.pt</b> = dernière époque (G3).",
 "Résultat : results[0].boxes → xyxy, xywh, conf, cls ; results.png et matrice de confusion pour juger (G3)."])}
{PIEGES(["Prédire avec un chemin de poids qui n'est pas celui de l'entraînement (erreur corrigée dans le TP).", "image.shape donne (hauteur, largeur, canaux) : pas (largeur, hauteur).", "Afficher plot() sans inverser BGR → RGB : couleurs fausses."])}
{REFS(("GS1", "exercices sans réponse"), ("G3", "paramètres"), ("D7", "méthode générale"))}
{KEY("En une phrase : YAML → annotations vérifiées → model.train() depuis un modèle pré-entraîné → model.val() (mAP) → model.predict() avec best.pt.")}
""")

add("GS1", G, "Exercices type examen sur le TP YOLO", f"""
{SUJET("Exercices type examen · TP YOLO trafic · ≈ 30 min · documents autorisés", '''
<p>Un dataset de trafic contient des images annotées de <b>21 classes</b> de véhicules (ambulance, bus, car, motorbike, rickshaw, truck…). On l'entraîne avec Ultralytics sur Google Colab.</p>
<p><b>1.</b> Écrire le fichier YAML du dataset (dossier /content/drive/MyDrive/Trafic, sous-dossiers images/train, images/val, images/test). Quelles clés sont obligatoires ?</p>
<p><b>2.</b> Une image fait 1 280 × 720 pixels. Sa ligne d'annotation est <span style="font-family:Consolas,monospace">5 0.4531 0.6120 0.2210 0.1405</span>. Que signifie chaque nombre ? Calculer les coins (x1, y1) et (x2, y2) en pixels entiers, comme dans draw_yolo_labels().</p>
<p><b>3.</b> Expliquer l'instruction <span style="font-family:Consolas,monospace">model.train(data=DATA_YAML, epochs=10, imgsz=640, batch=16)</span> et le choix de <span style="font-family:Consolas,monospace">yolo26n.pt</span>.</p>
<p><b>4.</b> Quelle est la différence entre best.pt et last.pt ? Lequel utiliser pour prédire ?</p>
<p><b>5.</b> Après <span style="font-family:Consolas,monospace">model.predict(source, conf=0.25)</span>, que contiennent box.xyxy, box.xywh, box.conf et box.cls ? Pourquoi écrit-on <span style="font-family:Consolas,monospace">plot()[:, :, ::-1]</span> ?</p>
<p><b>6.</b> Le modèle ne détecte pas les motos lointaines la nuit. Donner trois causes possibles et une solution pour chacune.</p>''')}
{METHODE(["<b>1</b> : 5 informations : racine, train, val, (test), nc, names (G2).",
 "<b>2</b> : x × 1 280, y × 720 ; puis x1 = int(xc − w/2)… Recopie l'ordre exact du code C_DRAW (G2, D3). Le premier nombre est un ID, pas une coordonnée.",
 "<b>3</b> : un paramètre = une ligne d'explication ; « n » = nano ; pourquoi partir d'un modèle pré-entraîné ? (G3, D7).",
 "<b>4</b> : sur quel critère « meilleur » est-il choisi ? (G3).",
 "<b>5</b> : format coins contre format centre ; OpenCV et l'ordre des couleurs (G3).",
 "<b>6</b> : petite taille, conditions différentes de l'entraînement, seuil de confiance, données (D6)."])}
{REFS(("G2", "corrigé 1-2"), ("G2B", "code de dessin"), ("G3", "corrigé 3-5"), ("D6", "corrigé 6"))}
""")

add("G1", G, "Déroulé du TP · corrections apportées au code", f"""
{UL(["<b>But</b> : entraîner YOLO26 (Ultralytics) à détecter <b>21 types de véhicules</b> (ambulance, bus, car, motorbike, rickshaw, truck…) sur un dataset trafic, puis prédire sur de nouvelles images.",
 "Exemple secondaire : dataset Car-Damage (Clean / Dusty).", "Fichier corrigé et commenté : <i>DeepLearning/TP-corriges/YOLO_Trafic_Detection_corrige.py</i>."])}
{OL(["Installer Ultralytics, monter Google Drive.", "Écrire / lire le <b>YAML</b> du dataset (chemins, nc, names).", "Vérifier que chaque image a son fichier .txt.", "<b>Visualiser</b> les annotations (boîtes dessinées avec OpenCV).", "<b>Entraîner</b> depuis yolo26n.pt.", "<b>Évaluer</b> (mAP).", "<b>Prédire</b> et afficher les boîtes (image + tenseurs)."])}
{T(["Problème dans le fichier d'origine", "Correction"], [
 ["Pas de <i>pip install</i> ni de <i>drive.mount</i> : chemins /content/drive introuvables", "Cellule 0 : installation + montage de Drive"],
 ["Chemins répétés partout, deux datasets mélangés", "Une cellule de configuration unique (BASE, DATA_YAML, IMAGE_DIR…)"],
 ["Noms de classes lus tantôt comme liste, tantôt comme dict", "Conversion automatique en dict {{ID: nom}}"],
 ["Code de dessin des boîtes copié deux fois", "Une fonction <i>draw_yolo_labels()</i>"],
 ["Entraînement dans runs/detect/train mais prédiction avec …/runs-Trafic-Test1/… et …/Results-YOLO26-Test1-3/…", "<i>project</i>, <i>name</i>, <i>exist_ok=True</i> fixés ; best.pt relu au même chemin"],
 ["Pas d'évaluation chiffrée", "<i>model.val()</i> → mAP50 et mAP50-95"],
 ["Blocs de code « commentés » par des triples guillemets", "Supprimés ; 2e expérience gardée en option, commentée"]], [50, 50], cls="t ct")}
""")

add("G2", G, "YAML, format des annotations, calcul des coins", f"""
{H("Le fichier YAML du dataset (corrigé GS1 q. 1)")}
{CODE(C_YAML)}
<p class="sm"><b>Clés à écrire</b> : path (racine) · train · val · test (optionnel) · <b>nc</b> (nombre de classes) · <b>names</b> (ID → nom).</p>
{H("Le format d'annotation YOLO (un .txt par image, une ligne par objet)")}
<div class="calc">classe  xc  yc  w  h        ex.   5 0.4531 0.6120 0.2210 0.1405<br>valeurs NORMALISÉES par la largeur / hauteur de l'image (entre 0 et 1) ; le fichier porte le même nom que l'image</div>
{CALC([("Réponse", "<b>classe 5 (car) · coins (438, 390) et (721, 491)</b>"),
 ("Lire la ligne", "5 0.4531 0.6120 0.2210 0.1405 → classe 5 (car) · xc, yc, w, h normalisés"),
 ("Pixels (1 280 × 720)", "xc = 0,4531 × 1 280 = 579,97 · w = 0,2210 × 1 280 = 282,88 · yc = 0,6120 × 720 = 440,64 · h = 0,1405 × 720 = 101,16"),
 ("Coins", "x1 = int(579,97 − 141,44) = 438 · y1 = int(440,64 − 50,58) = 390 · x2 = int(579,97 + 141,44) = 721 · y2 = int(440,64 + 50,58) = 491"),
 ("Conclure", "cv2.rectangle(image, (438, 390), (721, 491), …) : coin haut-gauche puis bas-droit")], title="Calcul — corrigé GS1 q. 2 (image 1 280 × 720)")}
""")

add("G2B", G, "Dessiner les boîtes avec OpenCV (draw_yolo_labels)", f"""
{H("Le code de dessin (fonction draw_yolo_labels)")}
{CODE(C_DRAW)}
{T(["Point", "Explication"], [["<b>cv2.imread</b> puis <b>cvtColor(BGR2RGB)</b>", "OpenCV lit en BGR ; Matplotlib attend du RGB (sinon couleurs inversées)"],
 ["<b>image.shape</b>", "(hauteur, largeur, canaux) : dans cet ordre !"], ["<b>len(values) != 5</b> → ignorée", "Ligne vide ou polygone de segmentation"],
 ["<b>max(y1 − 10, 15)</b>", "Texte au-dessus de la boîte sans sortir de l'image"]], [34, 66])}
{FLOW([("Lire la ligne", "classe xc yc w h"), ("× largeur", "xc, w en pixels"), ("× hauteur", "yc, h en pixels"), ("Coins", "centre ± moitié"), ("Dessiner", "cv2.rectangle")], dark=(3,))}
{KEY("x se multiplie par la LARGEUR, y par la HAUTEUR ; puis x1 = xc − w/2, y1 = yc − h/2 (haut-gauche), x2 = xc + w/2, y2 = yc + h/2 (bas-droit).")}
""")

add("G3", G, "Entraîner, évaluer, prédire, lire les résultats", f"""
{CODE(C_TRAIN)}
{T(["Paramètre / objet", "Signification"], [
 ["<b>yolo26n.pt</b>", "Modèle YOLO26 taille <b>nano</b> pré-entraîné sur COCO (s, m, l, x = plus gros, plus précis, plus lents)"],
 ["<b>epochs · imgsz · batch</b>", "Nombre de passages · taille d'entrée · images par mise à jour"],
 ["<b>best.pt / last.pt</b>", "Poids de la meilleure époque (mAP de validation) / de la dernière époque"],
 ["<b>conf=0.25</b>", "Seuil de confiance : boîtes sous 25 % ignorées"],
 ["<b>save=True</b>", "Enregistre l'image annotée dans le dossier runs"],
 ["<b>results[0].plot()</b>", "Image annotée en BGR → <i>[:, :, ::-1]</i> pour l'afficher en RGB"],
 ["<b>box.xyxy</b> / <b>box.xywh</b>", "(xmin, ymin, xmax, ymax) / (xc, yc, w, h) en pixels"],
 ["<b>box.conf</b> · <b>box.cls</b> · <b>model.names</b>", "Confiance · ID de classe · dictionnaire ID → nom"],
 ["<b>model.info()</b>", "Nombre de couches, de paramètres et de GFLOPs"],
 ["<b>Fichiers produits</b>", "results.png (courbes de pertes et mAP), confusion_matrix.png, PR_curve.png, weights/"]], [30, 70], cls="t ct")}
{KEY("Le résultat d'une prédiction = une liste d'objets Results (un par image) ; chaque Results contient .boxes, et chaque boîte xyxy, xywh, conf, cls.")}
""")

# =================================================================== L lexique
add("L1", "L · Lexique — définitions clés", "Définitions clés (A → F)", GLOSS([
    ("Adam", "Optimiseur à pas adaptatif par poids, le plus utilisé (DCGAN : lr = 0,0002, β1 = 0,5)."),
    ("Anchor box", "Boîte d'ancrage de taille et ratio prédéfinis, corrigée par le modèle (YOLOv2-v7)."),
    ("Anchor-free", "Prédiction directe des distances (l, t, r, b) depuis un point, sans ancres (YOLOv8+)."),
    ("Backbone · neck · head", "Extraction des caractéristiques · fusion multi-échelles · prédiction (boîtes, classes)."),
    ("Batch / époque", "Lot d'exemples par mise à jour / passage complet sur les données d'entraînement."),
    ("BatchNorm", "Normalise les activations sur le lot : apprentissage plus stable."),
    ("best.pt / last.pt", "Poids de la meilleure époque (mAP de validation) / de la dernière époque."),
    ("Bounding box", "Rectangle englobant un objet : (xmin, ymin, xmax, ymax) ou (xc, yc, w, h)."),
    ("CNN", "Réseau convolutif : filtres appris qui extraient des motifs d'image."),
    ("Colab", "Notebooks Jupyter gratuits de Google dans le cloud, avec GPU."),
    ("ConvTranspose2d", "Convolution transposée : agrandit une carte avec des filtres appris."),
    ("Data augmentation", "Nouvelles images d'entraînement par transformations (rotation, zoom, retournement…)."),
    ("DCGAN", "GAN convolutif (Radford, 2015) : Conv / ConvTranspose, BatchNorm, ReLU, LeakyReLU, Tanh."),
    ("Deepfake", "Contenu synthétique réaliste (visage, voix) produit par deep learning, souvent par GAN."),
    ("Détection", "Classification + localisation de chaque objet d'une image."),
    ("Discriminateur", "Réseau du GAN qui classe réel / généré."),
    ("Dropout", "Désactivation aléatoire de neurones à l'entraînement contre l'overfitting."),
    ("Feature map", "Carte de réponse d'un filtre : où le motif apparaît."),
    ("FID", "Fréchet Inception Distance : écart entre images réelles et générées ; plus bas = mieux."),
    ("Filtre / kernel", "Petite matrice de poids appris (3 × 3) qui glisse sur l'image et détecte un motif local."),
    ("Flatten", "Aplatit des cartes 3D en vecteur 1D avant les couches denses."),
    ("Fonction de perte (loss)", "Écart prédiction / vérité, à minimiser : BCE (binaire), CCE (multiclasse), MSE (régression)."),
]))
add("L1B", "L · Lexique — définitions clés", "Définitions clés (suite, G → Y)", GLOSS([
    ("GAN", "Générateur et discriminateur en compétition pour générer des données réalistes."),
    ("Générateur", "Réseau du GAN qui transforme un bruit en donnée."),
    ("IoU", "Intersection / union de deux boîtes (0 à 1) ; détection valide si ≥ 0,5."),
    ("Itération", "Une mise à jour des poids = un batch ; itérations par époque = dataset ÷ batch."),
    ("Logit", "Score brut avant sigmoïde / softmax."),
    ("LSTM", "RNN à cellule mémoire et portes (oubli, entrée, sortie) pour les dépendances longues."),
    ("mAP", "Moyenne des AP (aires sous les courbes précision-rappel) de toutes les classes."),
    ("mAP50 / mAP50-95", "mAP au seuil IoU 0,50 / moyenne des mAP pour IoU = 0,50 … 0,95 (plus exigeant)."),
    ("Mode collapse", "Le générateur produit toujours les mêmes sorties."),
    ("NMS", "Supprime les boîtes redondantes : garde la plus confiante, retire celles d'IoU > seuil."),
    ("One-stage", "Détecteur qui prédit boîtes et classes en un seul passage (YOLO, SSD)."),
    ("Overfitting", "Surapprentissage : très bon sur l'entraînement, mauvais sur validation / test."),
    ("Padding", "Bordure de zéros ajoutée autour de l'image (« same » garde la taille)."),
    ("Perceptron", "Neurone unique à seuil : classifieur linéaire."),
    ("Pooling", "Réduit la taille des cartes (max ou moyenne)."),
    ("Précision / rappel", "P = TP / (TP + FP) : part juste des détections · R = TP / (TP + FN) : part des objets trouvés."),
    ("ReLU", "max(0, x) : activation des couches cachées (rapide, limite la disparition du gradient)."),
    ("Rétropropagation", "Calcul du gradient de la perte pour chaque poids, de la sortie vers l'entrée."),
    ("Sigmoïde", "1 / (1 + e<sup>−x</sup>) → ]0, 1[ : sortie de classification binaire."),
    ("Softmax", "Transforme K scores en probabilités de somme 1."),
    ("Stride", "Pas de déplacement du filtre (stride 2 → taille divisée par 2)."),
    ("Transfert d'apprentissage", "Repartir de poids pré-entraînés (COCO) pour une nouvelle tâche."),
    ("Vecteur latent z", "Bruit aléatoire d'entrée du générateur (dimension 100)."),
    ("YOLO", "You Only Look Once : détecteur d'objets one-stage temps réel fondé sur un CNN."),
]))

# =================================================================== X examen 2025-26
X = "X · Examen S1 2025-26 (Pr Lamii) corrigé"

add("X0", X, "Résumé : l'examen 2025-26 (CNN + LSTM)", f"""
{T(["Exercice", "Données", "Questions", "Pages de cours"], [
 ["<b>1 · CNN</b>", "images industrielles, niveaux de gris 128 × 128, 2 classes", "CNN vs MLP · architecture · rôle conv / ReLU / pooling / FC", "B1 B3 B6"],
 ["<b>2 · LSTM</b>", "ventes journalières, séquences de 30 jours, prédire J + 1", "limite des RNN · cellule LSTM · architecture · 2 métriques", "B4 B7"]], [14, 30, 36, 20], cls="t ct")}
{FLOW([("Image 128×128×1", "entrée"), ("Conv + Pool ×3", "32 → 64 → 128 filtres"), ("Flatten", "25 088"), ("Dense + Dropout", "128"), ("Dense(1) sigmoïde", "P(défectueuse)")], dark=(4,))}
{FLOW([("30 jours × 1", "séquence"), ("LSTM(64)", "return_sequences"), ("LSTM(32)", "dernier état"), ("Dense(16)", "ReLU"), ("Dense(1) linéaire", "vente J + 1")], dark=(4,))}
{RESUME(["Ex. 1 est une <b>classification binaire</b> → sortie sigmoïde + binary cross-entropy.",
 "Ex. 2 est une <b>régression</b> → sortie linéaire + MSE ; métriques MAE, RMSE (MAPE).",
 "CNN &gt; MLP : structure spatiale, poids <b>partagés</b> (320 contre ≈ 8,4 millions), invariance, hiérarchie.",
 "RNN : disparition du gradient ; LSTM : mémoire c<sub>t</sub> mise à jour par addition + 3 portes.",
 "Toujours justifier chaque couche par son <b>rôle</b> et donner les <b>tailles</b> de sortie."])}
{PIEGES(["Mettre softmax à 2 neurones ou sigmoïde en régression : vérifie le type de problème.", "Mélanger aléatoirement une série temporelle : le découpage train / test doit être <b>chronologique</b>."])}
{REFS(("XS1", "sujet sans réponse"), ("X1", "corrigé ex. 1"), ("X2", "corrigé ex. 2"))}
{KEY("Le barème n'est pas indiqué sur la copie : compte ≈ 10 points par exercice, soit ≈ 2,5 points par question.")}
""")

add("XS1", X, "Sujet — Examen S1 2025-26 (Pr Lamii)", f"""
{SUJET("<div>EXAMEN 1<sup>er</sup> semestre 2025-2026 · Deep Learning · SDDI 5 · Pr Nabil LAMII · durée 2 h 00 · documents autorisés</div>", '''
<p><b>Exercice 1 : Étude de cas – Réseau de neurones convolutifs (CNN)</b></p>
<p>Une entreprise souhaite développer un système automatique de <b>classification d'images industrielles</b> pour détecter des défauts sur des pièces mécaniques produites sur une chaîne de fabrication. Les images sont en niveaux de gris, de taille <b>128 × 128 pixels</b>, et appartiennent à deux classes : <b>Classe 0 : pièce conforme</b> · <b>Classe 1 : pièce défectueuse</b>.</p>
<p><b>1.</b> Expliquer pourquoi un CNN est plus adapté qu'un réseau de neurones entièrement connecté (MLP) pour ce type de problème.<br><b>2.</b> Proposer une architecture CNN simple adaptée à ce problème (types de couches, ordre, rôle de chaque couche).<br><b>3.</b> Expliquer le rôle des éléments suivants dans un CNN : couche de convolution · fonction d'activation ReLU · couche de pooling · couche fully connected.</p>
<p><b>Exercice 2 : Étude de cas – Réseau de neurones récurrents LSTM</b></p>
<p>On dispose d'un jeu de données contenant les <b>ventes journalières d'un produit</b> sur une période de plusieurs années. L'objectif est de <b>prédire la vente du jour suivant</b> à partir des ventes passées. Chaque entrée du modèle correspond à une <b>séquence de ventes sur 30 jours consécutifs</b>.</p>
<p><b>1.</b> Expliquer pourquoi les réseaux RNN classiques rencontrent des difficultés pour modéliser des dépendances à long terme.<br><b>2.</b> Décrire le fonctionnement d'une cellule LSTM, en expliquant le rôle des portes (forget gate, input gate, output gate).<br><b>3.</b> Proposer une architecture LSTM adaptée à ce problème de prédiction de séries temporelles (types de couches et sortie du modèle).<br><b>4.</b> Citer deux métriques d'évaluation adaptées à ce problème de régression temporelle et expliquer brièvement leur signification.</p>''')}
{METHODE(["<b>Ex. 1 q. 1</b> : 4 arguments — voisinage des pixels, nombre de paramètres (fais le calcul 16 384 × 512), invariance à la position, hiérarchie bords → formes (B3, B6).",
 "<b>Ex. 1 q. 2</b> : écris un tableau couche / taille de sortie / rôle ; termine par la bonne sortie pour <b>2 classes</b> et la perte associée (B0, B6).",
 "<b>Ex. 1 q. 3</b> : une ligne par élément : ce qu'il fait + pourquoi on en a besoin (B3).",
 "<b>Ex. 2 q. 1</b> : mot-clé « gradient » ; que devient un nombre &lt; 1 multiplié 30 fois ? (B4).",
 "<b>Ex. 2 q. 2</b> : c<sub>t</sub>, puis chaque porte = une question (effacer ? ajouter ? sortir ?) ; écris les formules de B4.",
 "<b>Ex. 2 q. 3-4</b> : forme d'entrée (30, 1), couches LSTM, sortie adaptée à une <b>valeur réelle</b> ; métriques dans l'unité des ventes (B7)."])}
{REFS(("X1", "corrigé ex. 1"), ("X2", "corrigé ex. 2"))}
""")

add("X1", X, "Exercice 1 — étude de cas CNN (pièces défectueuses)", f"""
<p class="sm muted">Images industrielles en niveaux de gris 128 × 128, classe 0 = pièce conforme, classe 1 = pièce défectueuse. Corrigé rédigé (non officiel).</p>
{Q(1, "Pourquoi un CNN est-il plus adapté qu'un MLP pour ce problème ?")}
{AN("Le CNN garde le voisinage des pixels et partage ses poids : beaucoup moins de paramètres, et il trouve le défaut où qu'il soit.", [
 "<b>(1) Structure spatiale</b> : le MLP aplatit l'image en 16 384 valeurs et perd la notion de voisinage ; le CNN analyse des zones locales, or un défaut (fissure, rayure) est un <b>motif local</b>.",
 "<b>(2) Nombre de paramètres</b> : une couche dense de 512 neurones sur 128 × 128 = 16 384 × 512 ≈ <b>8,4 millions</b> de poids ; un filtre 3 × 3 n'a que 10 poids, <b>partagés</b> sur toute l'image (Conv2D 32 filtres : 320 paramètres) → moins de surapprentissage, moins de calcul.",
 "<b>(3) Invariance à la translation</b> : le même filtre détecte le défaut où qu'il soit.",
 "<b>(4) Hiérarchie</b> : bords → textures → formes du défaut, appris automatiquement."])}
{Q(2, "Proposer une architecture CNN simple (couches, ordre, rôle)")}
<p class="sm"><b>Réponse : 3 blocs Conv2D + MaxPooling (32 → 64 → 128 filtres) → Flatten → Dense(128) + Dropout → Dense(1, sigmoïde).</b></p>
{T(["Couche", "Sortie", "Rôle"], [["Input (128, 128, 1)", "128 × 128 × 1", "Image en niveaux de gris normalisée (/255)"], ["Conv2D(32, 3×3, ReLU) + MaxPooling(2×2)", "63 × 63 × 32", "Bords, contours simples"],
 ["Conv2D(64, 3×3, ReLU) + MaxPooling(2×2)", "30 × 30 × 64", "Textures, rayures"], ["Conv2D(128, 3×3, ReLU) + MaxPooling(2×2)", "14 × 14 × 128", "Formes du défaut"], ["Flatten", "25 088", "Vecteur pour la décision"],
 ["Dense(128, ReLU) + Dropout(0,5)", "128", "Combiner les caractéristiques, limiter l'overfitting"], ["Dense(1, sigmoïde)", "1", "P(défectueuse) : &gt; 0,5 → classe 1"]], [40, 20, 40], cls="t ct")}
<p class="sm">Compilation : <b>loss = binary_crossentropy</b>, optimiseur Adam, métriques accuracy + <b>rappel</b> (ne pas rater une pièce défectueuse). Data augmentation (rotations, retournements) si peu d'images défectueuses.</p>
{Q(3, "Rôle de la convolution, de ReLU, du pooling et de la couche fully connected")}
{T(["Élément", "Rôle"], [["<b>Couche de convolution</b>", "Fait glisser des filtres appris sur l'image pour extraire des caractéristiques locales (bords, textures) ; produit des feature maps"],
 ["<b>ReLU</b>", "max(0, x) : introduit la non-linéarité (sinon le réseau resterait linéaire), calcul rapide, limite la disparition du gradient"],
 ["<b>Pooling</b>", "Réduit la taille des cartes (max 2 × 2 → ÷ 2), garde l'information dominante, réduit le calcul et rend robuste aux petits décalages"],
 ["<b>Fully connected</b>", "Combine toutes les caractéristiques extraites pour prendre la décision finale (classe conforme / défectueuse)"]], [26, 74])}
""")

add("X2", X, "Exercice 2 — étude de cas LSTM (ventes journalières)", f"""
<p class="sm muted">Prédire la vente du jour suivant à partir de séquences de 30 jours consécutifs. Corrigé rédigé (non officiel).</p>
{Q(1, "Pourquoi les RNN classiques ont-ils du mal avec les dépendances à long terme ?")}
{AN("À cause de la disparition (ou explosion) du gradient : le RNN ne retient que le passé récent.", [
 "La rétropropagation dans le temps multiplie le gradient par les mêmes poids à chaque pas.",
 "Sur 30 pas : s'ils sont &lt; 1, le gradient tend vers 0 (les premiers jours n'influencent plus l'apprentissage) ; s'ils sont &gt; 1, il explose.",
 "Ex. il ignorerait l'effet d'un début de mois ou d'une saisonnalité hebdomadaire lointaine."])}
{Q(2, "Fonctionnement d'une cellule LSTM et rôle des portes")}
{AN("Une mémoire à long terme c<sub>t</sub>, mise à jour par addition (le gradient passe), contrôlée par 3 portes sigmoïdes (valeurs entre 0 et 1).", [
 "<b>Forget gate</b> f<sub>t</sub> : décide ce qu'on <b>efface</b> de c<sub>t−1</sub>.",
 "<b>Input gate</b> i<sub>t</sub> : décide quelle <b>nouvelle</b> information (candidat c̃<sub>t</sub> = tanh) on ajoute : c<sub>t</sub> = f<sub>t</sub> · c<sub>t−1</sub> + i<sub>t</sub> · c̃<sub>t</sub>.",
 "<b>Output gate</b> o<sub>t</sub> : décide ce qu'on <b>sort</b> : h<sub>t</sub> = o<sub>t</sub> · tanh(c<sub>t</sub>) (formules complètes en B4)."])}
{Q(3, "Architecture LSTM adaptée (couches et sortie)")}
<p class="sm"><b>Réponse : Input(30, 1) → LSTM(64) → Dropout → LSTM(32) → Dense(16) → Dense(1) linéaire.</b></p>
{T(["Couche", "Rôle"], [["Input (30, 1)", "30 pas de temps × 1 variable (ventes normalisées, ex. MinMaxScaler)"], ["LSTM(64, return_sequences=True)", "1re couche récurrente, renvoie toute la séquence"],
 ["Dropout(0,2)", "Limiter le surapprentissage"], ["LSTM(32)", "Résume la séquence en un vecteur (dernier état)"], ["Dense(16, ReLU)", "Combinaison non linéaire"],
 ["<b>Dense(1, activation linéaire)</b>", "<b>Une valeur</b> : la vente du jour J + 1 (régression, pas de sigmoïde ni softmax)"]], [38, 62], cls="t ct")}
<p class="sm">Compilation : <b>loss = MSE</b>, optimiseur Adam ; découpage chronologique train / test (pas de mélange aléatoire) ; dénormaliser la prédiction.</p>
{Q(4, "Deux métriques d'évaluation pour cette régression temporelle")}
<p class="sm"><b>Réponse : MAE et RMSE</b> (aussi MAPE).</p>
{T(["Métrique", "Signification"], [["<b>MAE</b> = (1/n) Σ |y − ŷ|", "Erreur moyenne en nombre de ventes (ex. MAE = 12 → on se trompe de 12 unités en moyenne) ; facile à interpréter"],
 ["<b>RMSE</b> = √((1/n) Σ (y − ŷ)²)", "Dans l'unité des ventes, pénalise plus fort les grosses erreurs (ruptures de stock)"],
 ["(aussi) <b>MAPE</b>", "Erreur moyenne en pourcentage, pour comparer des produits de volumes différents"]], [34, 66])}
{REFS(("B7B", "calcul des paramètres et des métriques"), ("B4", "cours LSTM"))}
""")

# =================================================================== Y DS 2026-27
Y = "Y · DS S1 2026-27 (Pr Chergui) corrigé"

add("Y0", Y, "Résumé : le DS 2026-27 (20 questions Keras)", f"""
{T(["Partie", "Questions", "Thèmes", "Pages de cours"], [
 ["<b>1 · Compréhension</b>", "1 à 11", "perceptron, dense, dropout, flatten, époque, frameworks, perte binaire, filtre, plusieurs convolutions, feature map, data augmentation", "B1-B3 B5"],
 ["<b>2 · Analyse de code</b>", "12 à 20", "Sequential, ImageDataGenerator, Conv2D(32, (3,3)), input_shape, 32 → 64 filtres, Dense(4, softmax), ordre de prédiction, perte, sauvegarde", "B3 B6 B7"]], [18, 12, 52, 18], cls="t ct")}
{H("Le pipeline Keras du sujet (partie 2)")}
{FLOW([("Données", "ImageDataGenerator · 1 dossier = 1 classe"), ("Modèle", "Sequential : Conv2D 32 → 64 → Dense"), ("Sortie", "Dense(4, softmax)"), ("Compiler", "categorical_crossentropy"), ("Sauver", "model.save(.keras / .h5)")], dark=(2,))}
{H("Prédire une nouvelle image (q. 18)")}
{FLOW([("Lire", "imread"), ("Taille", "resize"), ("Normaliser", "÷ 255"), ("Lot", "reshape (1, …)"), ("Prédire", "predict + argmax")], dark=(4,))}
{RESUME(["Réponse courte = <b>définition + rôle + exemple chiffré</b> (ex. 896 paramètres, 3 136 valeurs).",
 "4 classes → <b>4 neurones softmax</b> + <b>categorical_crossentropy</b> (labels one-hot).",
 "À la prédiction, refaire <b>exactement</b> le prétraitement de l'entraînement (taille, ÷ 255, dimension du lot).",
 "Le nombre de filtres double (32 → 64) quand la taille est divisée par 2 par le pooling."])}
{REFS(("YS1", "sujet partie 1"), ("YS2", "sujet partie 2"), ("Y1", "corrigé"))}
{KEY("Le barème n'est pas indiqué : 20 questions en 2 h ≈ 1 point et 5 minutes par question. Ne bloque pas plus de 6 minutes sur une question.")}
""")

add("YS1", Y, "Sujet — DS S1 2026-27, partie 1 (questions 1-11)", f"""
{SUJET("<div>Devoirs surveillés 1<sup>er</sup> semestre 2026-2027 · Deep Learning · SDDI 5 · Pr Adil CHERGUI · durée 2 h 00 · documents autorisés</div>", '''
<p><b>Partie 1 : Questions de compréhension</b></p>
<p><b>1.</b> Qu'est-ce qu'un perceptron ?<br><b>2.</b> Qu'est-ce qu'une couche entièrement connectée (dense) ?<br><b>3.</b> Qu'est-ce que le Dropout et à quoi sert-il ?<br><b>4.</b> Expliquez le rôle de la couche Flatten dans un réseau de neurones.<br><b>5.</b> Qu'est-ce qu'une époque (epoch) dans l'entraînement d'un réseau ?<br><b>6.</b> Donnez deux exemples de frameworks de deep learning et leur particularité.<br><b>7.</b> Donnez un exemple de fonction de perte pour la classification binaire.<br><b>8.</b> Quel est le rôle principal d'un filtre / kernel dans un CNN ?<br><b>9.</b> Pourquoi utilise-t-on plusieurs couches de convolution dans un CNN ?<br><b>10.</b> Qu'est-ce que c'est qu'une feature map ?<br><b>11.</b> Quand est-ce qu'on a besoin de la data augmentation ?</p>''')}
{METHODE(["<b>1-2</b> : formule y = f(w·x + b) ; pour la dense, ajoute le calcul du nombre de paramètres (B1, B6).",
 "<b>3</b> : quoi (désactiver au hasard), quand (entraînement seulement), pourquoi (overfitting) (B2).",
 "<b>4</b> : donne une forme avant / après (ex. 7 × 7 × 64 → ?) (B3).",
 "<b>5</b> : définis aussi batch et itération ; calcule 60 000 ÷ 128 (B2, B6).",
 "<b>6</b> : un framework Google, un framework Meta : créateur + une particularité chacun (B5).",
 "<b>7</b> : nom + formule + activation de sortie associée (B7 ex. 2).",
 "<b>8-10</b> : filtre → motif local ; empiler → hiérarchie ; feature map → « où » le motif apparaît (B3).",
 "<b>11</b> : 4 situations : peu de données, classes déséquilibrées, overfitting, robustesse (B2)."])}
{REFS(("Y1", "corrigé 1-6"), ("Y2", "corrigé 7-11"))}
""")

add("YS2", Y, "Sujet — DS S1 2026-27, partie 2 (questions 12-20)", f"""
{SUJET("Devoirs surveillés 2026-2027 · Deep Learning · Partie 2", '''
<p><b>Partie 2 : Questions d'analyse de code</b></p>
<p><b>12.</b> Pourquoi utilise-t-on un constructeur de modèle séquentiel ? <span style="font-family:Consolas,monospace">model = Sequential()</span><br>
<b>13.</b> Expliquer chaque paramètre de la fonction de préparation et augmentation des données <span style="font-family:Consolas,monospace">ImageDataGenerator</span>.<br>
<b>14.</b> Que signifie cette instruction ? <span style="font-family:Consolas,monospace">Conv2D(32, (3, 3), activation="relu")</span><br>
<b>15.</b> Que signifie : <span style="font-family:Consolas,monospace">input_shape=(IMG_SIZE, IMG_SIZE, 3)</span> ?<br>
<b>16.</b> Pourquoi le deuxième Conv2D utilise-t-il 64 filtres alors que le premier en utilise 32 ?<br>
<b>17.</b> Pourquoi la dernière couche contient-elle : <span style="font-family:Consolas,monospace">Dense(4, activation="softmax")</span> ?<br>
<b>18.</b> Remettez les opérations suivantes dans l'ordre logique lors de la prédiction d'une nouvelle image :<br>
<span style="font-family:Consolas,monospace;display:block;padding-left:4mm">a. model.predict(img)<br>b. cv2.imread(image_path)<br>c. img / 255.0<br>d. cv2.resize(...)<br>e. np.reshape(...)</span>
<b>19.</b> Quelle fonction de perte est utilisée dans ce code ? Pourquoi cette fonction de perte est-elle cohérente avec la sortie <span style="font-family:Consolas,monospace">Dense(4, softmax)</span> ?<br>
<b>20.</b> Après la fin de l'apprentissage, expliquer la forme de sauvegarde du modèle.</p>
<p style="text-align:right"><b>Bon courage</b></p>''')}
{METHODE(["<b>12</b> : « pile linéaire » ; cite l'alternative (API fonctionnelle) pour montrer que tu sais quand Sequential ne suffit pas.",
 "<b>13</b> : un tableau paramètre / rôle ; sépare <b>normalisation</b> (rescale), <b>augmentation</b> (rotation, zoom…) et <b>découpage</b> (validation_split) (Y3).",
 "<b>14</b> : 32 = ? (3, 3) = ? relu = ? Ajoute le nombre de paramètres et la taille de sortie (B6).",
 "<b>15</b> : 3 dimensions = hauteur, largeur, ? Le batch n'y est pas. <b>16</b> : lien avec le pooling et la complexité des motifs.",
 "<b>17 et 19</b> : nombre de classes, somme des probabilités, one-hot ; donne un petit exemple chiffré (B7).",
 "<b>18</b> : on ne peut pas redimensionner avant d'avoir lu, ni prédire avant d'avoir la forme (1, H, W, 3).",
 "<b>20</b> : qu'est-ce qui est stocké dans le fichier ? Comment le recharger ? Comparer avec save_weights / state_dict."])}
{REFS(("Y3", "corrigé 12-16"), ("Y4", "corrigé 17-20"))}
""")

add("Y1", Y, "Partie 1 — questions 1 à 6", f"""
<p class="sm muted">Devoir surveillé, 1er semestre 2026-27, Deep Learning, SDDI 5, 2 h, documents autorisés. Corrigé rédigé (non officiel).</p>
{Q(1, "Qu'est-ce qu'un perceptron ?")}{AN("Le neurone artificiel le plus simple (Rosenblatt, 1958) : un classifieur linéaire binaire.", ["Somme pondérée des entrées + biais, puis fonction seuil : y = 1 si w·x + b &gt; 0, sinon 0 ; poids ajustés selon l'erreur.", "Limite : il ne sépare que des classes linéairement séparables (pas XOR) → d'où le MLP."])}
{Q(2, "Qu'est-ce qu'une couche entièrement connectée (dense) ?")}{AN("Couche où chaque neurone est relié à toutes les sorties de la couche précédente.", ["Chacun calcule f(W·x + b) ; elle combine les caractéristiques pour décider.", "Paramètres = entrées × neurones + neurones (biais). Ex. Dense(128) sur 3 136 entrées : 401 536 paramètres."])}
{Q(3, "Qu'est-ce que le Dropout et à quoi sert-il ?")}{AN("Régularisation qui désactive au hasard une fraction des neurones pendant l'entraînement → réduit le surapprentissage.", ["À chaque itération, une fraction p des neurones (ex. 0,5) est désactivée : le réseau ne peut pas compter sur quelques neurones, il apprend des caractéristiques plus robustes.", "En prédiction, tous les neurones sont actifs."])}
{Q(4, "Rôle de la couche Flatten")}{A("<b>Elle aplatit les cartes 3D en un vecteur 1D pour les couches denses.</b> Cartes de caractéristiques (hauteur × largeur × canaux) issues des convolutions, sans paramètre. Ex. 7 × 7 × 64 → 3 136 valeurs.")}
{Q(5, "Qu'est-ce qu'une époque (epoch) ?")}{A("<b>Un passage complet de toutes les données d'entraînement dans le réseau</b> (propagation + mise à jour). Avec 60 000 images et un batch (lot) de 128, une époque = 468 itérations. Trop peu d'époques → sous-apprentissage ; trop → surapprentissage.")}
{Q(6, "Deux frameworks de deep learning et leur particularité")}{AN("TensorFlow / Keras (Google) et PyTorch (Meta).", ["<b>TensorFlow / Keras</b> : API haut niveau simple (Sequential, compile, fit), très bon déploiement en production et sur mobile (TF Lite).", "<b>PyTorch</b> : graphe dynamique, code très « Python », facile à déboguer, dominant en recherche (utilisé pour le DCGAN)."])}
""")

add("Y2", Y, "Partie 1 — questions 7 à 11", f"""
{Q(7, "Une fonction de perte pour la classification binaire")}{AN("Binary cross-entropy (entropie croisée binaire), avec une sortie sigmoïde.", ["L = −[ y·log(ŷ) + (1 − y)·log(1 − ŷ) ], ŷ ∈ ]0, 1[ ; elle pénalise fortement une prédiction confiante et fausse.", "Keras : <i>loss='binary_crossentropy'</i> ; PyTorch : BCELoss / BCEWithLogitsLoss."])}
{Q(8, "Rôle principal d'un filtre / kernel dans un CNN")}{AN("Détecter un motif local (bord, coin, texture) partout dans l'image.", ["Petite matrice de <b>poids appris</b> (ex. 3 × 3) qui glisse sur l'image et calcule un produit de convolution.", "Chaque filtre produit une feature map ; ses poids sont partagés sur toute l'image (peu de paramètres)."])}
{Q(9, "Pourquoi plusieurs couches de convolution ?")}{AN("Pour apprendre une hiérarchie de caractéristiques, des plus simples aux plus complexes.", ["1re couche = bords et couleurs ; couches suivantes = textures et formes ; dernières = parties d'objets et objets.", "Chaque couche voit une zone plus grande de l'image (champ récepteur croissant) et combine les motifs précédents."])}
{Q(10, "Qu'est-ce qu'une feature map ?")}{A("<b>La carte de sortie d'un filtre</b> après convolution (et activation) : une matrice dont chaque valeur indique l'intensité du motif détecté à cet endroit de l'image. Une couche de 32 filtres produit 32 feature maps empilées (profondeur 32).")}
{Q(11, "Quand a-t-on besoin de la data augmentation ?")}{AN("Données petites ou déséquilibrées, surapprentissage, ou besoin de robustesse.", ["Jeu de données <b>petit</b> ou <b>déséquilibré</b> (peu d'exemples d'une classe).", "Le modèle <b>surapprend</b> (très bon en train, mauvais en validation).", "Le rendre <b>robuste</b> aux variations réelles (rotation, zoom, éclairage, position).", "On crée de nouvelles images par transformations, uniquement sur l'entraînement."])}
""")

add("Y3", Y, "Partie 2 — questions 12 à 16 (analyse de code Keras)", f"""
{Q(12, "Pourquoi model = Sequential() ?")}{AN("Pour construire simplement un modèle en pile linéaire de couches.", ["Une entrée, une sortie ; chaque couche reçoit la sortie de la précédente ; on ajoute les couches dans l'ordre (model.add(...)).", "Manière la plus simple de construire un CNN classique ; pour plusieurs entrées / sorties ou des branches → API fonctionnelle."])}
{Q(13, "Chaque paramètre d'ImageDataGenerator (préparation et augmentation)")}
{T(["Paramètre", "Rôle"], [["<b>rescale=1./255</b>", "Normalise les pixels de [0, 255] vers [0, 1]"], ["<b>rotation_range=20</b>", "Rotation aléatoire jusqu'à ± 20°"],
 ["<b>width_shift_range / height_shift_range=0.2</b>", "Décalage horizontal / vertical jusqu'à 20 % de la taille"], ["<b>shear_range=0.2</b>", "Cisaillement (inclinaison)"], ["<b>zoom_range=0.2</b>", "Zoom aléatoire de ± 20 %"],
 ["<b>horizontal_flip=True</b>", "Retournement miroir gauche-droite"], ["<b>fill_mode='nearest'</b>", "Remplit les pixels vides créés par les transformations avec le pixel voisin"],
 ["<b>validation_split=0.2</b>", "Réserve 20 % des images pour la validation"],
 ["flow_from_directory(<b>target_size</b>, <b>batch_size</b>, <b>class_mode='categorical'</b>, <b>subset</b>)", "Lit les images par dossier (1 dossier = 1 classe), les redimensionne, crée les lots, labels one-hot, partie training / validation"]], [44, 56], cls="t ct")}
<p class="sm">Les images sont transformées <b>à la volée</b> à chaque époque (pas stockées). Seul <i>rescale</i> s'applique aussi à la validation.</p>
{Q(14, "Que signifie Conv2D(32, (3, 3), activation='relu') ?")}{A("<b>Convolution 2D avec 32 filtres 3 × 3, suivie de ReLU</b> → 32 feature maps. Sur une entrée RGB : (3 × 3 × 3 + 1) × 32 = <b>896 paramètres</b> ; sans padding (bordure), la taille passe de 128 à 126.")}
{Q(15, "Que signifie input_shape=(IMG_SIZE, IMG_SIZE, 3) ?")}{A("<b>Forme d'une image d'entrée : hauteur × largeur × 3 canaux (RGB).</b> IMG_SIZE × IMG_SIZE × 3 ; le batch n'y figure pas. Toutes les images doivent être redimensionnées à cette taille (target_size, cv2.resize).")}
{Q(16, "Pourquoi le 2e Conv2D a-t-il 64 filtres et le premier 32 ?")}{AN("Les couches profondes détectent des motifs plus complexes et plus nombreux.", ["Ce sont des combinaisons des bords de la 1re couche.", "Le pooling divise la taille spatiale par 2 → on <b>double le nombre de filtres</b> pour garder la capacité de représentation sans exploser le calcul (convention 32 → 64 → 128)."])}
""")

add("Y4", Y, "Partie 2 — questions 17 à 20", f"""
{Q(17, "Pourquoi la dernière couche est-elle Dense(4, activation='softmax') ?")}{A("<b>4 classes → 4 neurones (un par classe) ; softmax donne 4 probabilités de somme 1.</b> La classe prédite est celle de plus grande probabilité (np.argmax). Ex. [0,05 ; 0,85 ; 0,07 ; 0,03] → classe 1.")}
{Q(18, "Ordre logique des opérations pour prédire une nouvelle image")}
<p class="sm"><b>Réponse : b → d → c → e → a</b></p>
<div class="calc">b. cv2.imread(image_path)   → lire l'image (BGR ; convertir en RGB si le modèle a appris en RGB)<br>d. cv2.resize(...)         → taille d'entraînement (IMG_SIZE × IMG_SIZE)<br>c. img / 255.0             → même normalisation qu'à l'entraînement<br>e. np.reshape(...)         → ajouter la dimension du lot : (1, IMG_SIZE, IMG_SIZE, 3)<br>a. model.predict(img)      → probabilités des 4 classes, puis np.argmax</div>
{Q(19, "Quelle fonction de perte et pourquoi est-elle cohérente avec Dense(4, softmax) ?")}{AN("categorical_crossentropy : elle compare deux distributions de probabilités, exactement ce que donne softmax.", ["L = −Σ y<sub>k</sub> · log(ŷ<sub>k</sub>), avec des étiquettes <b>one-hot</b> (vecteur de 0 avec un seul 1 ; class_mode='categorical').", "Elle compare la vraie distribution (one-hot) à celle du softmax : il faut des sorties positives de somme 1.", "Étiquettes entières 0-3 → <i>sparse_categorical_crossentropy</i>."])}
{Q(20, "Après l'apprentissage, la forme de sauvegarde du modèle")}{AN("model.save('modele.keras') (format natif recommandé) ou model.save('modele.h5') (HDF5) : un seul fichier, rechargé par load_model().", ["Contient l'<b>architecture</b>, les <b>poids</b> appris, la <b>configuration de compilation</b> (perte, optimiseur) et l'<b>état de l'optimiseur</b>.", "Après <b>load_model()</b> : prédire ou reprendre l'entraînement.", "Variantes : <i>save_weights()</i> (poids seuls, il faut recréer l'architecture) ; ModelCheckpoint pour garder le meilleur modèle pendant l'entraînement."])}
{KEY("Dans le TP PyTorch, l'équivalent est torch.save(model.state_dict(), 'g.pth') : poids seuls, on recrée la classe avant load_state_dict.")}
""")

# ------------------------------------------------------------------ index
DOC.index = [
    ("Activation (ReLU, softmax…)", "B1"), ("Adam", "B2 E2"), ("Anchor box / anchor-free", "D6 D3"), ("AP / mAP", "D5"), ("Augmentation de données", "B2 Y2 Y3"),
    ("Backbone · neck · head", "D2"), ("BatchNorm", "B2 E3 F2"), ("BCEWithLogitsLoss", "F2 F4"), ("Bounding box (formules)", "D3"), ("Classification vs détection", "C1"),
    ("CNN", "B3 X1"), ("Colab", "B5"), ("ConvTranspose2d", "F2 F4"), ("Conv2D(32, (3,3))", "Y3"), ("DCGAN", "E3 F1-F5"),
    ("Deepfake", "E5"), ("detach()", "F3 F5"), ("Dropout", "B2 Y1"), ("Époque (epoch)", "B2 Y1"), ("Examen 2025-26 (CNN, LSTM)", "X1 X2"),
    ("DS 2026-27 (Keras)", "Y1-Y4"), ("Feature map · filtre", "B3 Y2"), ("Flatten", "B3 Y1"), ("Frameworks", "B5 Y1"), ("GAN (définition)", "E1 E2"),
    ("GAN vs DCGAN", "E3"), ("ImageDataGenerator", "Y3"), ("IoU", "D4"), ("LSTM (portes)", "B4 X2"), ("MediaPipe / OpenCV", "D8"),
    ("Métriques régression", "B4 X2"), ("Mode collapse", "E4 F5"), ("NMS", "D4"), ("One-stage / two-stage", "C1"), ("Perceptron", "B1 Y1"),
    ("Personnaliser YOLO", "D7"), ("Pourquoi pas détecté", "D6"), ("Précision / rappel", "D5"), ("Sauvegarde du modèle", "Y4 F3"), ("Sequential", "Y3"),
    ("Softmax + categorical CE", "Y4"), ("Source d'entraînement YOLO", "D2"), ("TP DCGAN (code)", "F1-F5"), ("TP YOLO (code)", "G1-G3 G2B"), ("Vecteur latent", "E2 F4"),
    ("YAML (dataset)", "G2 D7"), ("YOLO (définition)", "D1"), ("YOLO (fonctionnement)", "D2"),
    ("Résumés de partie (x0)", "A0 B0 C0 D0 E0 F0 G0 X0 Y0"), ("Sujets sans réponse (xS)", "BS1-2 DS1 ES1 FS1-2 GS1 XS1 YS1-2"),
    ("Taille de sortie conv / pooling", "B6 B6B E6"), ("Paramètres (conv, dense)", "B6 B6B E6"),
    ("Paramètres LSTM", "B7B B7"), ("Sigmoïde, softmax, pertes, MAE (calculs)", "B7 B7B E6"),
    ("IoU (calcul)", "D9 D4"), ("Format YOLO ↔ pixels (calcul)", "D9 G2 G2B"), ("Tenseur de sortie S×S×(B×5+C)", "D9B D9 D0"), ("NMS (exercice)", "D10"),
    ("F1 · précision · rappel (calcul)", "D10"), ("ConvTranspose (taille)", "E6 F2"), ("Itérations par époque", "B6 B6B B2"),
    ("Sujet examen 2025-26", "XS1"), ("Sujet DS 2026-27", "YS1 YS2"), ("Sujets TP (DCGAN, YOLO)", "FS1 FS2 GS1"),
]

# ---- ordre d'impression : chaque sujet est suivi directement de son corrigé
DOC.arrange("B5", "BS1", "B6", "B6B", "BS2", "B7", "B7B")
DOC.arrange("D8", "DS1", "D9", "D9B", "D10")
DOC.arrange("E5", "ES1", "E6")
DOC.arrange("F3", "FS1", "F4", "FS2", "F5")
DOC.arrange("G3", "GS1")
DOC.arrange("YS1", "Y1", "Y2", "YS2", "Y3", "Y4")
