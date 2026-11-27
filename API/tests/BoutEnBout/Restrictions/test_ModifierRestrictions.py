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
    return RestrictionRéponse(
        id=2,
        nom="LIMITE",
        description="Le joueur ne peut utiliser qu'un seul " \
        "exemplaire de cette carte dans son deck.",
    )
    

@given("les informations d'une nouvelle restriction valide", target_fixture="nouvelleRestriction")
def définirNouvelleRestriction():
    return RestrictionMiseÀJour(
        nom="LIMITE",
        description="Le joueur ne peut utiliser qu'un seul " \
        "exemplaire de cette carte dans son deck.",
        cartes_restriction_disponibles=0
    )
    
@when(parsers.parse("je modifie la restriction {id:d}"), target_fixture="réponse")
def modifierRestriction(nouvelleRestriction, id):
    return client.patch(f"/restrictions/{id}", json=nouvelleRestriction.model_dump(mode="json"))

@given("aucune restriction existante avec l'identifiant 3333")
def documenterRestrictionInexistante():
    pass