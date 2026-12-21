from pathlib import Path
from fastapi.testclient import TestClient
from pytest_bdd import scenarios, given, when, parsers
from app.Interface.ModèlesRéponses.UtilisateursRéponse import UtilisateurBase, Role, UtilisateurModification, UtilisateurMiseAJour
from tests.Étapes.ÉtapesCommunesUtilisateurs import *
from tests.Étapes.ÉtapesCommunesCollections import *
from app.main import app

client = TestClient(app)
cheminScenarios = Path(__file__).parent / "Fonctionnalités" / "ModifierUtilisateurs.feature"
scenarios(str(cheminScenarios))

@given("les informations d'un nouveau utilisateur valide", target_fixture="utilisateurAttendue")
def définirNouvelleUtilisateur():
    return UtilisateurBase(
            id=1,
            nom="Camille",
            courriel="camille@example.com",
            mot_de_passe="camille123",
            date_de_creation="2026-10-01",
            role=Role.UTILISATEUR
        )

@when(parsers.parse("je remplace l'utilisateur {id:d}"), target_fixture="réponse")
def modifierUtilisateur(utilisateurAttendue, id):
    définirNouvelleUtilisateur = UtilisateurMiseAJour(
        nom=utilisateurAttendue.nom,
        courriel=utilisateurAttendue.courriel,
        mot_de_passe=utilisateurAttendue.mot_de_passe,
        #date_de_creation=utilisateurAttendue.date_de_creation,
        role=utilisateurAttendue.role
    )
    return client.patch(f"/utilisateurs/{id}", json=définirNouvelleUtilisateur.model_dump(mode="json"))


@given("aucun utilisateur existant avec l'identifiant 7777")
def documenterUtilisateurInexistant():
    pass

@given("les informations d'un nouveau utilisateur valide à créer", target_fixture="utilisateurAttendue")
def définirNouveauUtilisateurÀCréer():
    return UtilisateurMiseAJour(
        nom="Camille",
        courriel="camille@example.com",
        mot_de_passe="camille123",
        date_de_creation="2026-10-01",
        role=Role.UTILISATEUR
    )
