"""Exceptions métier de SoukConnect.

Une exception métier porte un nom qui parle au métier (StockInsuffisantError)
plutôt qu'une erreur technique générique (ValueError).
"""


class ErreurSoukConnectError(Exception):
    """Racine de toutes les erreurs métier du projet."""


class PaiementRefuseError(ErreurSoukConnectError):
    """Paiement refusé par le moyen de paiement."""


class StockInsuffisantError(ErreurSoukConnectError):
    """La quantité demandée dépasse le stock disponible."""

    def __init__(self, sku: str, demande: int, disponible: int):
        super().__init__(
            f"Stock insuffisant pour {sku} : {demande} demandé(s), {disponible} disponible(s)"
        )
        self.sku = sku
        self.demande = demande
        self.disponible = disponible


class QuantiteInvalideError(ErreurSoukConnectError):
    """Une quantité doit être un entier strictement positif."""


class PanierVideError(ErreurSoukConnectError):
    """On ne peut pas commander un panier vide."""


class TransitionInterditeError(ErreurSoukConnectError):
    """Le statut actuel de la commande n'autorise pas cette action."""


class CodePromoInvalideError(ErreurSoukConnectError):
    """Code promotionnel invalide ou expiré."""


class ListeFavorisPleineError(ErreurSoukConnectError):
    """La liste de favoris ne peut pas contenir plus de 50 produits."""
