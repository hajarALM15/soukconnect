"""Bus d'événements minimal : le pattern Observer."""

from collections.abc import Callable
from typing import Any

Abonne = Callable[[Any], None]


class Evenements:
    """Permet aux composants de communiquer par événements."""

    def __init__(self) -> None:
        self._abonnes: dict[str, list[Abonne]] = {}

    def abonner(self, nom: str, fonction: Abonne) -> None:
        """Enregistre une fonction pour un événement."""
        self._abonnes.setdefault(nom, []).append(fonction)

    def publier(self, nom: str, donnee: Any) -> None:
        """Publie un événement à tous ses abonnés."""
        for fonction in self._abonnes.get(nom, []):
            fonction(donnee)
