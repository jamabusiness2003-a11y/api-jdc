from pathlib import Path
from fastapi.testclient import TestClient
from copy import deepcopy
from pytest_bdd import scenarios, given, when
from app.Interface.ModèlesRéponses.UtilisateursRéponse import UtilisateurBase, Role, UtilisateurModification
from tests.Étapes.ÉtapesCommunesUtilisateurs import *
from tests.Étapes.ÉtapesCommunesCollections import *
from app.main import app

from tests.Collections.Utilisateurs.DonnéesTest.donnéesUtilisateurs import utilisateurs


client = TestClient(app)
cheminScenarios = Path(__file__).parent / "Fonctionnalités" / "CréerUtilisateurs.feature"
scenarios(str(cheminScenarios))

@given("un nouveau utilisateur valide à créer", target_fixture="utilisateurAttendue")
def définirNouveauUtilisateur():
    return UtilisateurBase(
        id=5,
        nom="nouveau",
        courriel="nouveau@example.com",
        mot_de_passe="nouveau",
        date_de_creation="2026-10-05",
        role=Role.UTILISATEUR
    )

@when("je crée l'utilisateur", target_fixture="réponse")
def créerUtilisateur(utilisateurAttendue):
    return client.post("/utilisateurs", json=utilisateurAttendue.model_dump())

@given("un utilisateur avec un identifiant déjà existant", target_fixture="utilisateurAttendue")
def définirUtilisateurExistant():
    utilisateur = deepcopy(utilisateurs[0])
    return utilisateur



