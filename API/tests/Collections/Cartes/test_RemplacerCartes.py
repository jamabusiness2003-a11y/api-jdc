from pathlib import Path
from fastapi.testclient import TestClient
from pytest_bdd import scenarios, given, when
from app.Interface.ModèlesRéponses.CartesRéponse import CartesRéponse, Rareté, Type
from tests.Étapes.ÉtapesCommunesCartes import *
from tests.Étapes.ÉtapesCommunesCollections import *
from app.main import app

client = TestClient(app)
cheminScenarios = Path(__file__).parent / "Fonctionnalités" / "RemplacerCartes.feature"
scenarios(str(cheminScenarios))

@given("les informations d'une nouvelle carte valide", target_fixture="carteAttendue")
def définirNouvelleCarte():
    return CartesRéponse(
        id=1,
        nom="Sortillège de Test de Création",
        type=Type.SORT,
        code_identifiant="ST9-001",
        rareté=Rareté.COMMUNE,
        coût=0,
        puissance="",
        mots_clefs=[],
        texte_effet="Cette carte fictive sert à tester la création de cartes."
    )

@when(parsers.parse("je remplace la carte {id:d}"), target_fixture="réponse")
def remplacerCarte(carteAttendue, id):
    return client.put(f"/cartes/{id}", json=carteAttendue.model_dump())


@given("aucune carte existante avec l'identifiant 6013")
def documenterCarteInexistante():
    pass

@given("les informations d'une nouvelle carte valide à créer", target_fixture="carteAttendue")
def définirNouvelleCarte():
    return CartesRéponse(
        id=9999,
        nom="Sortillège de Test de Création",
        type=Type.SORT,
        code_identifiant="ST9-001",
        rareté=Rareté.COMMUNE,
        coût=0,
        puissance="",
        mots_clefs=[],
        texte_effet="Cette carte fictive sert à tester la création de cartes."
    )
