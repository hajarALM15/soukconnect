"""Gestion de la liste de favoris des clients."""

from soukconnect.exceptions import ListeFavorisPleineError
from soukconnect.produit import Produit

TAILLE_MAXIMALE = 50


class ListeFavoris:
    """Liste de produits favoris avec un maximum de 50 produits."""

    def __init__(self) -> None:
        self._produits: dict[str, Produit] = {}

    def ajouter(self, produit: Produit) -> bool:
        """Ajoute un produit. Renvoie False s'il est déjà présent."""
        if produit.sku in self._produits:
            return False

        if len(self._produits) >= TAILLE_MAXIMALE:
            raise ListeFavorisPleineError(
                "La liste de favoris ne peut pas contenir plus de 50 produits."
            )

        self._produits[produit.sku] = produit
        return True

    def retirer(self, produit: Produit) -> None:
        """Retire un produit de la liste s'il est présent."""
        self._produits.pop(produit.sku, None)

    def produits(self) -> list[Produit]:
        """Renvoie les produits dans leur ordre d'ajout."""
        return list(self._produits.values())

    def __contains__(self, produit: object) -> bool:
        """Permet d'utiliser : produit in favoris."""
        if not isinstance(produit, Produit):
            return False
        return produit.sku in self._produits
