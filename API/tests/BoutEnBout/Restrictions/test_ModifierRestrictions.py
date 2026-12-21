from pathlib import Path
from pytest_bdd import scenarios, given, when
from dataclasses import replace

from tests.Étapes.ÉtapesCommunesCollections import *
from tests.Étapes.ÉtapesCommunesRestrictions import *

cheminScenarios = Path(__file__).parent / "Fonctionnalités" / "ModifierRestrictions.feature"

scenarios(str(cheminScenarios))

@when(parsers.parse("je modifie partiellement la restriction {id:d}"), target_fixture="réponse")
def modifier_restriction(client, modifications_restriction, id):
    return client.patch(f"/restrictions/{id}", json=modifications_restriction)

@then("la réponse contient les informations mises à jour de la restriction")
def vérifier_restriction_modifiée(réponse, restriction_initiale, modifications_restriction):
    restriction_attendue = replace(
        restriction_initiale,
        **modifications_restriction
    )

    restriction_reçue = réponse.json()

    valider_information_restriction(restriction_attendue, restriction_reçue)

@then(parsers.parse("la restriction {id:d} est mise à jour dans le DAO"))
def vérifier_restriction_mise_a_jour(dao_test, id, modifications_restriction):
    restriction_stockée = dao_test.obtenir_restriction_par_id(id)

    assert restriction_stockée is not None

    for champ, valeur in modifications_restriction.items():
        assert getattr(restriction_stockée, champ) == valeur