from pathlib import Path
from fastapi.testclient import TestClient
from copy import deepcopy
from pytest_bdd import scenarios, given, when
from app.Interface.ModèlesRéponses.CartesRéponse import CartesRéponse, Rareté, Type, Mot_Clef
from tests.Étapes.ÉtapesCommunesCollections import *
from app.main import app
from app.Interface.ModèlesRéponses.PaquetsRéponse import PaquetsRéponse, Visibilité, PaquetMiseAJour
from tests.Collections.Paquets.DonnéesTest.donnéesPaquets import paquets
from tests.Étapes.ÉtapesCommunesPaquets import *  

client = TestClient(app)
cheminScenarios = Path(__file__).parent / "Fonctionnalités" / "CréerPaquets.feature"
scenarios(str(cheminScenarios))

@given("un nouveau paquet valide à créer", target_fixture="paquetAttendue")
def définirNouveauPaquet():
    return PaquetsRéponse(
        id=9001,
        nom="Armée de test de gobelin",
        visibilité=Visibilité.PRIV,
        cartes=[]
    )

@when("je crée le paquet", target_fixture="réponse")
def créerPaquet(paquetAttendue):
    return client.post("/paquets", json=paquetAttendue.model_dump())

@given("un paquet avec un identifiant déjà existant", target_fixture="paquetAttendue")
def définirStationExistante():
    paquet = deepcopy(paquets[0])
    return paquet