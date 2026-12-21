from app.configuration import paramètres_bd, paramètres_jwt
from app.Métier.Contrats.RestrictionsDAOContrat import RestrictionsDAOContrat
from app.AccèsAuxDonnées.DAO.RestrictionsDAOMariaDB import RestrictionsDAOMariaDB
from app.AccèsAuxDonnées.DAO.FabriqueConnexionsMariaDB import FabriqueConnexionsMariaDB
from app.Métier.Services.RestrictionsService import RestrictionsService
from app.Sécurité.ValidateurJetonsJWT import ValidateurJetonsJWT

def obternir_restriction_dao() -> RestrictionsDAOContrat:
    frabrique_connexion = FabriqueConnexionsMariaDB(**paramètres_bd())
    return RestrictionsDAOMariaDB(frabrique_connexion)

def obtenir_restriction_service() -> RestrictionsService:
    return RestrictionsService(obternir_restriction_dao())

def obtenir_validateur() -> ValidateurJetonsJWT:
    return ValidateurJetonsJWT(**paramètres_jwt())