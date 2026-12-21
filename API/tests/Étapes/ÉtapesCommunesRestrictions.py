import pytest
from pytest_bdd import given, then, parsers
from tests.BoutEnBout.Restrictions.DonnéesTest.donnéesRestrictions import construire_restriction
from copy import deepcopy

@given("la restriction ne contient aucune carte")
def vider_cartes_restriction(dao_test, restriction_initiale):
    restriction = dao_test.obtenir_restriction_par_id(restriction_initiale.id)

    assert restriction is not None
    restriction.cartes.clear()

@given(parsers.parse("une restriction existante avec l'identifiant {id:d}"), target_fixture="restriction_initiale")
def préparer_restriction_existante(dao_test, id):
    restriction = construire_restriction(id)
    dao_test.ajouter_restriction(restriction)

    return deepcopy(restriction)

@given(
        parsers.parse(
            "aucune restriction existante avec l'identifiant {id:d}"
        ),
        target_fixture="restrictions_avant_retrait"
)
def préparer_restriction_absente(dao_test, id):
    assert dao_test.obtenir_restriction_par_id(id) is None

    return deepcopy(dao_test.obtenir_restrictions())

@given(parsers.parse("une nouvelle restriction avec l'identifiant {id:d}"), target_fixture="données_restriction")
def préparer_nouvelle_restriction(id):
    restriction = construire_restriction(id)

    return {"id": restriction.id, "nom": restriction.nom, "description": restriction.description}

@given("l'identifiant est déjà utilisé", target_fixture="restriction_existante_avant")
def préparer_identifiant_utilisé(dao_test, données_restriction):
    identifiant_utilisé = données_restriction["id"]

    restriction_existante = construire_restriction(identifiant_utilisé)
    restriction_existante.nom = "LIMITE"

    dao_test.ajouter_restriction(restriction_existante)

    return deepcopy(restriction_existante)

@given("le nom est déjà utilisé", target_fixture="restriction_existante_avant")
def préparer_nom_utilisé(dao_test, données_restriction):
    restriction_existance = construire_restriction(données_restriction["id"])

    restriction_existance.id = données_restriction["id"] + 1

    dao_test.ajouter_restriction(restriction_existance)

    return deepcopy(restriction_existance)

@given(
    parsers.parse(
        "de nouvelles informations valides pour modifier la restriction {id:d}"
    ), 
    target_fixture="modifications_restriction"
)
def préparer_modifications_restriction(id):
    return {
        "nom": "ILLIMITEE_TEST",
        "description": "Nouvelle description de la restriction."
    }

@given(parsers.parse("la restriction contient {nombre:d} cartes"))
def préparer_restriction_avec_cartes(restriction_initiale, nombre):
    assert len(restriction_initiale.cartes) == nombre

def valider_information_restriction(restriction_attendue, restriction_reçue):
    champs = ["id", "nom", "description"]

    for champ in champs:
        if isinstance(restriction_attendue, dict):
            attendu = restriction_attendue[champ]
        else:
            attendu = getattr(restriction_attendue, champ)
        
        reçu = restriction_reçue[champ]

        assert reçu == attendu

    if isinstance(restriction_attendue, dict):
        assert restriction_reçue["nb_cartes_disponible"] == 0
    else:
        attendu = restriction_attendue.nb_cartes_disponible
        reçu = restriction_reçue["nb_cartes_disponible"]

        assert reçu == attendu

@then("la réponse contient les informations de la restriction")
def vérifier_information_restriction(restriction_initiale, réponse):
    restriction_reçue = réponse.json()
    valider_information_restriction(restriction_initiale, restriction_reçue)

@then("la réponse contient les nouvelles informations de la restriction")
def vérifier_nouvelles_informations_restriction(réponse, données_restriction):
    restriction_reçue = réponse.json()

    for champ, valeur in données_restriction.items():
        assert restriction_reçue[champ] == valeur

    assert restriction_reçue["nb_cartes_disponible"] == 0

@then(parsers.parse("la restriction {id:d} est ajoutée au DAO"))
def vérifier_restriction_ajoutée(dao_test, id, données_restriction):
    restriction_stockée = dao_test.obtenir_restriction_par_id(id)

    assert restriction_stockée is not None
    assert restriction_stockée.id == données_restriction["id"]
    assert restriction_stockée.nom == données_restriction["nom"]
    assert restriction_stockée.description == données_restriction["description"]
    assert restriction_stockée.nb_cartes_disponible == 0


@then(parsers.parse("la restriction {id:d} est inchangée dans le DAO"))
def vérifier_restriction_inchangée(dao_test, id, restriction_initiale):
    restriction_stockée = dao_test.obtenir_restriction_par_id(id)

    assert restriction_stockée is not None
    assert restriction_stockée == restriction_initiale