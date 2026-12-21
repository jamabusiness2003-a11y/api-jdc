from pydantic import BaseModel, Field, field_validator
from app.Métier.Modèle.Paquet import Paquet, Visibilité
from app.Métier.Modèle.Carte import Carte

class PaquetDTO(BaseModel):
    #ge signifie “greater than or equal to”
    id: int = Field(ge=0)
    nom: str = Field(min_length=1)
    visibilité: Visibilité 
    cartes: list[Carte] = Field(min_length=1)

    @field_validator("nom")
    @classmethod
    def valider_nom(cls, valeur: str) -> str:
        if not valeur.strip():
            raise ValueError("Le nom ne peut pas être vide ou composé uniquement d'escape.")
        return valeur
    
    @field_validator("cartes")
    @classmethod
    def valider_carte(cls, valeur: list[Carte]) -> list[Carte]:
        if not valeur:
            raise ValueError("Un paquet doit contenir au moins une carte.")
        return valeur