from pydantic import BaseModel, Field, field_validator
from app.Métier.Modèle.Utilisateur import Utilisateur, Role

class UtilisateurDTO(BaseModel):
    id: int = Field(ge=0)
    nom: str = Field(min_length=1)
    courriel: str = Field(min_length=1)
    mot_de_passe: str = Field(min_length=1)
    date_de_creation: str = Field(min_length=1) #à vérifier
    role: Role = Field(ge=[]) #à vérifier

    @field_validator("nom")
    @classmethod
    def valider_nom(cls, valeur: str) -> str:
        if not valeur.strip():
            raise ValueError("Le nom ne peut pas être vide ou composé uniquemenet d'escape.")
        return valeur

    #faire pour aussi id,, courriel, mot de passe, date de création, role aussi?
    

