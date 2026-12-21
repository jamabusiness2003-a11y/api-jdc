from pydantic import BaseModel, Field, field_validator
from app.Métier.Modèle.Utilisateur import Utilisateur, Role

class ValidationUtilisateurDTO(BaseModel):
    """
    @field_validator("id", mode="before", check_fields=False)
    @classmethod
    def refuser_booléen_numérique(cls, valeur):
            if isinstance(valeur, bool):
                raise ValueError("Ce champ ne peut pas être vide ou composé uniquement d'espaces.")
            return valeur
    """
    @field_validator("nom", "courriel", "mot_de_passe", mode="before", check_fields=False)
    @classmethod
    def valider_chaîne_non_vide(cls, valeur):
        if isinstance(valeur, str) and not valeur.strip():
            raise ValueError("Ce champ ne peut pas être vide ou composé uniquement d'espaces.")
        return valeur

class UtilisateurDTO(BaseModel):
    id: int = Field(ge=0)
    nom: str = Field(min_length=1)
    courriel: str = Field(min_length=1)
    mot_de_passe: str = Field(min_length=1)
    date_de_creation: str = Field(min_length=1) #à vérifier
    role: Role #à vérifier

    """
    @field_validator("nom")
    @classmethod
    def valider_nom(cls, valeur: str) -> str:
        if not valeur.strip():
            raise ValueError("Le nom ne peut pas être vide ou composé uniquement d'espaces.")
        return valeur

    @field_validator("courriel")
    @classmethod
    def valider_courriel(cls, valeur: str) -> str:
        if not valeur.strip():
            raise ValueError("Le courriel ne peut pas être vide!")
        return valeur

    @field_validator("mot_de_passe")
    @classmethod
    def valider_password(cls, valeur: str) -> str:
        if not valeur.strip():
            raise ValueError("Le mot de passe ne peut pas être vide!")
        return valeur
    """

