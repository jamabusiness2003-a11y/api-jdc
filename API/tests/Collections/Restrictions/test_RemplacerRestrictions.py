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

@when(parsers.parse("je remplace la restriction {id:d}"), target_fixture="réponse")
def remplacerRestriction(restrictionAttendue, id):
    return client.put(f"/restrictions/{id}", json=restrictionAttendue.model_dump())

@given("une restriction à remplacer avec un nom déjà existant", target_fixture="restrictionAttendue")
def définirRestrictionNomExistant():
    return RestrictionRéponse(
        id=1,
        nom="LIMITE",
        description="La carte peut être utilisée à " \
        "trois exemplaires maximum dans le deck.",
        cartes_restriction_disponibles=3
    )

@given("une nouvelle restriction avec un identifiant inexistant", target_fixture="restrictionAttendue")
def définirNouvelleRestriction():
    return RestrictionRéponse(
        id=999,
        nom="RESTRICTION_DE_CONDITION",
        description="La carte ne peut être jouée que " \
        "si une condition précise est remplie."
    )

@then("la réponse contient les nouvelles informations de la restriction")
def vérifierNouvelleInformationRestriction(restrictionAttendue, réponse):
    restrictionReçue = réponse.json()
    validerInformationRestriction(restrictionAttendue, restrictionReçue)