# Gestion de bibliothèque
![CI](https://github.com/nadahadd00-stack/gestion-bibliotheque/actions/workflows/ci.yml/badge.svg)

Projet fil rouge du module d'ingénierie logicielle.

Application Python permettant de gérer un catalogue de livres.

Prérequis : Python 3.10 ou supérieur.

## Auteurs

- Nada
- Israe

## Fonctionnalités

- Ajout et recherche de livres
- Recherche par titre, auteur et ISBN
- Sauvegarde et chargement du catalogue au format JSON
- Suppression d'un livre par ISBN
- Emprunt, retour et export CSV en ligne de commande

## Installation

Depuis un paquet construit (`make build`) :

```bash
pip install dist/gestion_bibliotheque_nadahadd_2026-0.3.0-py3-none-any.whl
```

Pour développer (installation « éditable »), dans un environnement virtuel (Windows CMD) :

```cmd
python -m venv .venv
.venv\Scripts\activate.bat
pip install -e ".[dev]"
```

## Utilisation

```bash
bibliotheque --version
bibliotheque ajouter 978-2-07-036822-8 "La Peste" "Albert Camus"
bibliotheque lister
```

## Développement

Les commandes courantes passent par `make` (`make` seul affiche l'aide) :

```bash
make install    # crée .venv et installe le projet avec ses outils de développement
make test       # lance les tests
make cov        # tests + couverture (rapport HTML dans htmlcov/)
make check      # tests + seuil de couverture (80 % par défaut)
make run        # liste les livres du catalogue
make build      # construit le paquet
make dist-check # vérifie les métadonnées du paquet
make clean      # supprime les fichiers générés
```

Tester sur plusieurs versions de Python : `tox` (ou `nox`).

## Intégration continue

Le workflow GitHub Actions vérifie automatiquement la qualité du code et exécute les tests.
Les tests sont exécutés sur Python 3.10, 3.11, 3.12 et 3.13.
La protection de la branche main bloque la fusion si les vérifications obligatoires échouent.
La création d'un tag de version (vX.Y.Z) déclenche automatiquement le workflow de release.

## Versions

Le projet suit le versionnement sémantique. Le numéro est défini à un seul endroit,
`bibliotheque/__init__.py`. Chaque version est marquée par un tag annoté `vX.Y.Z`.

## Contribuer

Consultez [CONTRIBUTING.md](CONTRIBUTING.md) avant d'ouvrir une pull request.