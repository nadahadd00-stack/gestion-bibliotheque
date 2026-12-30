import csv
from pathlib import Path

from bibliotheque.catalogue import Bibliotheque


def exporter_csv(biblio: Bibliotheque, chemin: str | Path) -> None:
    """Exporte le catalogue dans un fichier CSV."""
    with open(chemin, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["isbn", "titre", "auteur", "disponible"])

        for livre in biblio.livres:
            writer.writerow(
                [
                    livre.isbn,
                    livre.titre,
                    livre.auteur,
                    livre.disponible,
                ]
            )
