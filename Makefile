
# Makefile : automatisation du projet Gestion de bibliothèque
# Utilisation : make <cible> (make seul affiche l'aide)
# Dossier des exécutables de l'environnement virtuel

ifeq ($(OS),Windows_NT)
BIN := .venv/Scripts
else
BIN := .venv/bin
endif

PYTHON ?= python
SEUIL ?= 80

.DEFAULT_GOAL := help
.PHONY: help venv install test cov check run build dist-check clean all

help:
	@echo "Cibles disponibles :"
	@echo "  make venv crée l'environnement virtuel .venv"
	@echo "  make install installe les dépendances de développement"
	@echo "  make test lance les tests"
	@echo "  make cov tests + couverture (rapport texte et HTML)"
	@echo "  make check tests + seuil de couverture (SEUIL=$(SEUIL))"
	@echo "  make run lance le programme"
	@echo "  make clean supprime les fichiers générés"
	@echo "  make all install + check"
	@echo "  make build       construit le paquet (dist/*.whl et dist/    *.tar.gz)"
	@echo "  make dist-check  vérifie les métadonnées du paquet"

# Cible fichier : recréée seulement si .venv n'existe pas
.venv:
	$(PYTHON) -m venv .venv

venv: .venv
# Fichier témoin : réinstalle seulement si requirements-dev.txt a changé
.venv/.installed: pyproject.toml | .venv
	$(BIN)/python -m pip install -e ".[dev]"
	PowerShell -NoProfile -Command "New-Item -ItemType File -Force -Path '.venv/.installed' | Out-Null"

install: .venv/.installed

# Tests et couverture
test: install
	$(BIN)/python -m pytest

cov: install
	$(BIN)/python -m pytest --cov=bibliotheque --cov-branch --cov-report=term-missing --cov-report=html

check: install
	$(BIN)/python -m pytest --cov=bibliotheque --cov-branch --cov-fail-under=$(SEUIL)

run: install
	$(BIN)/bibliotheque lister

build: install
	$(BIN)/python -c "import shutil; [shutil.rmtree(d, ignore_errors=True) for d in ('dist', 'build')]"
	$(BIN)/python -m build

dist-check: build
	$(BIN)/python -m twine check dist/*

all: install check

clean:
	$(PYTHON) -c "import shutil, glob; [shutil.rmtree(d, ignore_errors=True) for d in ['.pytest_cache', 'htmlcov', '.tox', '.nox', 'dist', 'build'] + glob.glob('*.egg-info')]"
	$(PYTHON) -c "import shutil, pathlib; [shutil.rmtree(p, ignore_errors=True) for p in pathlib.Path('.').rglob('__pycache__')]; pathlib.Path('.coverage').unlink(missing_ok=True)"