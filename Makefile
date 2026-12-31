# Makefile : automatisation du projet Gestion de bibliothèque
# Utilisation : make <cible> (make seul affiche l'aide)

ifeq ($(OS),Windows_NT)
BIN := .venv/Scripts
else
BIN := .venv/bin
endif

PYTHON ?= python
SEUIL ?= 80
SOURCES = bibliotheque tests

.DEFAULT_GOAL := help

.PHONY: help venv install test cov lint format typecheck security quality workflows check run build dist-check clean all

help:
	@echo "Cibles disponibles :"
	@echo "  make venv       crée l'environnement virtuel .venv"
	@echo "  make install    installe les dépendances de développement"
	@echo "  make test       lance les tests"
	@echo "  make cov        tests + couverture HTML et texte"
	@echo "  make lint       analyse statique avec Ruff"
	@echo "  make format     formate le code et les imports"
	@echo "  make typecheck  vérifie les types avec Mypy"
	@echo "  make security   analyse de sécurité avec Bandit"
	@echo "  make quality    lance tous les contrôles qualité"
	@echo "  make workflows  valide les fichiers GitHub Actions"
	@echo "  make check      quality + tests avec couverture"
	@echo "  make run        lance le programme"
	@echo "  make build      construit le paquet"
	@echo "  make dist-check vérifie les métadonnées du paquet"
	@echo "  make clean      supprime les fichiers générés"
	@echo "  make all        install + check"

.venv:
	$(PYTHON) -m venv .venv

venv: .venv

.venv/.installed: pyproject.toml | .venv
	$(BIN)/python -m pip install -e ".[dev]"
	$(BIN)/python -c "from pathlib import Path; Path('.venv/.installed').touch()"

install: .venv/.installed

test: install
	$(BIN)/python -m pytest

cov: install
	$(BIN)/python -m pytest --cov=bibliotheque --cov-branch --cov-report=term-missing --cov-report=html

lint: install
	$(BIN)/ruff check $(SOURCES)

format: install
	$(BIN)/ruff format $(SOURCES)
	$(BIN)/ruff check --select I --fix $(SOURCES)

typecheck: install
	$(BIN)/mypy

security: install
	$(BIN)/bandit -c pyproject.toml -r bibliotheque -q

workflows: install
	$(BIN)/check-jsonschema --builtin-schema vendor.github-workflows .github/workflows/*.yml
	$(BIN)/check-jsonschema --builtin-schema vendor.dependabot .github/dependabot.yml

quality: install

quality: install
	$(BIN)/ruff check $(SOURCES)
	$(BIN)/ruff format --check $(SOURCES)
	$(BIN)/mypy
	$(BIN)/bandit -c pyproject.toml -r bibliotheque -q

check: quality
	$(BIN)/python -m pytest --cov=bibliotheque --cov-branch --cov-report=xml --cov-fail-under=$(SEUIL)

run: install
	$(BIN)/bibliotheque lister

build: install
	$(BIN)/python -c "import shutil; [shutil.rmtree(d, ignore_errors=True) for d in ('dist', 'build')]"
	$(BIN)/python -m build

dist-check: build
	$(BIN)/python -m twine check dist/*

all: install check

clean:
	$(PYTHON) -c "import shutil, glob; [shutil.rmtree(d, ignore_errors=True) for d in ['.pytest_cache', '.mypy_cache', '.ruff_cache', 'htmlcov', '.tox', '.nox', '.scannerwork', 'dist', 'build'] + glob.glob('*.egg-info')]"
	$(PYTHON) -c "import shutil, pathlib; [shutil.rmtree(p, ignore_errors=True) for p in pathlib.Path('.').rglob('__pycache__')]; [pathlib.Path(p).unlink(missing_ok=True) for p in ['.coverage', 'coverage.xml']]"