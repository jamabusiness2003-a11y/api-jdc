from pathlib import Path
from fastapi.testclient import TestClient
from pytest_bdd import scenarios,  when
from tests.Étapes.ÉtapesCommunesUtilisateurs import *
from tests.Étapes.ÉtapesCommunesCollections import *
from app.main import app

client = TestClient(app)
cheminScenarios = Path(__file__).parent / "Fonctionnalités" / "SupprimerUtilisateurs.feature"
scenarios(str(cheminScenarios))

@when(parsers.parse("je supprime l'utilisateur {id:d}"), target_fixture="réponse")
def supprimerUtilisateur(id):
    return client.delete(f"/utilisateurs/{id}")