from pathlib import Path
from pytest_bdd import scenarios, given, when

from tests.Étapes.ÉtapesCommunesCollections import *
from tests.Étapes.ÉtapesCommunesRestrictions import *

cheminScenarios = Path(__file__).parent / "Fonctionnalités" / "RetirerRestrictions.feature"
scenarios(str(cheminScenarios))

@when(parsers.parse("je retire la restriction {id:d}"), target_fixture="réponse")
def retirer_restriction(client, id):
    return client.delete(f"/restrictions/{id}")

@then(parsers.parse("la restriction {id:d} est supprimée du DAO"))
def vérifier_restriction_supprimée(dao_test, id):
    restriction_stockée = dao_test.obtenir_restriction_par_id(id)

    assert restriction_stockée is None

@then("aucune restriction n'est supprimée du DAO")
def vérifier_aucune_restriction_supprimée(dao_test, restrictions_avant_retrait):
    assert dao_test.obtenir_restrictions() == restrictions_avant_retrait