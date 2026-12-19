from pydantic import ConfigDict, Field, model_validator
from API.app.Interface.DTO.Utilisateur.UtilisateurDTO import ValidationUtilisateurDTO
from API.app.Interface.ModèlesRéponses.UtilisateursRéponse import Role


class UtilisateurModification(ValidationUtilisateurDTO):
    model_config = ConfigDict(extra="forbid")

    nom: str | None = Field(default=None, min_length=1)
    courriel: str | None = Field(default=None, min_length=1)
    mot_de_passe: str | None = Field(default=None, min_length=8)
    date_de_creation: str | None = Field(default=None, min_length=8)
    role: Role | None = Field(default=None)

    @model_validator(mode="before")
    @classmethod
    def valider_modifications(cls, données):
        if isinstance(données, dict):
            if not données:
                raise ValueError("Un champ ne peut pas être vide")
            if any(valeur is None for valeur in données.values()):
                raise ValueError("Une propriété fournie ne peut pas être nulle")
        return données