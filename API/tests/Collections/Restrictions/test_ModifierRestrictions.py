from fastapi.testclient import TestClient
from pathlib import Path
from pytest_bdd import scenarios, given, when
from app.Interface.ModèlesRéponses.RestrictionsRéponse import RestrictionRéponse, RestrictionMiseÀJour
from tests.Collections.Restrictions.DonnéesTest.donnéesRestrictions import RESTRICTIONS

from app.main import app

from tests.Étapes.ÉtapesCommunesCollections import *
from tests.Étapes.ÉtapesCommunesRestrictions import *

client = TestClient(app)
cheminScenarios = Path(__file__).parent / "Fonctionnalités" / "ModifierRestrictions.feature"

scenarios(str(cheminScenarios))

@given("une restriction existante avec l'identifiant 2", target_fixture="restrictionAttendue")
def documenterRestrictionExistante():
    return RESTRICTIONS[1]

@given("les informations d'une nouvelle restriction valide", target_fixture="restrictionAttendue")
def définirNouvelleRestriction():
    return RestrictionRéponse(
        id=2,
        nom="SEMI_LIMITEE",
        description=""
    )

@when(parsers.parse("je consulte la restriction {id:d}"), target_fixture="réponse")
def modifierRestriction(restrictionAttendue, id):
    nouvelle_restriction = RestrictionMiseÀJour(
        nom=restrictionAttendue.nom,
        description=restrictionAttendue.description
    )
    return client.patch(f"/restrictions/{id}", json=nouvelle_restriction.model_dump(mode="json"))

@given("aucune restriction existante avec l'identifiant 3333")
def documenterRestrictionInexistante():
    pass