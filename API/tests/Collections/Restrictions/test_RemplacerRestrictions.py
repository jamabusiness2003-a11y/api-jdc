from fastapi.testclient import TestClient
from pathlib import Path
from pytest_bdd import scenarios, given, when
from app.Interface.ModèlesRéponses.RestrictionsRéponse import RestrictionRéponse

from app.main import app

from tests.Étapes.ÉtapesCommunesCollections import *
from tests.Étapes.ÉtapesCommunesRestrictions import *

client = TestClient(app)
cheminScenarios = Path(__file__).parent / "Fonctionnalités" / "RemplacerRestrictions.feature"

scenarios(str(cheminScenarios))

@given("une restriction existante à remplacer", target_fixture="restrictionAttendue")
def définirRestrictionExistante():
    return RestrictionRéponse(
        id=4,
        nom="LIMITE_PAR_DECK",
        description="Le nombre d'exemplaires autorisés est " \
        "défini par une règle spécifique au deck."
    )

@when("je remplace la restriction", target_fixture="réponse")
def remplacerRestriction(restrictionAttendue):
    return client.put(f"/restrictions/{restrictionAttendue.id}", json=restrictionAttendue.model_dump())

@given("une restriction à remplacer avec un nom déjà existant", target_fixture="restrictionAttendue")
def définirRestrictionNomExistant():
    return RestrictionRéponse(
        id=1,
        nom="ILLIMITEE",
        description="La carte peut être utilisée à trois " \
        "exemplaires maximum dans le deck."
    )

@given("une nouvelle restriction avec un identifiant inexistant", target_fixture="restrictionAttendue")
def définirNouvelleRestriction():
    return RestrictionRéponse(
        id=999,
        nom="RESTRICTION_DE_CONDITION",
        description="La carte ne peut être jouée que " \
        "si une condition précise est remplie."
    )