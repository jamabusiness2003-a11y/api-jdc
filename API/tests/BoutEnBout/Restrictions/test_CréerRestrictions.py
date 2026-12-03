from pathlib import Path
from pytest_bdd import scenarios, given, when

from tests.Étapes.ÉtapesCommunesCollections import *
from tests.Étapes.ÉtapesCommunesRestrictions import *

cheminScenarios = Path(__file__).parent / "Fonctionnalités" / "CréerRestrictions.feature"

scenarios(str(cheminScenarios))

@when("je crée la restriction", target_fixture="réponse")
def créer_restriction(client, données_restriction):
    return client.post("/restrictions", json=données_restriction)