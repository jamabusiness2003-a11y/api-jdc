from pathlib import Path
from fastapi.testclient import TestClient
from copy import deepcopy
from pytest_bdd import scenarios, given, when
from app.Interface.ModèlesRéponses.CartesRéponse import CartesRéponse, Rareté, Type, Mot_Clef
from tests.Étapes.ÉtapesCommunesCartes import *
from tests.Étapes.ÉtapesCommunesCollections import *
from app.main import app


from tests.Collections.Cartes.DonnéesTest.donnéesCartes import cartes

client = TestClient(app)
cheminScenarios = Path(__file__).parent / "Fonctionnalités" / "CréerCartes.feature"
scenarios(str(cheminScenarios))

@given("une nouvelle carte valide à créer", target_fixture="carteAttendue")
def définirNouvelleCarte():
    return CartesRéponse(
        id=9001,
        nom="Sortillège de Test de Création",
        type=Type.SORT,
        code_identifiant="ST9-001",
        rareté=Rareté.COMMUNE,
        coût=0,
        puissance="",
        mots_clefs=[],
        texte_effet="Cette carte fictive sert à tester la création de cartes."
    )

@when("je crée la carte", target_fixture="réponse")
def créerCarte(carteAttendue):
    return client.post("/cartes", json=carteAttendue.model_dump())

@given("une carte avec un identifiant déjà existant", target_fixture="carteAttendue")
def définirStationExistante():
    carte = deepcopy(cartes[0])
    return carte
