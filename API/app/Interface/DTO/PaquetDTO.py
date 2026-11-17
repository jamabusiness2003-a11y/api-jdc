from pydantic import BaseModel, Field, field_validator
from app.Métier.Modèle.Paquet import Paquet, Visibilité
from app.Métier.Modèle.Carte import Carte

class PaquetDTO(BaseModel):
    id: int = Field(ge=0)
    nom: str = Field(min_length=1)
    visibilité: Visibilité = Field(ge=Visibilité)
    carte: Carte = Field(ge=[])

    @field_validator("nom")
    @classmethod
    def valider_nom(cls, valeur: str) -> str:
        if not valeur.strip():
            raise ValueError("Le nom ne peut pas être vide ou composé uniquement d'escape.")
        return valeur