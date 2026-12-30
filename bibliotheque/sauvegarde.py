"""Sauvegarde du catalogue : copie de fichier et empreinte."""

import hashlib
import shutil
from pathlib import Path


def empreinte(chemin: str | Path) -> str:
    """Empreinte SHA-256 du contenu d'un fichier."""
    return hashlib.sha256(Path(chemin).read_bytes()).hexdigest()


def copier(chemin: str | Path, destination: str | Path) -> Path:
    """Copie un fichier, sans passer par un interpréteur de commandes."""
    return Path(shutil.copy2(chemin, destination))
