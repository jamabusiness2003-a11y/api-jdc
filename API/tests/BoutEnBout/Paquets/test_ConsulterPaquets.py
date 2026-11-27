from pathlib import Path
from fastapi.testclient import TestClient
from pytest_bdd import scenarios, given, when
from tests.Étapes.ÉtapesCommunesPaquets import *
from tests.Étapes.ÉtapesCommunesCollections import *
from app.main import app
from tests.Collections.Paquets.DonnéesTest.donnéesPaquets import paquets


client = TestClient(app)
cheminScenarios = Path(__file__).parent / "Fonctionnalités" / "ConsulterPaquets.feature"
scenarios(str(cheminScenarios))

@when(parsers.parse("je consulte le paquet {id:d}"), target_fixture="réponse")
def consulterPaquets(id):
    return client.get(f"/paquets/{id}")

@given("des paquets existent dans le système", target_fixture="listePaquets")
def documenterListePaquets():
    return paquets


@when("je consulte la liste des paquets", target_fixture="réponse")
def consulterPaquets():
    return client.get(f"/paquets")

@then("la réponse contient la liste de toutes les paquets")
def verifierListePaquets(réponse):
    paquetsReçues = réponse.json()
    assert len(paquetsReçues) == len(paquets)

    i = 0
    for paquet in paquetsReçues :
        validerInformationPaquet(paquets[i], paquet)
        i+=1