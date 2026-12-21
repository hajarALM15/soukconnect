"""Tests des structures linéaires de SoukConnect."""

import pytest

from soukconnect.file_commandes import (
    FileChainee,
    FileCommandes,
    FileVideError,
)
from soukconnect.pile import Pile, PileVideError


def test_pile_empiler_et_depiler():
    pile = Pile[int]()

    pile.empiler(10)
    pile.empiler(20)

    assert pile.depiler() == 20
    assert pile.depiler() == 10
    assert pile.est_vide()


def test_pile_sommet():
    pile = Pile[int]()
    pile.empiler(10)

    assert pile.sommet() == 10
    assert len(pile) == 1


def test_pile_vide():
    pile = Pile[int]()

    with pytest.raises(PileVideError):
        pile.depiler()

    with pytest.raises(PileVideError):
        pile.sommet()


def test_pile_vider():
    pile = Pile[int]()
    pile.empiler(10)
    pile.empiler(20)

    pile.vider()

    assert pile.est_vide()
    assert len(pile) == 0


def test_file_chainee_enfiler_et_defiler():
    file = FileChainee[int]()

    file.enfiler(10)
    file.enfiler(20)

    assert file.defiler() == 10
    assert file.defiler() == 20
    assert file.est_vide()


def test_file_chainee_tete():
    file = FileChainee[int]()
    file.enfiler(10)

    assert file.tete() == 10
    assert len(file) == 1


def test_file_chainee_vide():
    file = FileChainee[int]()

    with pytest.raises(FileVideError):
        file.defiler()

    with pytest.raises(FileVideError):
        file.tete()


def test_file_chainee_iteration():
    file = FileChainee[int]()

    file.enfiler(10)
    file.enfiler(20)
    file.enfiler(30)

    assert list(file) == [10, 20, 30]


def test_file_commandes_initialement_vide():
    file = FileCommandes()

    assert len(file) == 0
    assert file.consulter() is None


def test_file_commandes_refuse_commande_non_payee():
    file = FileCommandes()

    class FausseCommande:
        statut = None

    commande = FausseCommande()

    with pytest.raises(ValueError):
        file.ajouter(commande)


def test_file_commandes_vide():
    file = FileCommandes()

    with pytest.raises(FileVideError):
        file.prochaine()
