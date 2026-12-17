# -*- coding: utf-8 -*-
# =============================================================================
# TP YOLO — détection de véhicules (trafic) avec Ultralytics  (version corrigée et commentée)
# Environnement : Google Colab (GPU) + Google Drive
#
# Corrections apportées au fichier d'origine :
#   1. Ajout de l'installation d'Ultralytics et du montage de Google Drive (absents :
#      tous les chemins /content/drive/... échouaient sans montage).
#   2. Tous les chemins regroupés dans une seule cellule de configuration.
#   3. Lecture du YAML : les noms de classes peuvent être une liste OU un dictionnaire
#      → fonction qui gère les deux (l'ancien code mélangeait les deux cas).
#   4. Le code de dessin des boîtes était copié 2 fois → une seule fonction
#      draw_yolo_labels() réutilisée.
#   5. Entraînement : project / name / exist_ok fixés, et best.pt est relu au BON
#      endroit (l'ancien code entraînait dans runs/detect/train mais prédisait avec
#      .../runs-Trafic-Test1/... et .../Results-YOLO26-Test1-3/... : chemins faux).
#   6. Ajout de l'évaluation (model.val → mAP50, mAP50-95) et d'un affichage clair
#      des boîtes (xyxy, xywh, confiance, classe).
#   7. Les morceaux de code mis en commentaire par des triples guillemets ont été
#      supprimés ; le 2e dataset (Car-Damage) est gardé comme exemple optionnel.
# =============================================================================

# %% 0. Installation et Google Drive (cellule Colab)
# !pip install -q ultralytics          # ← à exécuter dans Colab (commande shell avec « ! »)
from google.colab import drive          # module propre à Colab
drive.mount("/content/drive")           # rend Mon Drive accessible sous /content/drive/MyDrive

import os                               # chemins et dossiers
import glob                             # liste de fichiers par motif (*.jpg)
import random                           # tirage aléatoire d'images
import cv2                              # OpenCV : lecture d'images, dessin de rectangles et texte
import yaml                             # lecture du fichier de configuration du dataset
import matplotlib.pyplot as plt         # affichage
from PIL import Image                   # conversion tableau → image affichable
from IPython.display import display     # affichage d'une image dans le notebook

import ultralytics
from ultralytics import YOLO            # classe principale : charger, entraîner, prédire
print("Ultralytics", ultralytics.__version__)

# %% 1. Configuration : TOUS les chemins ici
BASE = "/content/drive/MyDrive/Object-Detection-YOLO"           # dossier du projet sur Drive
DATA_DIR = f"{BASE}/Datasets-Yolo-Atelier"                      # datasets de l'atelier
DATA_YAML = f"{DATA_DIR}/Trafic-Yolo.yaml"                      # description du dataset trafic
IMAGE_DIR = f"{DATA_DIR}/Trafic-Dataset-Atelier-Test-1/train/images"  # images d'entraînement
LABEL_DIR = f"{DATA_DIR}/Trafic-Dataset-Atelier-Test-1/train/labels"  # annotations .txt (même nom que l'image)
PREDICT_IMAGE = f"{DATA_DIR}/Images-Pour-Prediction/Dipto_-109_jpg.rf.e2a6e8c452ee7f7d0413265a36f0c516.jpg"
PROJECT = f"{BASE}/runs-Trafic"                                 # où YOLO écrit ses résultats
RUN_NAME = "yolo26n-trafic"                                     # nom de cette expérience
os.makedirs(BASE, exist_ok=True)

# %% 2. (Exemple) Créer le fichier YAML d'un dataset personnalisé
# Le YAML dit à YOLO où sont les images et quelles sont les classes.
yaml_example = """
path: /content/drive/MyDrive/MyDataset   # racine du dataset
train: images/train                       # images d'entraînement (relatif à path)
val: images/val                           # images de validation
test: images/test                         # images de test (optionnel)
nc: 2                                     # nombre de classes
names:                                    # identifiant → nom (l'ID est le 1er nombre de chaque ligne .txt)
  0: Clean
  1: Dusty
"""
with open(f"{BASE}/Car-Damage.yaml", "w") as file:   # écrit le fichier sur le Drive
    file.write(yaml_example)

# %% 3. Lire les classes du dataset trafic depuis son YAML
with open(DATA_YAML, "r") as f:
    data = yaml.safe_load(f)                          # YAML → dictionnaire Python

names = data["names"]                                 # liste ['ambulance', …] OU dict {0: 'ambulance', …}
class_names = dict(enumerate(names)) if isinstance(names, list) else {int(k): v for k, v in names.items()}
print("Nombre de classes :", len(class_names))        # 21 pour ce dataset
print("Identifiants :", list(class_names.keys()))     # 0 … 20
print("Noms des classes :", list(class_names.values()))

# %% 4. Vérifier que chaque image a son annotation
image_files = sorted(glob.glob(os.path.join(IMAGE_DIR, "*.*")))
print("Nombre d'images :", len(image_files))
print("Nombre de fichiers .txt :", len(glob.glob(os.path.join(LABEL_DIR, "*.txt"))))
for image_path in image_files[:5]:                    # inspecte les 5 premières
    stem = os.path.splitext(os.path.basename(image_path))[0]   # nom sans extension
    label_path = os.path.join(LABEL_DIR, stem + ".txt")
    print("\nImage :", os.path.basename(image_path), "| annotation trouvée :", os.path.exists(label_path))
    if os.path.exists(label_path):
        with open(label_path) as f:
            print(f.read()[:300])                     # « classe xc yc w h » par objet, valeurs dans [0, 1]

# %% 5. Visualiser des images avec leurs boîtes (vérité terrain)
def draw_yolo_labels(image_path, label_dir, class_names):
    """Lit l'image + son fichier YOLO et dessine chaque boîte. Retourne l'image RGB."""
    image = cv2.imread(image_path)                    # OpenCV lit en BGR
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)    # BGR → RGB pour Matplotlib
    height, width, _ = image.shape                    # tailles en pixels (H, W, canaux)
    stem = os.path.splitext(os.path.basename(image_path))[0]
    label_path = os.path.join(label_dir, stem + ".txt")
    if not os.path.exists(label_path):                # image sans objet annoté
        return image
    with open(label_path) as f:
        for line in f:
            values = line.strip().split()             # « 5 0.45 0.52 0.30 0.20 »
            if len(values) != 5:                      # ignore lignes vides / polygones de segmentation
                continue
            class_id = int(values[0])
            xc, yc, bw, bh = map(float, values[1:])   # coordonnées NORMALISÉES (0 à 1)
            xc, bw = xc * width, bw * width           # → pixels (axe x vers la droite)
            yc, bh = yc * height, bh * height         # → pixels (axe y vers le BAS, origine en haut à gauche)
            x1, y1 = int(xc - bw / 2), int(yc - bh / 2)   # coin haut-gauche : xmin, ymin
            x2, y2 = int(xc + bw / 2), int(yc + bh / 2)   # coin bas-droit   : xmax, ymax
            cv2.rectangle(image, (x1, y1), (x2, y2), (0, 255, 0), 2)        # cadre vert, épaisseur 2
            cv2.putText(image, class_names.get(class_id, str(class_id)),     # nom de la classe
                        (x1, max(y1 - 10, 15)),                              # au-dessus de la boîte
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
    return image


selected = random.sample(image_files, min(12, len(image_files)))   # 12 images au hasard
fig, axes = plt.subplots(3, 4, figsize=(20, 12))                   # grille 3 × 4
axes = axes.flatten()                                              # tableau 2D → liste
for ax, image_path in zip(axes, selected):
    ax.imshow(draw_yolo_labels(image_path, LABEL_DIR, class_names))
    ax.set_title(os.path.basename(image_path), fontsize=9)
for ax in axes:
    ax.axis("off")                                                 # masque les axes (et cases vides)
plt.tight_layout()
plt.show()

# %% 6. Entraînement (transfert d'apprentissage depuis des poids pré-entraînés sur COCO)
model = YOLO("yolo26n.pt")            # n = nano (petit, rapide). Autres tailles : s, m, l, x
results = model.train(
    data=DATA_YAML,                   # fichier YAML du dataset
    epochs=10,                        # nombre de passages complets sur les images d'entraînement
    imgsz=640,                        # images redimensionnées en 640 × 640
    batch=16,                         # 16 images par mise à jour des poids
    project=PROJECT,                  # dossier des résultats
    name=RUN_NAME,                    # sous-dossier de l'expérience
    exist_ok=True)                    # réutilise le même dossier (pas de « …-2, -3 »)
BEST = f"{PROJECT}/{RUN_NAME}/weights/best.pt"    # meilleurs poids (meilleur mAP en validation)
print("Meilleurs poids :", BEST)

# %% 7. Évaluation sur la validation
model = YOLO(BEST)
metrics = model.val(data=DATA_YAML)               # précision, rappel, mAP par classe
print(f"mAP50 = {metrics.box.map50:.3f} | mAP50-95 = {metrics.box.map:.3f}")

# %% 8. Prédiction sur une nouvelle image
results = model.predict(source=PREDICT_IMAGE,     # image, dossier, vidéo ou webcam (0)
                        conf=0.25,                # ignore les détections de confiance < 0,25
                        imgsz=640,
                        save=True)                # enregistre l'image annotée dans runs/…
display(Image.fromarray(results[0].plot()[:, :, ::-1]))   # plot() renvoie du BGR → [:, :, ::-1] = RGB

# %% 9. Résultats numériques (tenseurs)
result = results[0]                               # une image → un objet Results
print("Nombre de détections :", len(result.boxes))
for box in result.boxes:
    class_id = int(box.cls[0])                    # identifiant de classe prédit
    print(f"Classe : {model.names[class_id]} | confiance : {float(box.conf[0]):.3f}")
    print("  xyxy (xmin, ymin, xmax, ymax) :", [round(v, 1) for v in box.xyxy[0].tolist()])
    print("  xywh (xc, yc, w, h)           :", [round(v, 1) for v in box.xywh[0].tolist()])

# %% 10. Informations sur le modèle (couches, paramètres, GFLOPs)
model.info()

# %% 11. (Optionnel) 2e expérience : dataset Car-Damage avec un modèle moyen
# model_m = YOLO("yolo26m.pt")      # m = medium : plus précis, plus lent
# model_m.train(data=f"{BASE}/Car-Damage.yaml", epochs=5, imgsz=640, batch=16,
#               project=BASE, name="Results-YOLO26-Test1", exist_ok=True)
# best_m = YOLO(f"{BASE}/Results-YOLO26-Test1/weights/best.pt")
# res = best_m.predict(source=f"{BASE}/003689_jpg.rf.96130c4cecb8b237636f25b83793ff5d.jpg",
#                      conf=0.25, imgsz=640, save=True)
# display(Image.fromarray(res[0].plot()[:, :, ::-1]))
