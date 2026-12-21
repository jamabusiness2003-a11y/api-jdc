from pydantic import ConfigDict, Field, model_validator
from app.Interface.DTO.Carte.CarteDTO import ValidationCarteDTO
from app.Métier.Modèle.Carte import Type, Rareté, Mot_Clef


class CarteModification(ValidationCarteDTO):
    model_config = ConfigDict(extra="forbid")

    nom: str | None = Field(default=None, min_length=1)
    type: Type | None = Field(default=None)
    code_identifiant: str | None = Field(default=None, min_length=1)
    rareté: Rareté | None = Field(default=None)
    coût: int | None = Field(default=None, ge=0, strict=True)
    puissance: str | None = Field(default=None, min_length=0)
    mots_clefs: list[Mot_Clef] | None = Field(default=None)
    texte_effet: str | None = Field(default=None, min_length=0)

    @model_validator(mode="before")
    @classmethod
    def valider_modifications(cls, données):
        if isinstance(données, dict):
            if not données:
                raise ValueError("Au moins une propriété doit être fournie")
            if any(valeur is None for valeur in données.values()):
                raise ValueError("Une propriété fournie ne peut pas être nulle")
        return données