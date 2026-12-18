"""Le panier : ce que le client s'apprête à commander."""

from __future__ import annotations

from decimal import Decimal

from soukconnect.client import Client
from soukconnect.produit import ProduitEnStock, verifier_quantite


class LignePanier:
    """Un produit et sa quantité dans le panier."""

    def __init__(self, produit: ProduitEnStock, quantite: int):
        verifier_quantite(quantite)
        self.produit = produit
        self.quantite = quantite

    def sous_total(self) -> Decimal:
        return self.produit.prix * self.quantite

    def __repr__(self) -> str:
        return f"LignePanier({self.produit.sku!r}, quantite={self.quantite})"


class Panier:
    """Le panier d'un client.

    Le panier vérifie la disponibilité mais ne réserve pas le stock :
    la réservation a lieu quand la commande est passée.
    """

    def __init__(self, client: Client):
        self._client = client
        self._lignes: dict[str, LignePanier] = {}

    @property
    def client(self) -> Client:
        return self._client

    @property
    def lignes(self) -> tuple[LignePanier, ...]:
        return tuple(self._lignes.values())

    def quantite_de(self, produit: ProduitEnStock) -> int:
        """Quantité de ce produit dans le panier (0 s'il n'y est pas)."""
        ligne = self._lignes.get(produit.sku)
        return ligne.quantite if ligne else 0

    def ajouter(self, produit: ProduitEnStock, quantite: int = 1) -> None:
        """Ajoute ou cumule ; vérifie la disponibilité du total."""
        verifier_quantite(quantite)

        nouvelle_quantite = self.quantite_de(produit) + quantite
        produit.verifier_disponibilite(nouvelle_quantite)

        if produit.sku in self._lignes:
            self._lignes[produit.sku].quantite = nouvelle_quantite
        else:
            self._lignes[produit.sku] = LignePanier(produit, nouvelle_quantite)

    def retirer(self, produit: ProduitEnStock, quantite: int | None = None) -> None:
        """Retire une quantité ou toute la ligne."""
        if produit.sku not in self._lignes:
            raise KeyError(produit.sku)

        if quantite is None or quantite >= self.quantite_de(produit):
            del self._lignes[produit.sku]
            return

        verifier_quantite(quantite)
        self._lignes[produit.sku].quantite -= quantite

    def changer_quantite(self, produit: ProduitEnStock, quantite: int) -> None:
        """Remplace la quantité d'un produit."""
        if produit.sku not in self._lignes:
            raise KeyError(produit.sku)

        verifier_quantite(quantite)
        produit.verifier_disponibilite(quantite)
        self._lignes[produit.sku].quantite = quantite

    def nombre_articles(self) -> int:
        """Retourne le nombre total d'articles."""
        return sum(ligne.quantite for ligne in self._lignes.values())

    def sous_total(self) -> Decimal:
        """Calcule le prix total des articles."""
        return sum((ligne.sous_total() for ligne in self._lignes.values()), Decimal("0"))

    def est_vide(self) -> bool:
        """Indique si le panier est vide."""
        return len(self._lignes) == 0

    def vider(self) -> None:
        """Supprime toutes les lignes du panier."""
        self._lignes.clear()
