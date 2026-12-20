"""Gestion des codes promotionnels."""

import re
from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from soukconnect.exceptions import CodePromoInvalideError
from soukconnect.outils import arrondir
from soukconnect.remise import PolitiqueRemise


@dataclass(frozen=True)
class CodePromo:
    code: str
    pourcentage: int
    expire_le: date | None = None
    montant_minimum: Decimal = Decimal("0")

    def __post_init__(self):
        code_normalise = self.code.strip().upper()
        object.__setattr__(self, "code", code_normalise)

        if not 1 <= self.pourcentage <= 50:
            raise ValueError("Le pourcentage doit être entre 1 et 50.")

        if not 4 <= len(self.code) <= 20:
            raise ValueError("Le code doit contenir entre 4 et 20 caractères.")

        if not re.fullmatch(r"[A-Z0-9]+", self.code):
            raise ValueError("Le code doit contenir uniquement des lettres et chiffres.")

    def remise(self, sous_total: Decimal, aujourd_hui: date) -> Decimal:
        if self.expire_le is not None and aujourd_hui > self.expire_le:
            raise CodePromoInvalideError("Ce code promotionnel est expiré.")

        if sous_total < self.montant_minimum:
            raise CodePromoInvalideError(
                f"Le montant minimum requis est de {self.montant_minimum} DH."
            )

        montant_remise = sous_total * Decimal(self.pourcentage) / Decimal("100")
        return arrondir(montant_remise)


@dataclass(frozen=True)
class RemiseCodePromo(PolitiqueRemise):
    code: CodePromo
    aujourd_hui: date

    def appliquer(self, montant: Decimal) -> Decimal:
        montant_remise = self.code.remise(montant, self.aujourd_hui)
        return arrondir(montant - montant_remise)
