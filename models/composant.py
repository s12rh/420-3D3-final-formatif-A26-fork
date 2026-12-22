from abc import ABC, abstractmethod

# ============================================================
# COMPOSITE — interface commune (Component)
# ============================================================

class ComposantAudio(ABC):
    """Interface commune à tous les éléments du système musical."""

    @abstractmethod
    def duree_totale(self) -> float:
        pass

    @abstractmethod
    def nombre_pistes(self) -> int:
        pass

    @abstractmethod
    def afficher(self, indent: int = 0) -> None:
        pass
