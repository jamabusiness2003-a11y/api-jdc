from fastapi.testclient import TestClient
from pathlib import Path
from pytest_bdd import scenarios, given, when
from app.Interface.ModèlesRéponses.RestrictionsRéponse import RestrictionRéponse

from app.main import app

from tests.Étapes.ÉtapesCommunesCollections import *
from tests.Étapes.ÉtapesCommunesRestrictions import *

client = TestClient(app)
cheminScenarios = Path(__file__).parent / "Fonctionnalités" / "RetirerRestrictions.feature"

scenarios(str(cheminScenarios))

@given("une restriction existante", target_fixture="restrictionId")
def définirRestrictionExistante():
    return 4

@when("je retire la restriction", target_fixture="réponse")
def retirerRestriction(restrictionId):
    return client.delete(f"/restrictions/{restrictionId}")

@given("une restriction inexistante", target_fixture="restrictionId")
def définirRestrictionInexistante():
    return 9999