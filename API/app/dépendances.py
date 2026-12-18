from app.configuration import paramètres_bd
from app.AccèsAuxDonnées.DAO.RestrictionsDAO import RestrictionsDAO
from app.AccèsAuxDonnées.DonnéesMémoire import RestrictionsDonnées
from app.Métier.Services.RestrictionsService import RestrictionsService

_dao_application_restriction = RestrictionsDAO(RestrictionsDonnées.RESTRICTIONS)

def obternir_restriction_dao() -> RestrictionsDAO:
    return _dao_application_restriction

def obtenir_restriction_service() -> RestrictionsService:
    return RestrictionsService(obternir_restriction_dao())