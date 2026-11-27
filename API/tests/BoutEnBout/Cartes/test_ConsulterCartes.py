from pathlib import Path
from fastapi.testclient import TestClient
from pytest_bdd import scenarios, given, when
from tests.Étapes.ÉtapesCommunesCartes import *
from tests.Étapes.ÉtapesCommunesCollections import *
from app.main import app


from tests.Collections.Cartes.DonnéesTest.donnéesCartes import cartes


client = TestClient(app)
cheminScenarios = Path(__file__).parent / "Fonctionnalités" / "ConsulterCartes.feature"
scenarios(str(cheminScenarios))

@when(parsers.parse("je consulte la carte {id:d}"), target_fixture="réponse")
def consulterCartes(id):
    return client.get(f"/cartes/{id}")

@given("des cartes existent dans le système", target_fixture="listeCartes")
def documenterListeCartes():
    return cartes

@when("je consulte la liste des cartes", target_fixture="réponse")
def consulterCartes():
    return client.get(f"/cartes")

@then("la réponse contient la liste de toutes les cartes")
def verifierListeCartes(réponse):
    cartesReçues = réponse.json()
    assert len(cartesReçues) == len(cartes)

    i = 0
    for carte in cartesReçues :
        validerInformationCarte(cartes[i], carte)
        i+=1
