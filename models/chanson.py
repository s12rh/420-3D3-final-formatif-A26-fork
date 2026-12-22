from abc import ABC, abstractmethod
from composant import ComposantAudio

# ============================================================
# CHANSON — feuille (Leaf)
# ============================================================

class Chanson(ComposantAudio):
    def __init__(self, titre: str, artiste: str, duree: float):
        self._titre   = titre
        self._artiste = artiste
        self._duree   = duree   # en secondes

    @property
    def titre(self) -> str:
        return self._titre

    @property
    def artiste(self) -> str:
        return self._artiste

    def duree_totale(self) -> float:
        return self._duree

    def nombre_pistes(self) -> int:
        return 1

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        mins, secs = divmod(int(self._duree), 60)
        print(f"{prefix}🎵 {self._titre} — {self._artiste}  ({mins}:{secs:02d})")
