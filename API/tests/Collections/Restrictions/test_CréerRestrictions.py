from fastapi.testclient import TestClient
from pathlib import Path
from pytest_bdd import scenarios, given, when
from app.Interface.ModèlesRéponses.RestrictionsRéponse import RestrictionRéponse

from app.main import app

from tests.Étapes.ÉtapesCommunesCollections import *
from tests.Étapes.ÉtapesCommunesRestrictions import *

client = TestClient(app)
cheminScenarios = Path(__file__).parent / "Fonctionnalités" / "CréerRestrictions.feature"

scenarios(str(cheminScenarios))

@given("une nouvelle restriction valide à créer", target_fixture="restrictionAttendue")
def définirNouvelleRestriction():
    return RestrictionRéponse(
        id=5,
        nom="UNIQUE",
        description="Un seul exemplaire de cette carte peut être présent " \
        "sur le terrain à la fois.",
    )

@when("je crée la restriction", target_fixture="réponse")
def créerRestriction(restrictionAttendue):
    return client.post("/restrictions", json=restrictionAttendue.model_dump())

@given("une restriction avec un nom déjà existant", target_fixture="restrictionAttendue")
def définirNouvelleRestrictionNomExistant():
    return RestrictionRéponse(
        id=6,
        nom="RESTRICTION_DE_TYPE",
        description="La carte ne peut être utilisée qu'avec certains " \
        "types de créatures ou de cartes",
    )

@given("une restriction avec un identifiant déjà existant", target_fixture="restrictionAttendue")
def définirNouvelleRestrictionIdExistant():
    return RestrictionRéponse(
        id=2,
        nom="LIMITE_PAR_COMBAT",
        description="La carte ne peut être jouée qu'un nombre " \
        "déterminé de fois pendant un combat.",
    )