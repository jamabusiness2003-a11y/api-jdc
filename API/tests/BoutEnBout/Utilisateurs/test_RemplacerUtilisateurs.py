from pathlib import Path
from fastapi.testclient import TestClient
from pytest_bdd import scenarios, given, when
from app.Interface.ModèlesRéponses.UtilisateursRéponse import UtilisateurBase, Role, UtilisateurModification
from tests.Étapes.ÉtapesCommunesUtilisateurs import *
from tests.Étapes.ÉtapesCommunesCollections import *
from app.main import app

client = TestClient(app)
cheminScenarios = Path(__file__).parent / "Fonctionnalités" / "RemplacerUtilisateurs.feature"
scenarios(str(cheminScenarios))

@given("les informations d'un nouveau utilisateur valide", target_fixture="utilisateurAttendue")
def définirNouveauUtilisateur():
    return UtilisateurBase(
            id=1,
            nom="Camille",
            courriel="camille@example.com",
            mot_de_passe="camille123",
            date_de_creation="2026-10-05",
            role=Role.UTILISATEUR
        )

@when(parsers.parse("je remplace l'utilisateur{id:d}"), target_fixture="réponse")
def remplacerUtilisateur(utilisateurAttendue, id):
    return client.put(f"/utilisateurs/{id}", json=utilisateurAttendue.model_dump())


@given("aucun utilisateur existant avec l'identifiant 9999")
def documenterUtilisateurInexistant():
    pass

@given("les informations d'un nouveau utilisateur valide à créer", target_fixture="utilisateurAttendue")
def définirNouveauUtilisateur():
    return UtilisateurBase(
        id=9999,
        nom="Null",
        courriel="null@example.com",
        mot_de_passe="null",
        date_de_creation="2026-10-31",
        role=Role.UTILISATEUR
    )
