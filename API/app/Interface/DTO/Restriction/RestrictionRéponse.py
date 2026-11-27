from pydantic import BaseModel, Field, field_validator
from app.Interface.DTO.Restriction.RestrictionDTO import RestrictionDTO

class RestrictionRéponse(RestrictionDTO):
    nb_cartes_disponible: int = Field(ge=0)

    @field_validator("nb_cartes_disponible", mode="before")
    @classmethod
    def refuser_booléen_disponibilité(cls, valeur) -> int:
        if isinstance(valeur, bool):
            raise ValueError("La disponibilité doit être un entier, pas un booléen.")
        return valeur