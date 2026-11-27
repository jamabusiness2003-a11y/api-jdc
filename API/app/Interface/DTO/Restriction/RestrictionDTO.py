from pydantic import BaseModel, Field, field_validator

class RestrictionDTO(BaseModel):
    id: int
    nom: str = Field(min_length=1)
    description: str = Field(min_length=10)

    @field_validator("nom")
    @classmethod
    def valider_nom(cls, valeur: str) -> str:
        if not valeur.strip():
            raise ValueError("Le nom ne peut pas être vide ou composé uniquement d'espaces.")
        return valeur
    
    @field_validator("description")
    @classmethod
    def valider_description(cls, valeur: str) -> str:
        if not valeur.strip():
            raise ValueError("La description ne peut pas être vide ou composé uniquement d'espaces.")
        return valeur
    