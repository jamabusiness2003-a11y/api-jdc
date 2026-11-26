from dataclasses import dataclass, field
from app.Métier.Modèle.Carte import Carte

@dataclass
class Restriction:
    id: int
    nom: str
    description: str
    cartes: list[Carte] = field(default_factory=list)

    def __post_init__(self) -> None:
        if not isinstance(self.nom, str) or not self.nom.strip():
            raise ValueError("Le nom de la restriction ne peut pas être vide.")
        if not isinstance(self.description, str) or not self.description.strip():
            raise ValueError("La description de la restriction ne peut pas être vide.")


    @property
    def nb_cartes_disponible(self) -> int:
        return len(self.cartes)