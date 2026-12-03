from dataclasses import replace
from typing import Optional
from app.AccèsAuxDonnées.DAO.RestrictionsDAO import RestrictionsDAO
from app.Métier.Modèle.Restriction import Restriction
from app.Métier.Exceptions.RestrictionsExceptions import (
    RestrictionInexistantException,
    IdentifiantRestrictionExistantException,
    NomRestrictionExistantException,
    RestrictionContenantDesCartesException
)

class RestrictionsService:
    def __init__(self, restrictions_dao: Optional[RestrictionsDAO] = None):
        self.restrictions_dao = restrictions_dao if restrictions_dao is not None else RestrictionsDAO()

    def lister_restrictions(self) -> list[Restriction]:
        return self.restrictions_dao.obtenir_restrictions()

    def obtenir_restriction(self, restriction_id: int) -> Restriction:
        restriction = self.restrictions_dao.obtenir_restriction_par_id(restriction_id)
        if restriction is None:
            raise RestrictionInexistantException("Restriction inexistante")
        return restriction

    def créer_restriction(self, restriction: Restriction) -> Restriction:
        if self.restrictions_dao.obtenir_restriction_par_id(restriction.id) is not None:
            raise IdentifiantRestrictionExistantException(
                "Une restriction avec cet identifiant existe déjà"
            ) 
        if self.restrictions_dao.obtenir_restriction_par_nom(restriction.nom) is not None:
            raise NomRestrictionExistantException("Une restriction avec ce nom existe déjà")
        return self.restrictions_dao.ajouter_restriction(restriction)

    def remplacer_restriction(self, restriction_id: int, restriction: Restriction) -> tuple[Restriction, bool]:
        restriction = replace(restriction, id=restriction_id)
        homonyme = self.restrictions_dao.obtenir_restriction_par_nom(restriction.nom)
        if homonyme is not None and homonyme.id != restriction_id:
            raise NomRestrictionExistantException(
                "Une restriction avec ce nom existe déjà"
            )
        existante = self.restrictions_dao.obtenir_restriction_par_id(restriction_id)
        if existante is not None and existante.nb_cartes_disponible > 0:
            raise RestrictionContenantDesCartesException(
                "Impossible de remplacer une restriction contenant des cartes"
            )
        if existante is None:
            return self.restrictions_dao.ajouter_restriction(restriction), True
        return self.restrictions_dao.remplacer_restriction(restriction), False

    def modifier_restriction(self, restriction_id: int, modifications: dict) -> Restriction:
        existante = self.restrictions_dao.obtenir_restriction_par_id(restriction_id)
        if existante is None:
            raise RestrictionInexistantException("Restriction inexistante")
        restriction_modifiée = replace(existante, **modifications)
        homonyme = self.restrictions_dao.obtenir_restriction_par_nom(restriction_modifiée.nom)
        if homonyme is not None and homonyme.id != restriction_id:
            raise NomRestrictionExistantException(
                "Une restriction avec ce nom existe déjà."
            )
        return self.restrictions_dao.modifier_restriction(restriction_modifiée)

    def retirer_restriction(self, restriction_id: int) -> None:
        restriction = self.obtenir_restriction(restriction_id)
        if restriction is not None and restriction.nb_cartes_disponible > 0:
            raise RestrictionContenantDesCartesException(
                "Impossible de supprimer une restriction contenant des cartes"
            )
        self.restrictions_dao.supprimer_restriction(restriction_id)