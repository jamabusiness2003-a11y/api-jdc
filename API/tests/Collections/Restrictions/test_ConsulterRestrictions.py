from fastapi.testclient import TestClient
from pathlib import Path
from pytest_bdd import scenarios, given, when, then, parsers
from tests.Collections.Restrictions.DonnéesTest.donnéesRestrictions import RESTRICTIONS

from app.main import app

from tests.Étapes.ÉtapesCommunesCollections import *
from tests.Étapes.ÉtapesCommunesRestrictions import *

client = TestClient(app)
cheminScenarios = Path(__file__).parent / "Fonctionnalités" / "ConsulterRestrictions.feature"

scenarios(str(cheminScenarios))

@given("une restriction existante avec l'identifiant 1", target_fixture="restrictionAttendue")
def documenterRestrictionExistante():
    return RESTRICTIONS[0]

@when(parsers.parse("je consulte la restriction {id:d}"), target_fixture="réponse")
def consulterRestriction(id):
    return client.get(f"/restrictions/{id}")

@given("aucune restriction existante avec l'identifiant 9999")
def documenterRestrictionInexistante():
    pass

@given("des restrictions existent dans le système",target_fixture="listeRestrictions")
def documenterRestrictions():
    return RESTRICTIONS

@when("je consulte la liste des restrictions", target_fixture="réponse")
def consulterRestrictions():
    return client.get("/restrictions")

@then("la réponse contient la liste de toutes les restrictions")
def vérifierListeRestrictions(réponse):
    restrictionsReçue = réponse.json()
    assert len(restrictionsReçue) == len(RESTRICTIONS)

    i=0
    for restriction in restrictionsReçue:
        validerInformationRestriction(RESTRICTIONS[i], restriction)
        i+=1