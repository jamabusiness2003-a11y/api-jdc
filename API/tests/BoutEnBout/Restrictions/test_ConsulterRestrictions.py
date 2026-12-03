from pathlib import Path
from pytest_bdd import scenarios, given, when, then, parsers
from tests.BoutEnBout.Restrictions.DonnéesTest.donnéesRestrictions import (
    RESTRICTIONS,
    construire_restriction
)

from tests.Étapes.ÉtapesCommunesCollections import *
from tests.Étapes.ÉtapesCommunesRestrictions import *

cheminScenarios = Path(__file__).parent / "Fonctionnalités" / "ConsulterRestrictions.feature"
scenarios(str(cheminScenarios))

@given("des restrictions existent dans le système", target_fixture="restrictions_attendues")
def préparer_restrictions(dao_test):
    restrictions_attendues = []

    for restriction_référence in RESTRICTIONS:
        restriction = construire_restriction(restriction_référence.id)
        dao_test.ajouter_restriction(restriction)
        restrictions_attendues.append(restriction)

    return restrictions_attendues

@when(parsers.parse("je consulte la restriction {id:d}"), target_fixture="réponse")
def consulter_restriction(id, client):
    return client.get(f"/restrictions/{id}")

@when("je consulte la liste des restrictions", target_fixture="réponse")
def consulter_restrictions(client):
    return client.get("/restrictions")

@then("la réponse contient la liste de toutes les restrictions")
def vérifier_liste_restrictions(réponse, restrictions_attendues):
    restrictions_reçues = réponse.json()
    assert len(restrictions_reçues) == len(restrictions_attendues)

    attendues_par_id = {
        restriction.id: restriction
        for restriction in restrictions_attendues
    }

    reçues_par_id = {
        restriction["id"]: restriction
        for restriction in restrictions_reçues
    }

    assert len(reçues_par_id) == len(restrictions_reçues)
    assert reçues_par_id.keys() == attendues_par_id.keys()

    for restriction_id, restriction_attendue in attendues_par_id.items():
        valider_information_restriction(
            restriction_attendue, 
            reçues_par_id[restriction_id]
        )
        