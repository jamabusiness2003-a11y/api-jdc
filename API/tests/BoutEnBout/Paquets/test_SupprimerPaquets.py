from pathlib import Path
from fastapi.testclient import TestClient
from pytest_bdd import scenarios,  when
from tests.Étapes.ÉtapesCommunesPaquets import *
from tests.Étapes.ÉtapesCommunesCollections import *
from app.main import app

client = TestClient(app)
cheminScenarios = Path(__file__).parent / "Fonctionnalités" / "SupprimerPaquets.feature"
scenarios(str(cheminScenarios))

@when(parsers.parse("je supprime le paquet {id:d}"), target_fixture="réponse")
def supprimerPaquet(id):
    return client.delete(f"/paquets/{id}")