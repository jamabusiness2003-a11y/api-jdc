from pydantic import BaseModel, Field, field_validator
from app.Métier.Modèle.Carte import Carte, Type, Rareté, Mot_Clef


class ValidationCarteDTO(BaseModel):

    @field_validator("id", "coût", mode="before", check_fields=False)
    @classmethod
    def refuser_booléen_numérique(cls, valeur):
        if isinstance(valeur, bool):
            raise ValueError("Une valeur booléenne ne constitue pas une valeur numérique valide.")
        return valeur

    @field_validator("nom", "code_identifiant", mode="before", check_fields=False)
    @classmethod
    def valider_chaîne_non_vide(cls, valeur):
        if isinstance(valeur, str) and not valeur.strip():
            raise ValueError("Ce champ ne peut pas être vide ou composé uniquement d'espaces.")
        return valeur


class CarteDTO(ValidationCarteDTO):
    id: int = Field(ge=0)
    nom: str = Field(min_length=1)
    type: Type
    code_identifiant: str = Field(min_length=1)
    rareté: Rareté
    coût: int = Field(ge=0)
    puissance: str = Field(min_length=0)
    mots_clefs: list[Mot_Clef] = Field(default_factory=list)
    texte_effet: str = Field(min_length=0)