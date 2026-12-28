"""Tests du bus d'événements."""

from soukconnect.evenements import Evenements


def test_abonner_et_publier_un_evenement() -> None:
    evenements = Evenements()
    donnees_recues = []

    evenements.abonner("produit_cree", donnees_recues.append)
    evenements.publier("produit_cree", {"nom": "Tajine"})

    assert donnees_recues == [{"nom": "Tajine"}]


def test_plusieurs_abonnes_recoivent_le_meme_evenement() -> None:
    evenements = Evenements()
    resultats = []

    evenements.abonner("commande_creee", lambda donnee: resultats.append(donnee))
    evenements.abonner("commande_creee", lambda donnee: resultats.append(donnee))

    evenements.publier("commande_creee", "CMD-001")

    assert resultats == ["CMD-001", "CMD-001"]


def test_publier_sans_abonne_ne_provoque_pas_erreur() -> None:
    evenements = Evenements()

    evenements.publier("evenement_inconnu", "test")

    assert evenements._abonnes == {}
