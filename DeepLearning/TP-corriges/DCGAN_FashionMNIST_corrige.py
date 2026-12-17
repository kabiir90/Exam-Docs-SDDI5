# -*- coding: utf-8 -*-
# =============================================================================
# TP Deep Learning — DCGAN sur Fashion-MNIST  (version corrigée et commentée)
# Framework : PyTorch · Environnement : Google Colab (GPU T4 conseillé)
#
# Corrections apportées au fichier d'origine :
#   1. Une seule fonction d'affichage show_image_grid (l'ancienne + la « fixed »
#      faisaient la même chose : make_grid renvoie déjà 3 canaux (C, H, W),
#      il suffit de permuter en (H, W, C) pour Matplotlib).
#   2. Comparaison visuelle (section 10) : même correction d'affichage.
#   3. `display` importé depuis IPython.display (sinon NameError hors Colab).
#   4. Apostrophes parasites supprimées dans les commentaires (sections 10 et 15).
#   5. Réponses aux « remarques à tenir » et aux questions d'analyse ajoutées
#      en commentaires à l'endroit où elles sont posées (Q… → R…).
#   6. Le reste (architecture, boucle d'entraînement) était correct : conservé.
#
# Dans Colab : Exécution → Modifier le type d'exécution → GPU T4, puis exécuter
# les cellules dans l'ordre (chaque « # %% » = une cellule).
# =============================================================================

# %% 0. Imports et reproductibilité
import os                      # gestion des dossiers (création du dossier de résultats)
import time                    # mesure de la durée d'entraînement
import random                  # générateur aléatoire de Python (graine)

import numpy as np             # calcul numérique (graine NumPy)
import matplotlib.pyplot as plt  # affichage des images et des courbes
import pandas as pd            # tableau récapitulatif (section 12)
from IPython.display import display  # affichage propre d'un DataFrame dans Colab

import torch                   # tenseurs + calcul sur GPU
import torch.nn as nn          # couches de réseaux de neurones
import torch.optim as optim    # optimiseurs (Adam)
from torch.utils.data import DataLoader  # découpe le dataset en mini-lots
import torchvision             # datasets d'images (Fashion-MNIST)
import torchvision.transforms as transforms  # prétraitements des images
from torchvision.utils import make_grid      # assemble plusieurs images en une grille

SEED = 42                      # graine fixe → mêmes nombres aléatoires à chaque exécution
random.seed(SEED)              # graine Python
np.random.seed(SEED)           # graine NumPy
torch.manual_seed(SEED)        # graine PyTorch (CPU)
if torch.cuda.is_available():  # si un GPU est présent…
    torch.cuda.manual_seed_all(SEED)  # … graine de tous les GPU

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")  # GPU sinon CPU
print("Périphérique :", device)
if torch.cuda.is_available():
    print("GPU :", torch.cuda.get_device_name(0))  # nom du GPU (ex. Tesla T4)

torch.backends.cudnn.deterministic = True  # algorithmes déterministes (reproductible)
torch.backends.cudnn.benchmark = False     # pas d'auto-choix d'algorithme (plus lent, mais stable)

# %% 1. Hyperparamètres
BATCH_SIZE = 128        # nombre d'images traitées avant chaque mise à jour des poids
LATENT_DIM = 100        # taille du vecteur de bruit z donné au générateur
LR = 0.0002             # taux d'apprentissage recommandé par l'article DCGAN
BETA1 = 0.5             # beta1 d'Adam abaissé à 0,5 (au lieu de 0,9) : stabilise les GAN

EPOCHS_BASELINE = 15    # époques du modèle de référence
EPOCHS_COMPARISON = 8   # époques des 2 variantes (temps de calcul réduit)

NUM_WORKERS = 2 if device.type == "cuda" else 0  # processus de chargement des données
PIN_MEMORY = (device.type == "cuda")             # mémoire « épinglée » = transfert CPU→GPU plus rapide

OUTPUT_DIR = "dcgan_fashionmnist_results"        # dossier de sauvegarde
os.makedirs(OUTPUT_DIR, exist_ok=True)           # créé s'il n'existe pas
print("Dossier des résultats :", OUTPUT_DIR)

# %% 2. Chargement de Fashion-MNIST (60 000 images 28×28 en niveaux de gris)
transform = transforms.Compose([
    transforms.ToTensor(),                  # image PIL → tenseur (1, 28, 28), pixels dans [0, 1]
    transforms.Normalize((0.5,), (0.5,))    # (x − 0,5) / 0,5 → pixels dans [−1, 1] (comme Tanh)
])

train_dataset = torchvision.datasets.FashionMNIST(
    root="./data",       # dossier de téléchargement
    train=True,          # partie entraînement (60 000 images)
    download=True,       # télécharge si absent
    transform=transform  # applique la normalisation ci-dessus
)

train_loader = DataLoader(
    train_dataset,
    batch_size=BATCH_SIZE,   # lots de 128 images
    shuffle=True,            # ordre aléatoire à chaque époque
    drop_last=True,          # ignore le dernier lot incomplet
    num_workers=NUM_WORKERS,
    pin_memory=PIN_MEMORY
)

class_names = ["T-shirt/top", "Trouser", "Pullover", "Dress", "Coat",
               "Sandal", "Shirt", "Sneaker", "Bag", "Ankle boot"]  # 10 classes (non utilisées par le GAN)

print("Images d'entraînement :", len(train_dataset))   # 60000
print("Nombre de batches :", len(train_loader))         # 60000 // 128 = 468


def show_image_grid(images, title, nrow=4, figsize=(7, 7)):
    """Affiche un lot d'images (B, 1, 28, 28) dont les pixels sont dans [−1, 1]."""
    images = images.detach().cpu()          # coupe le graphe de gradients, ramène sur CPU
    grid = make_grid(images, nrow=nrow,     # assemble en grille de nrow images par ligne
                     normalize=True,        # ramène les pixels dans [0, 1] pour l'affichage
                     value_range=(-1, 1),   # plage d'origine des pixels
                     padding=2)             # 2 pixels entre les images
    plt.figure(figsize=figsize)
    plt.imshow(grid.permute(1, 2, 0).numpy())  # (C, H, W) → (H, W, C) attendu par Matplotlib
    plt.title(title)
    plt.axis("off")                         # pas d'axes gradués
    plt.show()


real_images, real_labels = next(iter(train_loader))      # premier lot réel
show_image_grid(real_images[:16], "Exemples réels de Fashion-MNIST")

# Remarques à tenir — réponses
# Q1. Pourquoi mélanger avec shuffle=True ?
#   R1. Pour que chaque mini-lot soit représentatif de toutes les classes et que l'ordre
#       du fichier n'influence pas l'apprentissage (gradients moins biaisés, pas de cycles).
# Q2. Pourquoi drop_last=True est-il pratique ici ?
#   R2. 60 000 / 128 n'est pas entier : le dernier lot (96 images) serait plus petit.
#       Tous les lots ont la même taille → cibles de taille fixe, BatchNorm plus stable.
# Q3. Pourquoi les étiquettes ne sont-elles pas nécessaires ?
#   R3. Le GAN est non conditionnel : il apprend la distribution des images, pas la
#       classe. Ses seules « étiquettes » sont réel (1) / généré (0), créées dans la boucle.
# Q4. Et si les vraies images étaient dans [0, 1] alors que G sort dans [−1, 1] ?
#   R4. D distinguerait trivialement réel / faux par la plage des pixels (aucun pixel
#       réel négatif) : il gagnerait sans apprendre la forme des vêtements, G recevrait
#       des gradients inutiles et l'entraînement échouerait ou serait très lent.

# %% 3. Générateur : bruit (B, 100, 1, 1) → image (B, 1, 28, 28)
# Taille de sortie d'une ConvTranspose2d : (H_in − 1) × stride − 2 × padding + kernel
#   1×1  → (1−1)×1 − 0 + 7 = 7   : 100×1×1  → 128×7×7
#   7×7  → (7−1)×2 − 2 + 4 = 14  : 128×7×7  → 64×14×14
#   14×14 → (14−1)×2 − 2 + 4 = 28 : 64×14×14 → 1×28×28
class Generator(nn.Module):
    def __init__(self, latent_dim=100, use_batchnorm=True):
        super().__init__()
        layers = [nn.ConvTranspose2d(latent_dim, 128, 7, 1, 0,      # 100→128 canaux, noyau 7, stride 1
                                     bias=not use_batchnorm)]      # biais inutile avant BatchNorm
        if use_batchnorm:
            layers.append(nn.BatchNorm2d(128))  # normalise les activations du lot
        layers += [nn.ReLU(True),               # non-linéarité (True = calcul en place)
                   nn.ConvTranspose2d(128, 64, 4, 2, 1, bias=not use_batchnorm)]  # 7×7 → 14×14
        if use_batchnorm:
            layers.append(nn.BatchNorm2d(64))
        layers += [nn.ReLU(True),
                   nn.ConvTranspose2d(64, 1, 4, 2, 1),  # 14×14 → 28×28, 1 canal (gris)
                   nn.Tanh()]                           # pixels dans [−1, 1]
        self.model = nn.Sequential(*layers)             # enchaîne les couches dans l'ordre

    def forward(self, z):
        return self.model(z)                            # passe avant : bruit → image


class GeneratorUpsample(nn.Module):
    """Variante : agrandissement par interpolation (Upsample) puis convolution classique."""
    def __init__(self, latent_dim=100):
        super().__init__()
        self.project = nn.Sequential(                    # projette z en carte 128×7×7
            nn.ConvTranspose2d(latent_dim, 128, 7, 1, 0, bias=False),
            nn.BatchNorm2d(128), nn.ReLU(True))
        self.upsample1 = nn.Sequential(                  # 7×7 → 14×14
            nn.Upsample(scale_factor=2, mode="nearest"), # double la taille (copie des pixels, sans poids)
            nn.Conv2d(128, 64, 3, 1, 1, bias=False),     # conv 3×3, padding 1 : taille conservée
            nn.BatchNorm2d(64), nn.ReLU(True))
        self.upsample2 = nn.Sequential(                  # 14×14 → 28×28
            nn.Upsample(scale_factor=2, mode="nearest"),
            nn.Conv2d(64, 1, 3, 1, 1),
            nn.Tanh())

    def forward(self, z):
        x = self.project(z)
        x = self.upsample1(x)
        return self.upsample2(x)


# Vérification des dimensions avec un générateur non entraîné
G_test = Generator(LATENT_DIM).to(device)
z_test = torch.randn(8, LATENT_DIM, 1, 1, device=device)   # 8 bruits gaussiens N(0, 1)
with torch.no_grad():                                      # pas de gradients : simple test
    generated_test = G_test(z_test)
print("Bruit latent :", tuple(z_test.shape))               # (8, 100, 1, 1)
print("Image générée :", tuple(generated_test.shape))      # (8, 1, 28, 28)
assert generated_test.shape == (8, 1, 28, 28)              # arrêt si la forme est fausse
show_image_grid(generated_test, "Sorties initiales du générateur (non entraîné)")  # bruit gris
del G_test, z_test, generated_test                         # libère la mémoire

# %% 4. Discriminateur : image (B, 1, 28, 28) → 1 logit par image
# Taille de sortie d'une Conv2d : (H_in + 2 × padding − kernel) / stride + 1
#   28 → (28 + 2 − 4)/2 + 1 = 14 ;  14 → 7 ;  7 → (7 − 7)/1 + 1 = 1
class Discriminator(nn.Module):
    def __init__(self):
        super().__init__()
        self.model = nn.Sequential(
            nn.Conv2d(1, 64, 4, 2, 1),               # 1×28×28 → 64×14×14 (pas de BatchNorm ici)
            nn.LeakyReLU(0.2, inplace=True),         # pente 0,2 pour x < 0 : gradient jamais nul
            nn.Conv2d(64, 128, 4, 2, 1, bias=False), # 64×14×14 → 128×7×7
            nn.BatchNorm2d(128),
            nn.LeakyReLU(0.2, inplace=True),
            nn.Conv2d(128, 1, 7, 1, 0))              # 128×7×7 → 1×1×1 = un score (logit)

    def forward(self, image):
        return self.model(image).view(-1)            # (B, 1, 1, 1) → (B,)


D_test = Discriminator().to(device)
with torch.no_grad():
    logits = D_test(torch.randn(8, 1, 28, 28, device=device))
print("Sortie du discriminateur :", tuple(logits.shape))   # (8,)
assert logits.shape == (8,)
del D_test, logits

# %% 5. Initialisation des poids, perte, bruit fixe
def weights_init(module):
    """Initialisation DCGAN : Conv ~ N(0 ; 0,02), BatchNorm γ ~ N(1 ; 0,02), β = 0."""
    name = module.__class__.__name__
    if "Conv" in name:                                  # Conv2d et ConvTranspose2d
        nn.init.normal_(module.weight.data, 0.0, 0.02)
        if module.bias is not None:
            nn.init.constant_(module.bias.data, 0)
    elif "BatchNorm" in name:
        nn.init.normal_(module.weight.data, 1.0, 0.02)  # échelle γ proche de 1
        nn.init.constant_(module.bias.data, 0)          # décalage β = 0


criterion = nn.BCEWithLogitsLoss()        # sigmoïde + entropie croisée binaire, numériquement stable
fixed_noise = torch.randn(16, LATENT_DIM, 1, 1, device=device)  # même bruit à chaque époque → suivre les progrès

# %% 6. Fonction d'entraînement (même procédure pour les 3 expériences)
def train_dcgan(generator, epochs, experiment_name):
    generator = generator.to(device)
    discriminator = Discriminator().to(device)          # nouveau D pour chaque expérience
    generator.apply(weights_init)                       # applique l'initialisation à chaque couche
    discriminator.apply(weights_init)

    optimizer_G = optim.Adam(generator.parameters(), lr=LR, betas=(BETA1, 0.999))      # optimise G seul
    optimizer_D = optim.Adam(discriminator.parameters(), lr=LR, betas=(BETA1, 0.999))  # optimise D seul

    history = {"G": [], "D": []}                        # pertes moyennes par époque
    snapshots = {}                                      # images générées à certaines époques
    snapshot_epochs = sorted(set([1, max(1, epochs // 3), max(1, (2 * epochs) // 3), epochs]))
    start_time = time.time()

    for epoch in range(1, epochs + 1):
        generator.train()                               # mode entraînement (BatchNorm sur le lot)
        discriminator.train()
        sum_g, sum_d = 0.0, 0.0

        for real, _ in train_loader:                    # étiquettes de classe ignorées (_)
            real = real.to(device, non_blocking=True)
            batch = real.size(0)
            real_targets = torch.ones(batch, device=device)   # cible 1 = « réel »
            fake_targets = torch.zeros(batch, device=device)  # cible 0 = « généré »

            # ---- 1) Mise à jour du discriminateur : max log D(x) + log(1 − D(G(z)))
            optimizer_D.zero_grad(set_to_none=True)     # remet les gradients de D à zéro
            loss_real = criterion(discriminator(real), real_targets)  # D doit dire 1 sur le réel
            z = torch.randn(batch, LATENT_DIM, 1, 1, device=device)
            fake = generator(z)                         # images générées
            loss_fake = criterion(discriminator(fake.detach()), fake_targets)  # detach : G non modifié ici
            loss_D = loss_real + loss_fake
            loss_D.backward()                           # gradients de D uniquement
            optimizer_D.step()                          # met à jour D

            # ---- 2) Mise à jour du générateur : max log D(G(z)) (« tromper » D)
            optimizer_G.zero_grad(set_to_none=True)
            for parameter in discriminator.parameters():
                parameter.requires_grad_(False)         # gèle D : pas de gradient inutile sur ses poids
            z = torch.randn(batch, LATENT_DIM, 1, 1, device=device)
            fake = generator(z)                         # PAS de detach : le gradient doit remonter jusqu'à G
            loss_G = criterion(discriminator(fake), real_targets)  # cible 1 : G veut que D dise « réel »
            loss_G.backward()                           # gradients traversent D puis G
            optimizer_G.step()                          # met à jour G seul
            for parameter in discriminator.parameters():
                parameter.requires_grad_(True)          # dégèle D pour le lot suivant

            sum_g += loss_G.item()                      # .item() : tenseur → nombre Python
            sum_d += loss_D.item()

        history["G"].append(sum_g / len(train_loader))  # perte moyenne de l'époque
        history["D"].append(sum_d / len(train_loader))

        if epoch in snapshot_epochs:                    # image de suivi
            generator.eval()                            # BatchNorm en mode inférence
            with torch.no_grad():
                snapshots[epoch] = generator(fixed_noise).cpu()

        print(f"{experiment_name} | époque {epoch:02d}/{epochs} "
              f"| perte G : {history['G'][-1]:.4f} | perte D : {history['D'][-1]:.4f}")

    elapsed = time.time() - start_time
    print(f"Durée de {experiment_name} : {elapsed / 60:.2f} min")
    generator.eval()
    discriminator.eval()
    return {"generator": generator, "discriminator": discriminator,
            "history": history, "snapshots": snapshots, "minutes": elapsed / 60}

# %% 7. Expérience 1 — DCGAN de référence (ConvTranspose2d + BatchNorm)
baseline = train_dcgan(Generator(LATENT_DIM, use_batchnorm=True), EPOCHS_BASELINE,
                       "DCGAN référence (ConvTranspose + BatchNorm)")


def plot_losses(result, title):
    """Courbes des pertes G et D par époque."""
    plt.figure(figsize=(9, 4))
    plt.plot(result["history"]["G"], label="Perte générateur")
    plt.plot(result["history"]["D"], label="Perte discriminateur")
    plt.xlabel("Époque"); plt.ylabel("BCE loss"); plt.title(title)
    plt.grid(True, alpha=0.3); plt.legend(); plt.show()


def show_snapshots(result, title):
    """Affiche les images générées (bruit fixe) aux époques mémorisées."""
    for epoch, samples in result["snapshots"].items():
        show_image_grid(samples, f"{title} — époque {epoch}", nrow=4, figsize=(6, 6))


plot_losses(baseline, "DCGAN de référence — évolution des pertes")
show_snapshots(baseline, "DCGAN référence")

# %% 8. Expérience 2 — générateur SANS BatchNorm (tout le reste identique)
no_bn = train_dcgan(Generator(LATENT_DIM, use_batchnorm=False), EPOCHS_COMPARISON,
                    "DCGAN sans BatchNorm dans G")
plot_losses(no_bn, "DCGAN sans BatchNorm — évolution des pertes")
show_snapshots(no_bn, "DCGAN sans BatchNorm")

# %% 9. Expérience 3 — Upsample + Conv2d au lieu de ConvTranspose2d
upsample = train_dcgan(GeneratorUpsample(LATENT_DIM), EPOCHS_COMPARISON, "Upsample + Conv2d")
plot_losses(upsample, "Upsample + Conv2d — évolution des pertes")
show_snapshots(upsample, "Upsample + Conv2d")

# %% 10. Comparaison visuelle (dernier instantané de chaque expérience)
# Les expériences comparatives ont moins d'époques que la référence : le nombre est affiché.
results = {"DCGAN référence": baseline, "Sans BatchNorm": no_bn, "Upsample + Conv2d": upsample}

fig, axes = plt.subplots(3, 1, figsize=(10, 13))
for ax, (name, result) in zip(axes, results.items()):
    last_epoch = max(result["snapshots"])                 # dernière époque mémorisée
    grid = make_grid(result["snapshots"][last_epoch], nrow=8, normalize=True,
                     value_range=(-1, 1), padding=2)
    ax.imshow(grid.permute(1, 2, 0).numpy())              # (C, H, W) → (H, W, C)
    ax.set_title(f"{name} — époque {last_epoch}")
    ax.axis("off")
plt.tight_layout()
plt.show()

# %% 11. Comparaison des courbes de pertes
# Les pertes d'un GAN oscillent (jeu à deux joueurs) : une perte faible ne prouve pas
# que les images sont réalistes ou variées.
for key, label in (("G", "Perte générateur"), ("D", "Perte discriminateur")):
    plt.figure(figsize=(11, 5))
    for name, result in results.items():
        plt.plot(result["history"][key], label=f"{key} — {name}")
    plt.xlabel("Époque"); plt.ylabel(label); plt.title(f"Comparaison : {label.lower()}")
    plt.grid(True, alpha=0.3); plt.legend(); plt.show()

# %% 12. Tableau récapitulatif
summary_df = pd.DataFrame([{
    "Expérience": name,
    "Époques": len(result["history"]["G"]),
    "Perte G finale": round(result["history"]["G"][-1], 4),
    "Perte D finale": round(result["history"]["D"][-1], 4),
    "Durée (min)": round(result["minutes"], 2)} for name, result in results.items()])
display(summary_df)

# %% 13. Diversité des images (indice de mode collapse)
def pixel_diversity(result, n=64):
    """Écart-type moyen, pixel par pixel, entre n images générées (≈ 0 → images identiques)."""
    G = result["generator"]
    G.eval()
    with torch.no_grad():
        imgs = G(torch.randn(n, LATENT_DIM, 1, 1, device=device)).cpu().flatten(1)  # (n, 784)
    return imgs.std(dim=0).mean().item()


for name, result in results.items():
    print(f"{name} — diversité pixel moyenne : {pixel_diversity(result):.4f}")

# %% 14. Sauvegarde puis rechargement du générateur
model_path = os.path.join(OUTPUT_DIR, "fashion_mnist_dcgan_generator.pth")
torch.save(baseline["generator"].state_dict(), model_path)   # sauvegarde les POIDS seulement
print("Générateur sauvegardé :", model_path)

reloaded_generator = Generator(LATENT_DIM, use_batchnorm=True).to(device)  # même architecture d'abord
reloaded_generator.load_state_dict(torch.load(model_path, map_location=device, weights_only=True))
reloaded_generator.eval()
print("Générateur rechargé.")

# %% 15. Générer de nouvelles images
# Chaque nouveau bruit donne une nouvelle image : le modèle ne copie pas une image du
# dataset, il échantillonne la distribution qu'il a apprise.
with torch.no_grad():
    new_images = reloaded_generator(torch.randn(64, LATENT_DIM, 1, 1, device=device)).cpu()
show_image_grid(new_images, "64 nouvelles images générées", nrow=8, figsize=(9, 9))

# =============================================================================
# 16. QUESTIONS D'ANALYSE — RÉPONSES
# =============================================================================
# Q1. Différence entre un CNN de classification et un DCGAN ?
#   R1. Un CNN de classification transforme une image en étiquette (image → classe),
#       en apprentissage supervisé. Un DCGAN est génératif : 2 réseaux convolutifs en
#       compétition ; G transforme un bruit en image (bruit → image, convolutions
#       transposées) et D classe réel / généré. Il apprend sans étiquettes de classe.
# Q2. Rôle du vecteur latent ?
#   R2. C'est la source d'aléa et la « graine » de l'image : chaque z (100 valeurs
#       tirées de N(0, 1)) donne une image différente. G apprend à transformer cet
#       espace simple en la distribution des vêtements ; des z proches donnent des
#       images proches.
# Q3. Pourquoi ConvTranspose2d dans le générateur ?
#   R3. Pour AGRANDIR les cartes de caractéristiques avec des filtres appris
#       (1×1 → 7×7 → 14×14 → 28×28) : c'est l'opération inverse, en taille, de la
#       convolution à pas 2 du discriminateur.
# Q4. Pourquoi ConvTranspose2d n'est-elle pas une inversion exacte de Conv2d ?
#   R4. Elle inverse seulement les DIMENSIONS, pas les valeurs : ses poids sont appris
#       indépendamment ; une convolution perd de l'information (plusieurs entrées
#       donnent la même sortie) donc elle n'est pas inversible.
# Q5. Pourquoi normaliser les images réelles entre −1 et 1 ?
#   R5. Pour que réel et généré aient la même plage que la sortie de Tanh (voir R4 de
#       la section 2) ; des données centrées sur 0 facilitent aussi l'optimisation.
# Q6. Rôle de Tanh à la sortie du générateur ?
#   R6. Borner chaque pixel dans [−1, 1] (même plage que les vraies images) ; elle est
#       centrée sur 0 et donne de bons gradients (recommandation de l'article DCGAN).
# Q7. Pourquoi BCEWithLogitsLoss permet-elle de se passer d'une sigmoïde dans D ?
#   R7. Elle applique elle-même la sigmoïde puis la BCE en un seul calcul stable
#       (astuce log-sum-exp) : pas de log(0) ni de saturation. D sort donc un logit brut.
# Q8. Pourquoi deux optimiseurs ?
#   R8. G et D sont deux réseaux aux objectifs opposés : chacun met à jour SES
#       paramètres avec SA perte, à tour de rôle (états d'Adam séparés).
# Q9. Rôle de detach() pendant la mise à jour de D ?
#   R9. Couper le graphe : la perte de D ne doit pas calculer de gradients pour les
#       poids de G (G n'est pas entraîné à cette étape, et on économise du calcul).
# Q10. Pourquoi ne pas détacher les images générées pendant la mise à jour de G ?
#   R10. G apprend précisément grâce au gradient qui traverse D jusqu'à lui : détacher
#        bloquerait ce gradient et G n'apprendrait rien.
# Q11. Les pertes G et D diminuent-elles nécessairement ensemble ? Justifier.
#   R11. Non. C'est un jeu à somme nulle : quand D progresse, la perte de G monte et
#        inversement. Les courbes oscillent autour d'un équilibre ; la qualité se juge
#        sur les images, pas sur la baisse des pertes.
# Q12. Quelle variante produit les échantillons les plus reconnaissables ?
#   R12. (À rédiger d'après VOTRE exécution.) Généralement la référence (ConvTranspose
#        + BatchNorm, 15 époques) : silhouettes nettes (chaussures, pantalons, sacs)
#        reconnaissables. Justifier par la grille finale ET le nombre d'époques
#        (la référence a été entraînée 15 époques contre 8).
# Q13. Artefacts en damier ? Dans quelle variante ?
#   R13. Ils viennent du chevauchement inégal des noyaux d'une ConvTranspose2d (surtout
#        quand kernel n'est pas multiple du stride ; ici 4 et 2, donc risque réduit
#        mais possible si les poids appris sont inégaux) : on les cherche dans la
#        référence et la variante sans BatchNorm. Upsample + Conv2d les évite
#        (interpolation puis convolution uniforme), au prix d'images plus floues.
# Q14. Images diversifiées ? Indice de mode collapse ?
#   R14. Vérifier que la grille contient plusieurs types de vêtements et que la
#        diversité pixel (section 13) n'est pas proche de 0. Mode collapse = mêmes
#        images (ou une seule classe) quels que soient les z.
# Q15. Limites d'une évaluation uniquement visuelle ?
#   R15. Subjective, sur peu d'images, ne mesure ni la diversité globale ni la
#        couverture de toutes les classes, et ne permet pas de comparer finement deux
#        modèles. Utiliser des métriques : FID, Inception Score, précision / rappel.
#
# Questions de synthèse
# S1. Apport de BatchNormalization ?
#   Stabilise la distribution des activations de G → apprentissage plus rapide et
#   plus stable ; sans elle, images souvent plus bruitées ou mode collapse (à
#   confirmer avec vos courbes et grilles).
# S2. ConvTranspose2d vs Upsample + Conv2d ?
#   ConvTranspose2d : agrandissement appris, détails plus nets mais risque de damier.
#   Upsample + Conv2d : pas de damier, mais interpolation sans poids → images plus lisses.
# S3. Que contrôler pour une comparaison rigoureuse ?
#   Même nombre d'époques (15 partout), même graine et même initialisation de D, même
#   bruit fixe, plusieurs exécutions (moyenne ± écart-type), une métrique objective (FID).
#
# 17. CONCLUSION (modèle — remplacer les crochets par vos observations)
#   Nous avons implémenté un DCGAN qui génère des vêtements 28×28 à partir d'un bruit
#   de dimension 100. Au fil de l'entraînement, les images passent de [bruit gris] à
#   [silhouettes reconnaissables]. Les pertes [oscillent / se stabilisent], ce qui
#   illustre l'apprentissage antagoniste. Sans BatchNorm, [résultat observé].
#   Upsample + Conv2d donne [résultat observé]. Limites : résolution 28×28, détails
#   flous, instabilité. Améliorations : plus d'époques, WGAN-GP, métrique FID.
