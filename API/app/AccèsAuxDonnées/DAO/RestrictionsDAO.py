from app.Métier.Modèle.Restriction import Restriction
from typing import Optional
from dataclasses import replace, fields

class RestrictionsDAO:
    def __init__(self, restrictions: list[Restriction] | None = None):
        self.restrictions = restrictions if restrictions is not None else []

    def obtenir_restrictions(self) -> list[Restriction]:
        return self.restrictions

    def obtenir_restriction_par_id(self, restriction_id: int) -> Optional[Restriction]:
        return next(
            (r for r in self.restrictions if r.id == restriction_id), 
            None
        )

    def obtenir_restriction_par_nom(self, nom: str) -> Optional[Restriction]:
        return next(
            (r for r in self.restrictions if r.nom == nom),
            None
        )

    def ajouter_restriction(self, restriction: Restriction) -> Restriction:
        self.restrictions.append(restriction)
        return restriction

    def remplacer_restriction(self, restriction: Restriction) -> Restriction:
        for index, existante in enumerate(self.restrictions):
            if existante.id == restriction.id:
                self.restrictions[index] = restriction
                return restriction
        raise ValueError("Restriction absente du stockage lors du remplacement")

    def modifier_restriction(self, restriction: Restriction) -> Restriction: 
        for index, existante in enumerate(self.restrictions):
            if existante.id == restriction.id:
                modifications = {
                    attribut.name: getattr(restriction, attribut.name)
                    for attribut in fields(Restriction)
                    if getattr(restriction, attribut.name) is not None
                    and attribut.name != "id"
                }
                restriction_modifiée =  replace(
                    existante,
                    **modifications
                )
                self.restrictions[index] = restriction_modifiée
                return restriction_modifiée
        raise ValueError("Restriction absente du stockage lors de la modification")

    def supprimer_restriction(self, restriction_id: int) -> None:
        for index, restriction in enumerate(self.restrictions):
            if restriction.id == restriction_id:
                self.restrictions.pop(index)
                return
        raise ValueError("Station absente du stockage lors de la suppression")

    