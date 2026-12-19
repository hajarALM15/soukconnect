"""Annuler et rétablir les actions du panier : patterns Command et pile LIFO."""

from __future__ import annotations

from typing import Protocol

from soukconnect.panier import Panier
from soukconnect.pile import Pile
from soukconnect.produit import Produit


class Action(Protocol):
    description: str

    def executer(self) -> None: ...

    def annuler(self) -> None: ...


class AjouterArticle:
    def __init__(self, panier: Panier, produit: Produit, quantite: int = 1):
        self.panier, self.produit, self.quantite = panier, produit, quantite
        self.description = f"Ajout de {quantite} × {produit.nom}"

    def executer(self) -> None:
        self.panier.ajouter(self.produit, self.quantite)

    def annuler(self) -> None:
        self.panier.retirer(self.produit, self.quantite)


class RetirerArticle:
    def __init__(self, panier: Panier, produit: Produit, quantite: int | None = None):
        self.panier = panier
        self.produit = produit
        self.quantite = quantite
        self.ancienne_quantite = 0
        self.description = f"Retrait de {produit.nom}"

    def executer(self) -> None:
        self.ancienne_quantite = self.panier.quantite_de(self.produit)
        self.panier.retirer(self.produit, self.quantite)

    def annuler(self) -> None:
        if self.ancienne_quantite > 0:
            self.panier.ajouter(self.produit, self.ancienne_quantite)


class ChangerQuantite:
    def __init__(self, panier: Panier, produit: Produit, nouvelle_quantite: int):
        self.panier = panier
        self.produit = produit
        self.nouvelle_quantite = nouvelle_quantite
        self.ancienne_quantite = 0
        self.description = f"Modification de la quantité de {produit.nom}"

    def executer(self) -> None:
        self.ancienne_quantite = self.panier.quantite_de(self.produit)
        self.panier.changer_quantite(self.produit, self.nouvelle_quantite)

    def annuler(self) -> None:
        if self.ancienne_quantite > 0:
            self.panier.changer_quantite(self.produit, self.ancienne_quantite)


class Historique:
    """Gère l'annulation et le rétablissement des actions du panier."""

    def __init__(self) -> None:
        self._annulables: Pile[Action] = Pile()
        self._retablissables: Pile[Action] = Pile()

    def executer(self, action: Action) -> None:
        action.executer()
        self._annulables.empiler(action)
        self._retablissables.vider()

    def annuler(self) -> None:
        if self._annulables.est_vide():
            return

        action = self._annulables.depiler()
        action.annuler()
        self._retablissables.empiler(action)

    def retablir(self) -> None:
        if self._retablissables.est_vide():
            return

        action = self._retablissables.depiler()
        action.executer()
        self._annulables.empiler(action)

    def peut_annuler(self) -> bool:
        return not self._annulables.est_vide()

    def peut_retablir(self) -> bool:
        return not self._retablissables.est_vide()
