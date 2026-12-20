"""Kata TDD du TP6 : tests écrits un par un, AVANT le code (rouge, vert, refactoring)."""

from datetime import date
from decimal import Decimal

import pytest

from soukconnect.code_promo import CodePromo, CodePromoInvalideError, RemiseCodePromo
from soukconnect.commande import Commande
from soukconnect.panier import Panier

AUJOURD_HUI = date(2026, 3, 15)


# 1. Le cas le plus simple
def test_remise_de_10_pourcent_sur_200_dh():
    assert CodePromo("BIENVENUE", 10).remise(Decimal("200"), AUJOURD_HUI) == Decimal("20.00")


# 2. L'arrondi au centime
def test_la_remise_est_arrondie_au_centime():
    assert CodePromo("BIENVENUE", 10).remise(Decimal("149.95"), AUJOURD_HUI) == Decimal("15.00")


# 3. La saisie du client est normalisée
def test_le_code_est_normalise_en_majuscules():
    assert CodePromo("  ramadan15 ", 15).code == "RAMADAN15"


# 4. Les cas d'erreur à la création
@pytest.mark.parametrize("pourcentage", [0, 51, -5])
def test_un_pourcentage_hors_limites_est_refuse(pourcentage):
    with pytest.raises(ValueError):
        CodePromo("PROMO", pourcentage)


@pytest.mark.parametrize("code", ["AB", "PROMO-10!", "UN CODE", ""])
def test_un_code_mal_forme_est_refuse(code):
    with pytest.raises(ValueError):
        CodePromo(code, 10)


# 5. La date d'expiration (bornes comprises)
def test_un_code_expire_est_refuse():
    code = CodePromo("RAMADAN15", 15, expire_le=date(2026, 3, 14))
    with pytest.raises(CodePromoInvalideError, match="expiré"):
        code.remise(Decimal("300"), AUJOURD_HUI)


def test_le_dernier_jour_le_code_est_encore_valide():
    code = CodePromo("RAMADAN15", 15, expire_le=AUJOURD_HUI)
    assert code.remise(Decimal("300"), AUJOURD_HUI) == Decimal("45.00")


# 6. Le montant minimum d'achat


def test_un_code_sans_minimum_est_valide():
    code = CodePromo("BIENVENUE", 10)
    assert code.remise(Decimal("100"), AUJOURD_HUI) == Decimal("10.00")


def test_un_code_avec_minimum_est_valide():
    code = CodePromo("RAMADAN15", 15, montant_minimum=Decimal("100"))
    assert code.remise(Decimal("200"), AUJOURD_HUI) == Decimal("30.00")


def test_un_achat_inferieur_au_minimum_est_refuse():
    code = CodePromo("RAMADAN15", 15, montant_minimum=Decimal("100"))

    with pytest.raises(CodePromoInvalideError, match="minimum"):
        code.remise(Decimal("50"), AUJOURD_HUI)


def test_code_promo_sintegre_avec_une_commande(youssef, huile):
    panier = Panier(youssef)
    panier.ajouter(huile, 2)

    code = CodePromo("RAMADAN10", 10)
    politique = RemiseCodePromo(code, AUJOURD_HUI)

    commande = Commande.depuis_panier(panier, politique)

    assert commande.sous_total() == Decimal("269.82")
