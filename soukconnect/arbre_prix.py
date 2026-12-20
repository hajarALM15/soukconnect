"""Arbre binaire de recherche (ABR) des produits, ordonné par prix."""

from __future__ import annotations

from collections import deque
from decimal import Decimal

from soukconnect.produit import Produit


class _Noeud:
    """Un nœud de l'arbre contenant tous les produits au même prix."""

    __slots__ = ("droite", "gauche", "prix", "produits")

    def __init__(self, produit: Produit):
        self.prix: Decimal = produit.prix
        self.produits: list[Produit] = [produit]
        self.gauche: _Noeud | None = None
        self.droite: _Noeud | None = None


class ArbrePrix:
    """Arbre binaire de recherche des produits, ordonné par prix."""

    def __init__(self):
        self._racine: _Noeud | None = None
        self._taille = 0

    def inserer(self, produit: Produit) -> None:
        """Insère un produit en conservant l'ordre des prix."""
        nouveau = _Noeud(produit)

        if self._racine is None:
            self._racine = nouveau
            self._taille += 1
            return

        noeud = self._racine

        while True:
            if produit.prix < noeud.prix:
                if noeud.gauche is None:
                    noeud.gauche = nouveau
                    break
                noeud = noeud.gauche

            elif produit.prix > noeud.prix:
                if noeud.droite is None:
                    noeud.droite = nouveau
                    break
                noeud = noeud.droite

            else:
                noeud.produits.append(produit)
                break

        self._taille += 1

    def rechercher_intervalle(self, prix_min: Decimal, prix_max: Decimal) -> list[Produit]:
        """Retourne les produits dans l'intervalle, triés par prix."""
        resultat = []
        pile = []
        noeud = self._racine

        while pile or noeud is not None:
            while noeud is not None:
                if noeud.prix >= prix_min:
                    pile.append(noeud)
                    noeud = noeud.gauche
                else:
                    noeud = noeud.droite

            if not pile:
                break

            noeud = pile.pop()

            if noeud.prix > prix_max:
                noeud = None
                continue

            resultat.extend(noeud.produits)
            noeud = noeud.droite

        return resultat

    def minimum(self) -> Decimal | None:
        """Retourne le plus petit prix, ou None si l'arbre est vide."""
        noeud = self._racine

        if noeud is None:
            return None

        while noeud.gauche is not None:
            noeud = noeud.gauche

        return noeud.prix

    def maximum(self) -> Decimal | None:
        """Retourne le plus grand prix, ou None si l'arbre est vide."""
        noeud = self._racine

        if noeud is None:
            return None

        while noeud.droite is not None:
            noeud = noeud.droite

        return noeud.prix

    def hauteur(self) -> int:
        """Retourne la hauteur de l'arbre (arbre vide = 0)."""
        if self._racine is None:
            return 0

        hauteur = 0
        file = deque([(self._racine, 1)])

        while file:
            noeud, niveau = file.popleft()
            hauteur = max(hauteur, niveau)

            if noeud.gauche is not None:
                file.append((noeud.gauche, niveau + 1))

            if noeud.droite is not None:
                file.append((noeud.droite, niveau + 1))

        return hauteur

    def __len__(self) -> int:
        """Nombre total de produits insérés."""
        return self._taille


def filtrer_lineaire(
    produits: list[Produit],
    prix_min: Decimal,
    prix_max: Decimal,
) -> list[Produit]:
    """Filtre les produits par prix puis les trie par ordre croissant."""
    return sorted(
        (p for p in produits if prix_min <= p.prix <= prix_max),
        key=lambda p: p.prix,
    )
