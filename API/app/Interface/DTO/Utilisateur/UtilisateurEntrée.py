from app.Interface.DTO.Utilisateur.UtilisateurDTO import UtilisateurDTO
from pydantic import BaseModel, Field, field_validator
from app.Métier.Modèle.Utilisateur import Role

"""
class UtilisateurEntree(UtilisateurDTO):
    pass
"""

class UtilisateurEntree(BaseModel):
    id: int
    nom: str = Field(min_length=1)
    courriel: str = Field(min_length=1)
    mot_de_passe: str = Field(min_length=1)
    date_de_creation: str = Field(min_length=1)
    role: Role

    @field_validator("nom")
    @classmethod
    def valider_nom(cls, valeur: str) -> str:
        if not valeur.strip():
            raise ValueError("Le nom ne peut pas être vide ou composé uniquement d'espaces.")
        return valeur