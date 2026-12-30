import json
from pathlib import Path

from bibliotheque.catalogue import Bibliotheque
from bibliotheque.livre import Livre


def sauvegarder_json(biblio: Bibliotheque, chemin: str | Path) -> None:
    """Ecrit le catalogue dans un fichier JSON."""
    donnees = [
        {
            "isbn": livre.isbn,
            "titre": livre.titre,
            "auteur": livre.auteur,
            "disponible": livre.disponible,
        }
        for livre in biblio.livres
    ]

    with open(chemin, "w", encoding="utf-8") as f:
        json.dump(donnees, f, ensure_ascii=False, indent=2)


def charger_json(chemin: str | Path) -> Bibliotheque:
    """Relit un catalogue depuis un fichier JSON."""
    biblio = Bibliotheque()

    with open(chemin, encoding="utf-8") as f:
        for d in json.load(f):
            livre = Livre(d["isbn"], d["titre"], d["auteur"])
            livre.disponible = d["disponible"]
            biblio.ajouter(livre)

    return biblio
