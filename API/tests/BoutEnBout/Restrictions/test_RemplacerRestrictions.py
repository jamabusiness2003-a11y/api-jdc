from pathlib import Path
from tests.BoutEnBout.Restrictions.DonnéesTest.donnéesRestrictions import construire_restriction
from pytest_bdd import scenarios, given, when, then, parsers
from copy import deepcopy

from tests.Étapes.ÉtapesCommunesCollections import *
from tests.Étapes.ÉtapesCommunesRestrictions import *

cheminScenarios = Path(__file__).parent / "Fonctionnalités" / "RemplacerRestrictions.feature"

scenarios(str(cheminScenarios))

@given(
        parsers.parse(
            "de nouvelles informations valides pour remplacer la restriction {id:d}"
        ), 
        target_fixture="données_restriction"
)
@given(
    parsers.parse(
        "de nouvelles informations valides pour créer la restriction {id:d}"
    ),
    target_fixture="données_restriction"
)
def préparer_nouvelles_informations(id):
    return {
        "id": id,
        "nom": "TEST_DRAGON_ONLY",
        "description": "Nouvelle description de la restriction."
    }

@given(parsers.parse('une autre restriction existante avec le nom "{nom}"'))
def préparer_restriction_avec_nom_existant(dao_test, nom):
    restriction_existante = construire_restriction(2)
    restriction_existante.nom = nom

    dao_test.ajouter_restriction(restriction_existante)

@given(parsers.parse('le nouveau nom est "{nom}"'), target_fixture="restriction_avant_put")
def préparer_nouveau_nom(dao_test, restriction_initiale, données_restriction, nom):
    restriction_existante = dao_test.obtenir_restriction_par_id(restriction_initiale.id)

    assert restriction_existante is not None

    restriction_avant_put = deepcopy(restriction_existante)

    données_restriction["nom"] = nom

    return restriction_avant_put

@when(parsers.parse("je remplace la restriction {id:d}"), target_fixture="réponse")
def remplacer_restriction(client, données_restriction, id):
    return client.put(f"/restrictions/{id}", json=données_restriction)

@then(parsers.parse("la restriction {id:d} est remplacée dans le DAO"))
def vérifier_restriction_remplacée(dao_test, id, données_restriction):
    restriction_stockée = dao_test.obtenir_restriction_par_id(id)

    assert restriction_stockée is not None
    assert restriction_stockée.id == données_restriction["id"]
    assert restriction_stockée.nom == données_restriction["nom"]
    assert restriction_stockée.description == données_restriction["description"]
    assert restriction_stockée.nb_cartes_disponible == 0

@then("la réponse contient les nouvelles informations de la restriction")
def vérifier_nouvelle_information_restriction(données_restriction, réponse):
    restriction_reçue = réponse.json()
    valider_information_restriction(données_restriction, restriction_reçue)