from app.Interface.DTO.Restriction.RestrictionDTO import RestrictionDTO
from typing import Optional
from pydantic import BaseModel, Field, field_validator

class RestrictionEntrée(RestrictionDTO):
    pass

class RestrictionEntréeMiseÀJour(BaseModel):
    nom: Optional[str] = Field(default=None, min_length=1)
    description: Optional[str] = Field(default=None, min_length=10)

    @field_validator("nom")
    @classmethod
    def valider_nom(cls, valeur: Optional[str]) -> Optional[str]:
        if valeur is not None and not valeur.strip():
            raise ValueError("Le nom ne peut pas être vide ou composé uniquement d'espaces.")
        return valeur

    @field_validator("description")
    @classmethod
    def valider_description(cls, valeur: Optional[str]) -> Optional[str]:
        if valeur is not None and not valeur.strip():
            raise ValueError("La description ne peut pas être vide ou composée uniquement d'espaces.")
        return valeur

    