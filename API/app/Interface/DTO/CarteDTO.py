from pydantic import BaseModel, Field, field_validator
from app.Métier.Modèle.Carte import Carte, Type, Rareté, Mot_Clef

class CarteDTO(BaseModel):
    carte: Carte = Field(ge=[])
    id: int = Field(ge=0)
    nom: str = Field(min_length=1)
    type: Type = Field(ge=Type)
    code_identifiant: str = Field(min_length=1)
    rareté: Rareté = Field(ge=Rareté)
    coût: int = Field(ge=0)
    puissance: str = Field(min_length=0)
    mots_clefs: list[Mot_Clef] = Field(ge=list[Mot_Clef])
    texte_effet: str = Field(min_length=0)

    @field_validator("nom")
    @classmethod
    def valider_nom(cls, valeur: str) -> str:
        if not valeur.strip():
            raise ValueError("Le nom ne peut pas être vide ou composé uniquement d'escape.")
        return valeur