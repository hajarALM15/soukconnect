"""Recherche de produits par mots-clés avec un index inversé."""

from soukconnect.outils import mots_normalises
from soukconnect.produit import Produit

# Mots courants ignorés pendant la recherche.
MOTS_IGNORES = {
    "de",
    "la",
    "le",
    "les",
    "du",
    "des",
    "un",
    "une",
    "et",
    "a",
    "au",
    "aux",
    "en",
    "d",
}


class IndexTexte:
    """Index inversé permettant de rechercher des produits par mots-clés."""

    def __init__(self) -> None:
        self._index: dict[str, set[str]] = {}
        self._produits: dict[str, Produit] = {}

    def indexer(self, produit: Produit) -> None:
        """Associe chaque mot du nom du produit à son SKU."""
        sku = produit.sku

        # Retirer les anciennes associations si le produit est réindexé.
        ancien = self._produits.get(sku)
        if ancien is not None:
            anciens_mots = set(mots_normalises(ancien.nom)) - MOTS_IGNORES
            for mot in anciens_mots:
                self._index[mot].discard(sku)
                if not self._index[mot]:
                    del self._index[mot]

        self._produits[sku] = produit

        mots = set(mots_normalises(produit.nom)) - MOTS_IGNORES
        for mot in mots:
            self._index.setdefault(mot, set()).add(sku)

    def rechercher(self, requete: str) -> list[Produit]:
        """Renvoie les produits contenant tous les mots de la requête."""
        mots = list(
            dict.fromkeys(mot for mot in mots_normalises(requete) if mot not in MOTS_IGNORES)
        )

        # Une requête vide ou composée uniquement de mots ignorés.
        if not mots:
            return []

        ensembles = [self._index.get(mot, set()) for mot in mots]

        # Un mot absent signifie qu'aucun produit ne correspond.
        if any(not ensemble for ensemble in ensembles):
            return []

        correspondances = set.intersection(*ensembles)

        resultats = [self._produits[sku] for sku in correspondances]

        return sorted(resultats, key=lambda produit: (produit.nom.casefold(), produit.sku))
