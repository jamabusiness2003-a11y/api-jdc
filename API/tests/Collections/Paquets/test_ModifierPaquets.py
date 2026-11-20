from pathlib import Path
from fastapi.testclient import TestClient
from pytest_bdd import scenarios, given, when, parsers
from app.Interface.ModèlesRéponses.CartesRéponse import CarteMiseAJour, CartesRéponse, Rareté, Type
from tests.Étapes.ÉtapesCommunesPaquets import *
from tests.Étapes.ÉtapesCommunesCollections import *
from app.main import app
from app.Interface.ModèlesRéponses.PaquetsRéponse import PaquetsRéponse, Visibilité, PaquetMiseAJour


client = TestClient(app)
cheminScenarios = Path(__file__).parent / "Fonctionnalités" / "ModifierPaquets.feature"
scenarios(str(cheminScenarios))


@given("les informations d'un nouveau paquet valide", target_fixture="paquetAttendue")
def définirNouvelleCarte():
    return PaquetsRéponse(
        id=1,
        nom="Armée de test de gobelin",
        visibilité=Visibilité.PRIV,
        cartes=[]
    )

@when(parsers.parse("je remplace le paquet {id:d}"), target_fixture="réponse")
def modifierPaquet(paquetAttendue, id):
    nouveauPaquet = PaquetMiseAJour(
        nom=paquetAttendue.nom,
        visibilité=paquetAttendue.visibilité,
        cartes=paquetAttendue.cartes
    )
    return client.patch(f"/paquets/{id}", json=nouveauPaquet.model_dump(mode="json"))


@given("aucun paquet existant avec l'identifiant 7777")
def documenterPaquetInexistante():
    pass

@given("les informations d'un nouveau paquet valide à créer", target_fixture="paquetAttendue")
def définirNouveauPaquetÀCréer():
    return PaquetMiseAJour(
        nom="Armée de test de gobelin",
        visibilité=Visibilité.PRIV,
        cartes=[]
    )