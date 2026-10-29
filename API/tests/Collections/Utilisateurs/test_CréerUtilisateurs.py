# from app.Interface.ModèlesRéponses.UtilisateursRéponse import UtilisateurBase, Role
# from app.main import app
# from fastapi.testclient import TestClient
# from pytest_bdd import scenarios, given, when
# from pathlib import Path
# from copy import deepcopy
# from tests.Étapes.ÉtapesCommunesUtilisateurs import *



# client = TestClient(app)
# cheminScenarios = Path(__file__).parent/ "Fonctionnalités" / "CréerUtilisateurs.feature"
# scenarios(str(cheminScenarios))

# @given("un nouveau utilisateur valide à créer", target_fixture="utilisateurAttendue")
# def définirNouveauUtilisateur():
#     return UtilisateurBase(
#         id=1,
#         nom="Léo",
#         courriel="leo@example.com",
#         mot_de_passe="leo",
#         date_de_creation="2026-10-01",
#         role=Role.UTILISATEUR
#     )

# @when("je crée l'utilisateur", target_fixture="réponse")
# def créerUtilisateur(UtilisateurAttendue):
#     return client.post("/utilisateurs", json=UtilisateurAttendue.model_dump())

# @given("un utilisateur avec un nom déjà existant", target_fixture="utilisateurAttendue")
# def définirUtilisateurExistant():
#     UtilisateurBase = deepcopy(UtilisateurBase[0])
#     UtilisateurBase.id = 1
#     return UtilisateurBase

# @given("un utilisateur avec un identifiant déjà existant", target_fixture="utilisateurAttendue")
# def définirStationExistante():
#     UtilisateurBase = deepcopy(UtilisateurBase[0])
#     UtilisateurBase.nom = "Léo"
#     return UtilisateurBase

