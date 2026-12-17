# # TP Deep Learning — DCGAN sur Fashion-MNIST

#  **Framework :** PyTorch • **Environnement :** Google Colab

# ## Objectifs
# - Construire un générateur avec `ConvTranspose2d` et un discriminateur avec `Conv2d`.
# - Comprendre le rôle de `BatchNorm2d`, de `Tanh` et de la normalisation des images.
# - Entraîner un GAN avec deux optimiseurs et la perte `BCEWithLogitsLoss`.
# - Visualiser les images générées à différentes époques et les courbes de pertes.
# - Comparer trois variantes : DCGAN de référence, générateur sans BatchNorm et générateur `Upsample + Conv2d`.
# - Rédiger une conclusion fondée sur les résultats réellement observés.

# > **Important :** les cellules d'entraînement produisent les courbes et les images lorsque le notebook est exécuté. Les résultats ne sont pas préremplis, car ils dépendent du GPU, de l'initialisation et de la version des bibliothèques.

# ## 0. Préparation de Google Colab

# 1. Ouvrir [Google Colab](https://colab.research.google.com/).
# 2. Importer ce notebook.
# 3. Dans **Exécution → Modifier le type d'exécution**, choisir **T4 GPU** si disponible.
# 4. Exécuter les cellules dans l'ordre.

# Dataset : [Fashion-MNIST — dépôt officiel](https://github.com/zalandoresearch/fashion-mnist)  

import os
import time
import random

import numpy as np
import matplotlib.pyplot as plt

import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader
import torchvision
import torchvision.transforms as transforms
from torchvision.utils import make_grid

SEED = 42
random.seed(SEED)
np.random.seed(SEED)
torch.manual_seed(SEED)
if torch.cuda.is_available():
    torch.cuda.manual_seed_all(SEED)

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print("Périphérique :", device)
if torch.cuda.is_available():
    print("GPU :", torch.cuda.get_device_name(0))

# Pour des résultats reproductibles, cette option peut réduire les performances.
torch.backends.cudnn.deterministic = True
torch.backends.cudnn.benchmark = False

## 1. Hyperparamètres

# Le modèle de référence est entraîné pendant 15 époques. Les deux variantes comparatives 
# sont configurées par défaut à 8 époques afin de limiter le temps de calcul. Pour une comparaison scientifique 
# plus rigoureuse, mettre les trois valeurs à 15 ou davantage et conserver les mêmes conditions.

BATCH_SIZE = 128
LATENT_DIM = 100
LR = 0.0002
BETA1 = 0.5

EPOCHS_BASELINE = 15
EPOCHS_COMPARISON = 8

NUM_WORKERS = 2 if device.type == "cuda" else 0
PIN_MEMORY = (device.type == "cuda")

OUTPUT_DIR = "dcgan_fashionmnist_results"
os.makedirs(OUTPUT_DIR, exist_ok=True)

print("Dossier des résultats :", OUTPUT_DIR)

## 2. Chargement et exploration de Fashion-MNIST

# Fashion-MNIST contient 60 000 images d'entraînement et 10 000 images de test, en niveaux de gris, de taille 28 × 28 pixels. 
# Les étiquettes ne sont pas utilisées par ce GAN non conditionnel.
# La transformation normalise les pixels dans l'intervalle **[-1, 1]**. 
# Cette plage correspond à la sortie de la fonction `Tanh` du générateur.

transform = transforms.Compose([
    transforms.ToTensor(),
    transforms.Normalize((0.5,), (0.5,))
])

train_dataset = torchvision.datasets.FashionMNIST(
    root="./data",
    train=True,
    download=True,
    transform=transform
)

train_loader = DataLoader(
    train_dataset,
    batch_size=BATCH_SIZE,
    shuffle=True,
    drop_last=True,
    num_workers=NUM_WORKERS,
    pin_memory=PIN_MEMORY
)

class_names = [
    "T-shirt/top", "Trouser", "Pullover", "Dress", "Coat",
    "Sandal", "Shirt", "Sneaker", "Bag", "Ankle boot"
]

print("Images d'entraînement :", len(train_dataset))
print("Nombre de batches :", len(train_loader))

def show_image_grid(images, title, nrow=4, figsize=(7, 7)):
    images = images.detach().cpu()
    grid = make_grid(
        images,
        nrow=nrow,
        normalize=True,
        value_range=(-1, 1),
        padding=2
    )
    plt.figure(figsize=figsize)
    plt.imshow(grid.squeeze().permute(1, 2, 0), cmap="gray", vmin=0, vmax=1)
    plt.title(title)
    plt.axis("off")
    plt.show()

real_images, real_labels = next(iter(train_loader))
show_image_grid(real_images[:16], "Exemples réels de Fashion-MNIST")

### Remarques à tenir
# 1. Pourquoi mélanger les exemples avec `shuffle=True` ?
# 2. Pourquoi `drop_last=True` est-il pratique ici ?
# 3. Pourquoi les étiquettes ne sont-elles pas nécessaires pour ce GAN ?
# 4. Que se passerait-il si les vraies images étaient dans [0, 1] alors que la sortie du générateur est dans [-1, 1] ?

## 3. Architecture du générateur

# Le générateur reçoit un bruit latent de forme `(batch, 100, 1, 1)` et produit une image `(batch, 1, 28, 28)`.

# Dimensionnement :
# - `100 × 1 × 1` → `128 × 7 × 7` avec une convolution transposée.
# - `128 × 7 × 7` → `64 × 14 × 14`.
# - `64 × 14 × 14` → `1 × 28 × 28`.

# `ConvTranspose2d` apprend des filtres qui construisent progressivement les cartes de caractéristiques à résolution plus élevée. Ce n'est pas une inversion exacte de `Conv2d`.

class Generator(nn.Module):
    def __init__(self, latent_dim=100, use_batchnorm=True):
        super().__init__()
        layers = [
            nn.ConvTranspose2d(latent_dim, 128, 7, 1, 0, bias=not use_batchnorm)
        ]
        if use_batchnorm:
            layers.append(nn.BatchNorm2d(128))
        layers += [
            nn.ReLU(True),
            nn.ConvTranspose2d(128, 64, 4, 2, 1, bias=not use_batchnorm)
        ]
        if use_batchnorm:
            layers.append(nn.BatchNorm2d(64))
        layers += [
            nn.ReLU(True),
            nn.ConvTranspose2d(64, 1, 4, 2, 1),
            nn.Tanh()
        ]
        self.model = nn.Sequential(*layers)

    def forward(self, z):
        return self.model(z)


class GeneratorUpsample(nn.Module):
    """Variante : Upsample + Conv2d pour les deux étapes d'agrandissement."""
    def __init__(self, latent_dim=100):
        super().__init__()
        self.project = nn.Sequential(
            nn.ConvTranspose2d(latent_dim, 128, 7, 1, 0, bias=False),
            nn.BatchNorm2d(128),
            nn.ReLU(True)
        )
        self.upsample1 = nn.Sequential(
            nn.Upsample(scale_factor=2, mode="nearest"),
            nn.Conv2d(128, 64, 3, 1, 1, bias=False),
            nn.BatchNorm2d(64),
            nn.ReLU(True)
        )
        self.upsample2 = nn.Sequential(
            nn.Upsample(scale_factor=2, mode="nearest"),
            nn.Conv2d(64, 1, 3, 1, 1),
            nn.Tanh()
        )

    def forward(self, z):
        x = self.project(z)
        x = self.upsample1(x)
        return self.upsample2(x)

### Vérification des dimensions du générateur

# Redéfinition de la fonction show_image_grid pour corriger l'erreur de dimension Matplotlib (C, H, W) -> (H, W, C)
def show_image_grid_fixed(images, title, nrow=4, figsize=(7, 7)):
    images = images.detach().cpu()
    grid = make_grid(
        images,
        nrow=nrow,
        normalize=True,
        value_range=(-1, 1),
        padding=2
    )
    plt.figure(figsize=figsize)
    # permute(1, 2, 0) convertit (C, H, W) en (H, W, C) pour Matplotlib
    plt.imshow(grid.permute(1, 2, 0).numpy())
    plt.title(title)
    plt.axis("off")
    plt.show()

G_test = Generator(LATENT_DIM).to(device)
z_test = torch.randn(8, LATENT_DIM, 1, 1, device=device)
with torch.no_grad():
    generated_test = G_test(z_test)

print("Bruit latent :", tuple(z_test.shape))
print("Image générée :", tuple(generated_test.shape))
assert generated_test.shape == (8, 1, 28, 28)

# Utilisation de la fonction corrigée
show_image_grid_fixed(generated_test, "Sorties initiales du générateur (non entraîné)")
del G_test, z_test, generated_test

## 4. Architecture du discriminateur

# Le discriminateur reçoit une image 28 × 28 et produit un **logit** par image. 
# Il n'y a pas de `Sigmoid` final : `BCEWithLogitsLoss` combine la sigmoïde et la BCE de manière numériquement stable.
# La première couche du discriminateur ne contient pas de BatchNorm, conformément à la pratique DCGAN classique.

class Discriminator(nn.Module):
    def __init__(self):
        super().__init__()
        self.model = nn.Sequential(
            nn.Conv2d(1, 64, 4, 2, 1),
            nn.LeakyReLU(0.2, inplace=True),

            nn.Conv2d(64, 128, 4, 2, 1, bias=False),
            nn.BatchNorm2d(128),
            nn.LeakyReLU(0.2, inplace=True),

            nn.Conv2d(128, 1, 7, 1, 0)
        )

    def forward(self, image):
        return self.model(image).view(-1)


D_test = Discriminator().to(device)
with torch.no_grad():
    logits = D_test(torch.randn(8, 1, 28, 28, device=device))
print("Sortie du discriminateur :", tuple(logits.shape))
assert logits.shape == (8,)
del D_test, logits

## 5. Initialisation, perte et optimiseurs

# Initialisation classique de type DCGAN :
# - poids des convolutions : loi normale de moyenne 0 et écart-type 0,02 ;
# - poids de BatchNorm : loi normale de moyenne 1 et écart-type 0,02 ;
# - biais de BatchNorm : zéro.

# Le discriminateur apprend à associer 1 aux vraies images et 0 aux images générées. 
# Le générateur apprend à faire classer ses images comme réelles.

def weights_init(module):
    name = module.__class__.__name__
    if "Conv" in name:
        nn.init.normal_(module.weight.data, 0.0, 0.02)
        if module.bias is not None:
            nn.init.constant_(module.bias.data, 0)
    elif "BatchNorm" in name:
        nn.init.normal_(module.weight.data, 1.0, 0.02)
        nn.init.constant_(module.bias.data, 0)


criterion = nn.BCEWithLogitsLoss()
fixed_noise = torch.randn(16, LATENT_DIM, 1, 1, device=device)

## 6. Fonction d'entraînement réutilisable

# Pour entraîner les variantes dans des conditions comparables, on utilise une seule fonction. À chaque mini-lot :

# **Phase discriminateur**
# 1. Calculer la perte sur les images réelles avec la cible 1.
# 2. Générer des images et les détacher du graphe du générateur.
# 3. Calculer la perte sur les images fausses avec la cible 0.
# 4. Additionner les deux pertes et mettre à jour D.

# **Phase générateur**
# 1. Générer un nouveau lot d'images.
# 2. Demander au discriminateur de les classer comme réelles (cible 1).
# 3. Rétropropager à travers D jusqu'à G, puis mettre à jour G.

# Les paramètres de D ne sont pas mis à jour pendant la phase G. 
# On désactive leurs gradients pendant cette phase, puis on les réactive à la phase suivante.

def train_dcgan(generator, epochs, experiment_name):
    generator = generator.to(device)
    discriminator = Discriminator().to(device)

    generator.apply(weights_init)
    discriminator.apply(weights_init)

    optimizer_G = optim.Adam(
        generator.parameters(), lr=LR, betas=(BETA1, 0.999)
    )
    optimizer_D = optim.Adam(
        discriminator.parameters(), lr=LR, betas=(BETA1, 0.999)
    )

    history = {"G": [], "D": []}
    snapshots = {}
    snapshot_epochs = sorted(set([
        1, max(1, epochs // 3), max(1, (2 * epochs) // 3), epochs
    ]))

    start_time = time.time()

    for epoch in range(1, epochs + 1):
        generator.train()
        discriminator.train()
        sum_g, sum_d = 0.0, 0.0

        for real, _ in train_loader:
            real = real.to(device, non_blocking=True)
            batch = real.size(0)

            real_targets = torch.ones(batch, device=device)
            fake_targets = torch.zeros(batch, device=device)

            # ---- 1) Mise à jour du discriminateur ----
            optimizer_D.zero_grad(set_to_none=True)

            real_logits = discriminator(real)
            loss_real = criterion(real_logits, real_targets)

            z = torch.randn(batch, LATENT_DIM, 1, 1, device=device)
            fake = generator(z)
            fake_logits = discriminator(fake.detach())
            loss_fake = criterion(fake_logits, fake_targets)

            loss_D = loss_real + loss_fake
            loss_D.backward()
            optimizer_D.step()

            # ---- 2) Mise à jour du générateur ----
            optimizer_G.zero_grad(set_to_none=True)

            # G doit recevoir le gradient à travers D,
            # mais les paramètres de D ne sont pas optimisés ici.
            for parameter in discriminator.parameters():
                parameter.requires_grad_(False)

            z = torch.randn(batch, LATENT_DIM, 1, 1, device=device)
            fake = generator(z)
            fake_logits_for_G = discriminator(fake)
            loss_G = criterion(fake_logits_for_G, real_targets)

            loss_G.backward()
            optimizer_G.step()

            for parameter in discriminator.parameters():
                parameter.requires_grad_(True)

            sum_g += loss_G.item()
            sum_d += loss_D.item()

        avg_g = sum_g / len(train_loader)
        avg_d = sum_d / len(train_loader)
        history["G"].append(avg_g)
        history["D"].append(avg_d)

        if epoch in snapshot_epochs:
            generator.eval()
            with torch.no_grad():
                samples = generator(fixed_noise).cpu()
            snapshots[epoch] = samples

        print(
            f"{experiment_name} | époque {epoch:02d}/{epochs} "
            f"| perte G : {avg_g:.4f} | perte D : {avg_d:.4f}"
        )

    elapsed = time.time() - start_time
    print(f"Durée de {experiment_name} : {elapsed/60:.2f} min")

    generator.eval()
    discriminator.eval()
    return {
        "generator": generator,
        "discriminator": discriminator,
        "history": history,
        "snapshots": snapshots,
        "minutes": elapsed / 60
    }

## 7. Expérience 1 — DCGAN de référence

# Le générateur utilise `ConvTranspose2d` et `BatchNorm2d`. Cette expérience sert de référence.

baseline = train_dcgan(
    Generator(LATENT_DIM, use_batchnorm=True),
    EPOCHS_BASELINE,
    "DCGAN référence (ConvTranspose + BatchNorm)"
)

### 7.1. Courbes de pertes du modèle de référence

def plot_losses(result, title):
    plt.figure(figsize=(9, 4))
    plt.plot(result["history"]["G"], label="Perte générateur")
    plt.plot(result["history"]["D"], label="Perte discriminateur")
    plt.xlabel("Époque")
    plt.ylabel("BCE loss")
    plt.title(title)
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.show()

plot_losses(baseline, "DCGAN de référence — évolution des pertes")

### 7.2. Images générées aux différentes époques

def show_snapshots(result, title):
    for epoch, samples in result["snapshots"].items():
        show_image_grid(
            samples,
            f"{title} — époque {epoch}",
            nrow=4,
            figsize=(6, 6)
        )

show_snapshots(baseline, "DCGAN référence")

## 8. Expérience 2 — Impact de BatchNormalization

# On conserve le discriminateur, les hyperparamètres, les données et le nombre d'époques. 
# Seul le générateur est modifié : ses deux couches `BatchNorm2d` sont supprimées.

# **Hypothèse à tester :** BatchNorm peut contribuer à stabiliser les activations et faciliter l'optimisation. 
# Il faut vérifier si cela se traduit ici par une évolution des pertes et des échantillons visuellement plus satisfaisante. 
# Ce n'est pas une garantie universelle.

no_bn = train_dcgan(
    Generator(LATENT_DIM, use_batchnorm=False),
    EPOCHS_COMPARISON,
    "DCGAN sans BatchNorm dans G"
)

plot_losses(no_bn, "DCGAN sans BatchNorm — évolution des pertes")
show_snapshots(no_bn, "DCGAN sans BatchNorm")

## 9. Expérience 3 — ConvTranspose2d comparé à Upsample + Conv2d

# Le générateur alternatif commence par projeter le vecteur latent en une carte 7 × 7, 
# puis utilise un agrandissement par interpolation (`Upsample`) suivi de convolutions classiques.

# L'interpolation ne possède pas de filtres appris ; les convolutions qui suivent apprennent à raffiner 
# les cartes de caractéristiques. Comparer les sorties permet d'étudier les compromis entre les deux stratégies.

upsample = train_dcgan(
    GeneratorUpsample(LATENT_DIM),
    EPOCHS_COMPARISON,
    "Upsample + Conv2d"
)

plot_losses(upsample, "Upsample + Conv2d — évolution des pertes")
show_snapshots(upsample, "Upsample + Conv2d")

## 10. Comparaison visuelle à nombre d'époques comparable

# La fonction ci-dessous sélectionne le dernier instantané disponible pour chaque expérience. 
# Comme les expériences comparatives peuvent avoir moins d'époques que la référence, '
# les nombres d'époques sont affichés explicitement.

results = {
    "DCGAN référence": baseline,
    "Sans BatchNorm": no_bn,
    "Upsample + Conv2d": upsample
}

fig, axes = plt.subplots(3, 1, figsize=(10, 13))

for ax, (name, result) in zip(axes, results.items()):
    last_epoch = max(result["snapshots"])
    samples = result["snapshots"][last_epoch]
    grid = make_grid(
        samples, nrow=8, normalize=True,
        value_range=(-1, 1), padding=2
    )
    ax.imshow(grid.squeeze().permute(1, 2, 0), cmap="gray", vmin=0, vmax=1)
    ax.set_title(f"{name} — époque {last_epoch}")
    ax.axis("off")

plt.tight_layout()
plt.show()

## 11. Comparaison des courbes de pertes

# Les pertes d'un GAN ne se comportent pas comme celles d'un classifieur ordinaire. 
# Elles peuvent osciller et ne sont pas nécessairement minimisées simultanément. 
# Une valeur faible ne prouve pas à elle seule que les images sont réalistes ou diversifiées.

plt.figure(figsize=(11, 5))
for name, result in results.items():
    plt.plot(result["history"]["G"], label=f"G — {name}")
plt.xlabel("Époque")
plt.ylabel("Perte générateur")
plt.title("Comparaison des pertes des générateurs")
plt.grid(True, alpha=0.3)
plt.legend()
plt.show()

plt.figure(figsize=(11, 5))
for name, result in results.items():
    plt.plot(result["history"]["D"], label=f"D — {name}")
plt.xlabel("Époque")
plt.ylabel("Perte discriminateur")
plt.title("Comparaison des pertes des discriminateurs")
plt.grid(True, alpha=0.3)
plt.legend()
plt.show()

## 12. Tableau récapitulatif des expériences

# Les pertes finales et les temps sont extraits automatiquement des exécutions de ce notebook. 
# Les valeurs doivent être interprétées avec les images générées.

import pandas as pd

summary_rows = []
for name, result in results.items():
    summary_rows.append({
        "Expérience": name,
        "Époques": len(result["history"]["G"]),
        "Perte G finale": round(result["history"]["G"][-1], 4),
        "Perte D finale": round(result["history"]["D"][-1], 4),
        "Durée (min)": round(result["minutes"], 2)
    })

summary_df = pd.DataFrame(summary_rows)
display(summary_df)

## 13. Analyse de la diversité et recherche d'un éventuel mode collapse

# Le mode collapse apparaît lorsque le générateur produit des sorties très similaires malgré des vecteurs latents différents. 
# L'inspection visuelle d'une grille est un premier diagnostic, mais ne constitue pas une mesure complète de diversité.

# On peut comparer la variation pixel par pixel entre les images générées. 
# Une faible diversité pixel n'indique pas à elle seule un mode collapse, 
# car les images peuvent varier de façon sémantique sans grande variation moyenne des pixels.

def pixel_diversity(result, n=64):
    G = result["generator"]
    G.eval()
    with torch.no_grad():
        z = torch.randn(n, LATENT_DIM, 1, 1, device=device)
        imgs = G(z).cpu().flatten(1)
    # Écart-type moyen entre les images pour chaque pixel
    return imgs.std(dim=0).mean().item()

for name, result in results.items():
    print(f"{name} — diversité pixel moyenne : {pixel_diversity(result):.4f}")

## 14. Sauvegarde du générateur de référence

# Le fichier contient les poids appris. Pour réutiliser le modèle, 
# il faut reconstruire la même architecture avant de charger les poids.

model_path = os.path.join(OUTPUT_DIR, "fashion_mnist_dcgan_generator.pth")
torch.save(baseline["generator"].state_dict(), model_path)
print("Générateur sauvegardé :", model_path)

# Exemple de rechargement
reloaded_generator = Generator(LATENT_DIM, use_batchnorm=True).to(device)
reloaded_generator.load_state_dict(
    torch.load(model_path, map_location=device, weights_only=True)
)
reloaded_generator.eval()
print("Générateur rechargé.")

## 15. Générer de nouvelles images

# Chaque nouveau bruit latent peut produire une nouvelle image. Le modèle ne copie pas une image d'entrée précise : il a appris '
# une représentation de la distribution des images d'entraînement.

with torch.no_grad():
    new_noise = torch.randn(64, LATENT_DIM, 1, 1, device=device)
    new_images = reloaded_generator(new_noise).cpu()

show_image_grid(new_images, "64 nouvelles images générées", nrow=8, figsize=(9, 9))

## 16. Questions d'analyse — à compléter par l'étudiant

# 1. Quelle est la différence entre un CNN de classification et un DCGAN ?
# 2. Quel est le rôle du vecteur latent ?
# 3. Pourquoi utilise-t-on `ConvTranspose2d` dans le générateur ?
# 4. Pourquoi `ConvTranspose2d` n'est-elle pas une inversion exacte de `Conv2d` ?
# 5. Pourquoi normaliser les images réelles entre -1 et 1 ?
# 6. Quel est le rôle de `Tanh` à la sortie du générateur ?
# 7. Pourquoi `BCEWithLogitsLoss` permet-elle de se passer d'une sigmoïde explicite dans le discriminateur ?
# 8. Pourquoi utilise-t-on deux optimiseurs ?
# 9. Quel est le rôle de `detach()` lors de la mise à jour du discriminateur ?
# 10. Pourquoi ne doit-on pas détacher les images générées lors de la mise à jour du générateur ?
# 11. Les pertes G et D diminuent-elles nécessairement ensemble ? Justifier.
# 12. Quelle variante semble produire les échantillons les plus reconnaissables ? Sur quels éléments fondez-vous votre réponse ?
# 13. Avez-vous observé des artefacts en damier ? Dans quelle variante ?
# 14. Les images générées sont-elles diversifiées ? Existe-t-il un indice de mode collapse ?
# 15. Quelles limites présente une évaluation uniquement visuelle ?

### Questions de synthèse
# - Quel est l'apport expérimental de BatchNormalization dans vos résultats ?
# - Dans votre expérience, quel est l'avantage ou l'inconvénient de `ConvTranspose2d` par rapport à `Upsample + Conv2d` ?
# - Que faudrait-il contrôler pour rendre la comparaison plus rigoureuse ?

## 17. Conclusion argumentée — canevas à compléter

# Ne pas recopier une conclusion générique : remplacer les éléments entre crochets par les observations de votre exécution.

# **Exemple de structure :**

# > Nous avons implémenté un DCGAN capable d'apprendre à générer des images de vêtements à partir du dataset Fashion-MNIST. 
# Le générateur transforme un vecteur latent de dimension 100 en une image de 28 × 28 pixels, tandis que le discriminateur tente de distinguer les images réelles des images synthétiques.

# > Au cours de l'entraînement du modèle de référence, les images sont passées de [description des premières époques] 
# à [description des dernières époques]. Les courbes de pertes montrent [décrire les tendances et oscillations], 
# ce qui illustre le caractère antagoniste de l'apprentissage.

# > La comparaison avec la variante sans BatchNormalization indique [résultat réellement observé]. Dans notre expérience, 
# BatchNormalization [semble avoir / n'a pas clairement] amélioré [stabilité des pertes / qualité visuelle / 
# vitesse de convergence]. Cette conclusion reste liée à la configuration testée.

# > La comparaison avec Upsample + Conv2d montre [résultat observé]. `ConvTranspose2d` permet un agrandissement appris des 
# cartes de caractéristiques, tandis que l'approche alternative sépare l'interpolation et l'extraction des caractéristiques.

# > Enfin, les limites observées sont [résolution 28 × 28, détails flous, artefacts, diversité limitée, instabilité]. 
# Des améliorations possibles seraient d'augmenter la résolution et la durée d'entraînement, d'étudier des pertes alternatives 
# comme WGAN-GP, et d'évaluer la qualité et la diversité avec des métriques adaptées.

# ### Grille d'argumentation
# - **Qualité visuelle :** les vêtements sont-ils reconnaissables ?
# - **Progression :** les échantillons s'améliorent-ils au fil des époques ?
# - **Stabilité :** les pertes oscillent-elles fortement ?
# - **Normalisation :** quelle différence concrète avez-vous observée ?
# - **Upsampling :** quelle méthode donne les meilleurs résultats dans cette expérience ?
# - **Diversité :** le générateur produit-il plusieurs types de vêtements ?
# - **Limites :** quels défauts persistent ?

## 18. Pour aller plus loin

# 1. Entraîner les trois variantes avec exactement 15, 30 ou 50 époques.
# 2. Comparer les dimensions latentes 64, 100 et 128.
# 3. Étudier l'effet du batch size : 64, 128 et 256.
# 4. Ajouter une génération conditionnelle (Conditional GAN) pour contrôler la catégorie.
# 5. Comparer BCE-GAN et WGAN-GP.
# 6. Étudier les artefacts en damier et les méthodes pour les réduire.
