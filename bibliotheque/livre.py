import os
class Livre:
    """Un livre du catalogue."""

    def __init__(self, isbn: str, titre: str, auteur: str) -> None:
        self.isbn = isbn
        self.titre = titre
        self.auteur = auteur
        self.disponible = True

    def emprunter(self) -> None:
        if not self.disponible:
            raise ValueError(f"Livre déjà emprunté : {self.titre}")
        self.disponible = False

    def rendre(self) -> None:
        self.disponible = True

    def __str__(self) -> str:
        marque = "+" if self.disponible else "-"
        return f"[{marque}] {self.titre} par {self.auteur} (ISBN {self.isbn})"
