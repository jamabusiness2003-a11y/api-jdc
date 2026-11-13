from pathlib import Path
from fastapi.testclient import TestClient
from pytest_bdd import scenarios, given, when
from tests.Étapes.ÉtapesCommunesUtilisateurs import *
from tests.Étapes.ÉtapesCommunesCollections import *
from app.main import app


from tests.Collections.Utilisateurs.DonnéesTest.donnéesUtilisateurs import utilisateurs


client = TestClient(app)
cheminScenarios = Path(__file__).parent / "Fonctionnalités" / "ConsulterUtilisateurs.feature"
scenarios(str(cheminScenarios))

@when(parsers.parse("je consulte l'utilisateur {id:d}"), target_fixture="réponse")
def consulterUtilisateurs(id):
    return client.get(f"/utilisateurs/{id}")

@given("des utilisateurs existent dans le système", target_fixture="listeUtilisateurs")
def documenterListeUtilisateurs():
    return utilisateurs

@when("je consulte la liste des utilisateurs", target_fixture="réponse")
def consulterUtilisateurs():
    return client.get(f"/utilisateurs")

@then("la réponse contient la liste de tous les utilisateurs")
def verifierListeutilisateurs(réponse):
    utilisateursReçues = réponse.json()
    assert len(utilisateursReçues) == len(utilisateurs)

    # Trie les deux listes par ID pour s'assurer qu'on compare les bonnes paires, peu importe l'ordre de la réponse
    utilisateurs_tries = sorted(utilisateurs, key=lambda u: u.id)
    utilisateurs_recus_tries = sorted(utilisateursReçues, key=lambda u: u["id"])

    for attendu, reçu in zip(utilisateurs_tries, utilisateurs_recus_tries):
        validerInformationUtilisateur(attendu, reçu)
