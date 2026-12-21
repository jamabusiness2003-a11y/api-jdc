from dataclasses import dataclass, field
from math import isfinite
from enum import Enum
from app.Métier.Modèle.Carte import Carte

class Visibilité(str, Enum):
    PRIV = "Privée"
    PUB = "Publique"

@dataclass
class Paquet:
    id: int
    nom: str
    visibilité: Visibilité
    cartes: list[Carte] = field(default_factory=list)

    def __post_init__(self) -> None:
        if not isinstance(self.nom, str) or not self.nom.strip():
            raise ValueError("Le nom du paquet ne peut pas être vide.")
        if not isinstance(self.visibilité, Visibilité):
            raise ValueError("La visibilité du paquet ne peut pas être vide.")
        if not self.cartes:
            raise ValueError("Un paquet doit contenir au moins une carte.")
        if self.id < 0:
            raise ValueError("L'identifiant doit être >= 0.")

    """
    à voir plus tard
    @property
        def nb_velos_disponibles(self) -> int:
            return len(self.vélos)
    
    """
    