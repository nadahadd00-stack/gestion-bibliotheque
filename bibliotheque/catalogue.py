from bibliotheque.livre import Livre


class Bibliotheque:
    """Catalogue de livres."""

    def __init__(self) -> None:
        self._livres: list[Livre] = []

    def ajouter(self, livre: Livre) -> None:
        self._livres.append(livre)

    def livres_disponibles(self) -> list[Livre]:
        return [livre for livre in self._livres if livre.disponible]

    def rechercher_par_isbn(self, isbn: str) -> Livre | None:
        for livre in self._livres:
            if livre.isbn == isbn:
                return livre
        return None

    def rechercher_par_auteur(self, auteur: str) -> list[Livre]:
        return [livre for livre in self._livres if livre.auteur.lower() == auteur.lower()]

    def nombre_disponibles(self) -> int:
        return len(self.livres_disponibles())

    def nombre_empruntes(self) -> int:
        return len(self._livres) - self.nombre_disponibles()

    def trier_par_titre(self, inverse: bool = False) -> list[Livre]:
        return sorted(
            self._livres,
            key=lambda livre: livre.titre,
            reverse=inverse,
        )

    def supprimer(self, isbn: str) -> bool:
        livre = self.rechercher_par_isbn(isbn)
        if livre is None:
            return False
        self._livres.remove(livre)
        return True

    def titre_de(self, isbn: str) -> str:
        """Titre du livre d'ISBN donné ; lève KeyError si l'ISBN est inconnu."""
        livre = self.rechercher_par_isbn(isbn)

        if livre is None:
            raise KeyError(isbn)

        return livre.titre

    @property
    def livres(self) -> list[Livre]:
        return list(self._livres)

    def __len__(self) -> int:
        return len(self._livres)

    def rechercher_par_titre(self, mot: str) -> list[Livre]:
        mot = mot.lower()
        return [livre for livre in self._livres if mot in livre.titre.lower()]
