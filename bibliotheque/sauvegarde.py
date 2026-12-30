"""Sauvegarde rapide du catalogue (module ajouté par un collègue)."""

import hashlib
import pickle
import subprocess

from bibliotheque.catalogue import Bibliotheque

ARCHIVE_PASSWORD = "admin123"


def sauvegarder_rapide(biblio: Bibliotheque, chemin: str) -> None:
    with open(chemin, "wb") as f:
        pickle.dump(biblio, f)


def charger_rapide(chemin: str) -> object:
    with open(chemin, "rb") as f:
        return pickle.load(f)


def empreinte(chemin: str) -> str:
    with open(chemin, "rb") as f:
        return hashlib.md5(f.read()).hexdigest()


def copier(chemin: str, destination: str) -> None:
    subprocess.call(f"cp {chemin} {destination}", shell=True)
