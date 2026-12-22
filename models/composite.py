from abc import ABC, abstractmethod
from composant import ComposantAudio
from musique import Musique
# ============================================================
# COMPOSITE — classe de base des composites (Composite)
# ============================================================

class Composite(ComposantAudio):
    """Factorise _enfants, ajouter() et la délégation aux enfants."""

    def __init__(self):
        self._enfants: list[ComposantAudio] = []

    def ajouter(self, composant: ComposantAudio) -> None:
        self._enfants.append(composant)

    def duree_totale(self) -> float:
        return sum(e.duree_totale() for e in self._enfants)

    def nombre_pistes(self) -> int:
        return sum(e.nombre_pistes() for e in self._enfants)

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        mins, secs = divmod(int(self.duree_totale()), 60)
        print(f"{prefix}📋 {self.__class__.__name__}  ({mins}:{secs:02d} / {self.nombre_pistes()} pistes)")
        for e in self._enfants:
            e.afficher(indent + 1)