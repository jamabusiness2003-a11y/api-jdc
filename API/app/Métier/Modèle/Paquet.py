from dataclasses import dataclass, field
from math import isfinite
from app.Métier.Modèle.Carte import Carte

class Visibilité(str, Enum):
    priv = "Privée"
    pub = "Publique"

@dataclass
class Paquet:
    id: int
    nom: str
    visibilité: Visibilité
    cartes: list[Carte] = field(default_factory=list)

    def __post_init__(self) -> None:
        if not isinstance(self.nom, str) or not self.nom.strip():
            raise ValueError("Le nom du paquet ne peut pas être vide.")
        if not isinstance(self.visibilité, Visibilité) or not self.visibilité.strip():
            raise ValueError("La visibilité du paquet ne peut pas être vide.")
        # faut-il isinstance de carte?

    """
    à voir plus tard
    @property
        def nb_velos_disponibles(self) -> int:
            return len(self.vélos)
    
    """
    