# Exam-Docs-SDDI5

Aide-mémoires d'examen (A4 paysage = 2 pages A5, noir & blanc), générés par un seul programme.

```
ITIL/, MéthodesAgilesCRUM/,
GestionProjetIT/,
TestLogicielDevOps/,
ArchitectureLogicielleDesignPatterns/
                             supports de cours (sources, non modifiés) : 1 dossier par module,
                             tout PDF / image / pptx d'un prof va dans le dossier de son module
docs/<module>.py             contenu d'un aide-mémoire (1 fichier par module)
docs/_template.py            modèle pour un nouveau module
pdfgen/                      moteur commun : thème (theme.css), composants, rendu PDF
make_pdf.py                  commande unique
pdf/                         PDF générés
build/                       HTML + captures intermédiaires (ignoré par git)
```

## Calendrier des examens finaux — SDDI 5, parcours GL

| Date | Horaire | Module | Dossier | Aide-mémoire |
|---|---|---|---|---|
| Sam. 19/12/2026 | 14h00 – 16h00 | Méthodes Agiles : SCRUM | `MéthodesAgilesCRUM/` | `docs/scrum.py` + `docs/scrum_facile.py` (débutant, FR + arabe) |
| Sam. 19/12/2026 | 16h30 – 18h30 | Gestion de Projet IT | `GestionProjetIT/` | `docs/gdp.py` |
| Sam. 19/12/2026 | 19h00 – 21h00 | Test Logiciel et DevOps | `TestLogicielDevOps/` | `docs/tld.py` |
| Dim. 20/12/2026 | 08h00 – 10h00 | Architecture Logicielle et Design Patterns | `ArchitectureLogicielleDesignPatterns/` | `docs/adp.py` |
| Dim. 20/12/2026 | 10h30 – 12h30 | Audit des SI – ITIL | `ITIL/` | `docs/itil.py` |

## Commandes

Prérequis : Python 3 + `playwright` (rendu via Microsoft Edge).

```
py make_pdf.py                 liste des documents
py make_pdf.py itil            génère pdf/ITIL_Audit_SI_Aide_Examen.pdf
py make_pdf.py all             génère tous les documents
py make_pdf.py itil --html     HTML seul (aperçu rapide dans build/itil/)
py make_pdf.py itil --shots    + une capture PNG par feuille dans build/itil/shots/
py make_pdf.py new reseaux     crée docs/reseaux.py à partir du modèle
```

La commande signale les pages dont le contenu déborde (`débordements : B2: +40px`) et sort alors avec le code 1.

## Nouveau module

1. `py make_pdf.py new <nom>`
2. Remplir `docs/<nom>.py` : couverture, pages `add("A1", "A · Section", "Titre", html)`, **lexique `L` (définitions clés A → Z avec `GLOSS`)**, index.
3. `py make_pdf.py <nom> --shots`, vérifier les débordements et les captures.

Le thème (couleurs, typo, composants) est partagé : le modifier dans `pdfgen/theme.css` change tous les documents.
Sommaire trop long (`débordements : TOC: +…px`) → `Doc(..., toc_panels=2)`.

## QCM corrigés Evalbox

Les bonnes réponses sont soulignées dans les PDF « corrigé » ; l'outil les extrait en JSON (nécessite `pymupdf`) :

```
py tools/evalbox_qcm.py docs/data/scrum_qcm_td.json MéthodesAgilesCRUM/QCM-TD-corriges/*.pdf
```

Les pages T du document SCRUM sont générées à partir de ce JSON ; il suffit de relancer `py make_pdf.py scrum`.
