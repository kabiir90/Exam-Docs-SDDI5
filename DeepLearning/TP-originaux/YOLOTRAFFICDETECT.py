
import ultralytics
print(ultralytics.__version__)
from ultralytics import YOLO
#Definir le chemin du fichier YAML
import os

os.makedirs('/content/drive/MyDrive/Object-Detection-YOLO', exist_ok=True)
#Créer le fichier YAML
yaml_content = """
path: /content/drive/MyDrive/MyDataset

train: images/train
val: images/val
test: images/test

nc: 2

names:
  0: Clean
  1: Dusty
"""

yaml_path = '/content/drive/MyDrive/Object-Detection-YOLO/Car-Damage.yaml'

with open(yaml_path, 'w') as file:
    file.write(yaml_content)
#Vérifier le contenu du fichier YAML
with open(yaml_path, 'r') as file:
    print(file.read())
import os

os.makedirs('/content/drive/MyDrive/Object-Detection-YOLO', exist_ok=True)
import yaml

yaml_path = "/content/drive/MyDrive/Object-Detection-YOLO/Datasets-Yolo-Atelier/Trafic-Yolo.yaml"

with open(yaml_path, "r") as f:
    data = yaml.safe_load(f)

class_names = data["names"]

print("Nombre de classes :", len(class_names))
print("Identifiants :", list(range(len(class_names))))
print("Noms des classes :", class_names)
"""
print("Nombre de classes :", len(names))
print("Identifiants :", list(names.keys()))

"""
print("Identifiants :", list(range(len(class_names))))
print("Nombre de classes :", len(class_names))

#print("Identifiants :", list(class_names.keys()))

#Visualiser plusieurs images+annotations
import os
import cv2
import glob
import random
import matplotlib.pyplot as plt

# Chemins du dataset
image_dir = "/content/drive/MyDrive/Object-Detection-YOLO/Datasets-Yolo-Atelier/Trafic-Dataset-Atelier-Test-1/train/images"
label_dir = "/content/drive/MyDrive/Object-Detection-YOLO/Datasets-Yolo-Atelier/Trafic-Dataset-Atelier-Test-1/train/labels"

# Noms des classes : à adapter à ton dataset
class_names = {
    0:'ambulance',
    1:'army vehicle',
    2:'auto rickshaw',
    3:'bicycle',
    4:'bus',
    5:'car',
    6:'garbagevan',
    7:'human hauler',
    8:'minibus',
    9:'minivan',
    10:'motorbike',
    11:'pickup',
    12:'policecar',
    13:'rickshaw',
    14:'scooter',
    15:'suv',
    16:'taxi',
    17:'three wheelers -CNG-',
    18:'truck',
    19:'van',
    20:'wheelbarrow'
}

"""
class_names = {
    0: "class_0",
    1: "class_1",
    2: "class_2",
    3: "class_3"
    }
"""


# Nombre d'images à afficher
num_images = 12

# Récupérer les images
image_files = glob.glob(os.path.join(image_dir, "*"))

# Sélectionner aléatoirement les images
selected_images = random.sample(
    image_files,
    min(num_images, len(image_files))
)

# Créer une grille de visualisation
fig, axes = plt.subplots(3, 4, figsize=(20, 12))
axes = axes.flatten()

for i, image_path in enumerate(selected_images):

    # Charger l'image
    image = cv2.imread(image_path)
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    height, width, _ = image.shape

    # Trouver le fichier annotation
    filename = os.path.splitext(os.path.basename(image_path))[0]
    label_path = os.path.join(label_dir, filename + ".txt")

    # Lire les annotations
    if os.path.exists(label_path):

        with open(label_path, "r") as f:

            for line in f:

                values = line.strip().split()

                if len(values) != 5:
                    continue

                class_id = int(values[0])
                x_center, y_center, box_width, box_height = map(
                    float, values[1:]
                )

                # Convertir les coordonnées normalisées
                x_center *= width
                y_center *= height
                box_width *= width
                box_height *= height

                x1 = int(x_center - box_width / 2)
                y1 = int(y_center - box_height / 2)
                x2 = int(x_center + box_width / 2)
                y2 = int(y_center + box_height / 2)

                # Dessiner la Bounding Box
                cv2.rectangle(
                    image,
                    (x1, y1),
                    (x2, y2),
                    (0, 255, 0),
                    2
                )

                # Ajouter le nom de la classe
                class_name = class_names.get(class_id, str(class_id))

                cv2.putText(
                    image,
                    class_name,
                    (x1, max(y1 - 10, 15)),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (0, 255, 0),
                    2
                )

    # Afficher l'image
    axes[i].imshow(image)
    axes[i].set_title(os.path.basename(image_path), fontsize=9)
    axes[i].axis("off")

# Masquer les cases inutilisées
for j in range(i + 1, len(axes)):
    axes[j].axis("off")

plt.tight_layout()
plt.show()
#Entrainement


model = YOLO("yolo26n.pt")

results = model.train(
    data="/content/drive/MyDrive/Object-Detection-YOLO/Datasets-Yolo-Atelier/Trafic-Yolo.yaml",
    epochs=10,
    imgsz=640,
    batch=16
)

#Faire des prédictions avec le modèle obtenu


model = YOLO(
    "/content/drive/MyDrive/Object-Detection-YOLO/runs-Trafic-Test1/detect/train/weights/best.pt"
)

results = model.predict(
    source="/content/drive/MyDrive/Object-Detection-YOLO/Datasets-Yolo-Atelier/Images-Pour-Prediction/Dipto_-109_jpg.rf.e2a6e8c452ee7f7d0413265a36f0c516.jpg",
    conf=0.25,
    imgsz=640,
    save=True
)

#Visualiser le résultat de la détection

"""from IPython.display import display
from PIL import Image

result_path = results[0].save_dir

display(Image.open(results[0].path))
"""

#2eme methode
from IPython.display import display
from PIL import Image
display(
    Image.fromarray(results[0].plot()[:, :, ::-1])
)
#Affichages des résultats sous forme TENSOR
"""from ultralytics import YOLO

model = YOLO("best.pt")

results = model.predict("image.jpg")
"""
for result in results:
    for box in result.boxes:
        print("Bounding Box:", box.xywh)
        print("Confidence:", box.conf)
        print("Class:", box.cls)
#Affichages des résultats sous forme TENSOR pour une seule image
from ultralytics import YOLO

# Charger le modèle
model = YOLO("/content/drive/MyDrive/Object-Detection-YOLO/runs-Trafic-Test1/detect/train/weights/best.pt")

# Effectuer la prédiction sur une seule image
results = model.predict(source="/content/drive/MyDrive/Object-Detection-YOLO/Datasets-Yolo-Atelier/Images-Pour-Prediction/Dipto_-109_jpg.rf.e2a6e8c452ee7f7d0413265a36f0c516.jpg", conf=0.25)

# Afficher les résultats
for box in results[0].boxes:
    print("Bounding Box (x, y, w, h):", box.xywh[0].tolist())
    print("Confidence:", float(box.conf[0]))
    print("Class ID:", int(box.cls[0]))
    print("-------------------------")

# Afficher l'image avec les bounding boxes
results[0].show()
#Visualiser une image avec son annotation

import cv2
import matplotlib.pyplot as plt
import random
import glob

# Récupérer les images
image_files = glob.glob(os.path.join(image_dir, "*.*"))

# Sélectionner 6 images aléatoires
selected_images = random.sample(
    image_files,
    min(6, len(image_files))
)

# Visualisation
plt.figure(figsize=(15, 12))

for i, image_path in enumerate(selected_images):

    # Charger l'image
    image = cv2.imread(image_path)
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    height, width, _ = image.shape

    # Trouver le fichier annotation correspondant
    filename = os.path.splitext(os.path.basename(image_path))[0]
    label_path = os.path.join(label_dir, filename + ".txt")

    # Lire les annotations
    if os.path.exists(label_path):

        with open(label_path, "r") as f:

            for line in f:

                values = line.strip().split()

                if len(values) != 5:
                    continue

                class_id = int(values[0])
                x_center, y_center, box_width, box_height = map(float, values[1:])

                # Conversion des coordonnées normalisées
                x_center *= width
                y_center *= height
                box_width *= width
                box_height *= height

                x1 = int(x_center - box_width / 2)
                y1 = int(y_center - box_height / 2)
                x2 = int(x_center + box_width / 2)
                y2 = int(y_center + box_height / 2)

                # Dessiner la Bounding Box
                cv2.rectangle(
                    image,
                    (x1, y1),
                    (x2, y2),
                    (0, 255, 0),
                    2
                )

                # Nom de la classe
                class_name = class_names.get(class_id, str(class_id))

                cv2.putText(
                    image,
                    class_name,
                    (x1, max(y1 - 10, 15)),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (0, 255, 0),
                    2
                )

    plt.subplot(2, 3, i + 1)
    plt.imshow(image)
    plt.title(os.path.basename(image_path))
    plt.axis("off")

plt.tight_layout()
plt.show()
import os
import glob

image_files = glob.glob(os.path.join(image_dir, "*"))

print("Nombre d'images :", len(image_files))
print("Nombre de fichiers .txt :", len(glob.glob(os.path.join(label_dir, "*.txt"))))

for image_path in image_files[:5]:
    filename = os.path.splitext(os.path.basename(image_path))[0]
    label_path = os.path.join(label_dir, filename + ".txt")

    print("\nImage :", os.path.basename(image_path))
    print("Annotation :", label_path)
    print("Fichier trouvé :", os.path.exists(label_path))

    if os.path.exists(label_path):
        with open(label_path, "r") as f:
            print("Contenu :", f.read()[:300])
import os
print(os.path.dirname(ultralytics.__file__))
from ultralytics import YOLO

model = YOLO("yolo26m.pt")

results = model.train(
    data="/content/drive/MyDrive/Object-Detection-YOLO/Car-Damage.yaml",
    epochs=5,
    imgsz=640,
    batch=16,
    project="/content/drive/MyDrive/Object-Detection-YOLO",
    name="Results-YOLO26-Test1"
)
#Examiner les poids du modèle
#from ultralytics import YOLO

model = YOLO(
    "/content/drive/MyDrive/Object-Detection-YOLO/Poids-YOLO26/yolo26n.pt"
)

print(model.info())
#Faire des prédictions avec le modèle obtenu


model = YOLO(
    "/content/drive/MyDrive/Object-Detection-YOLO/Results-YOLO26-Test1-3/weights/best.pt"
)

results = model.predict(
    source="/content/drive/MyDrive/Object-Detection-YOLO/003689_jpg.rf.96130c4cecb8b237636f25b83793ff5d.jpg",
    conf=0.25,
    imgsz=640,
    save=True
)
#Visualiser le résultat de la détection

"""from IPython.display import display
from PIL import Image

result_path = results[0].save_dir

display(Image.open(results[0].path))
"""

#2eme methode
from IPython.display import display
from PIL import Image
display(
    Image.fromarray(results[0].plot()[:, :, ::-1])
)
#Afficher les résultats numériques
for box in results[0].boxes:
    class_id = int(box.cls[0])
    confidence = float(box.conf[0])

    class_name = model.names[class_id]

    print(f"Classe : {class_name}")
    print(f"Confidence : {confidence:.3f}")
    print("--------------------")
print(results[0].boxes)
print("Nombre de détections :", len(results[0].boxes))
