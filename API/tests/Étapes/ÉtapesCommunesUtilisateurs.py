from datetime import datetime
from app.Interface.ModèlesRéponses.UtilisateursRéponse import UtilisateurBase
import pytest
from pytest_bdd import given, then, parsers
from tests.Collections.Utilisateurs.DonnéesTest.donnéesUtilisateurs import utilisateurs


@given(parsers.parse("un utilisateur existante avec l'identifiant 1"), target_fixture="utilisateurAttendue")
def documenterUtilisateur():
    return utilisateurs[0]

@given("aucune utilisateur existante avec l'identifiant 9999")
def documenterUtilisateurInexistante():
    pass

def validerInformationUtilisateur(utilisateurAttendue, UtilisateurReçue):
    champs = ["id", "nom", "courriel", "mot_de_passe", "date_de_creation", "role"]
    for champ in champs:
        attendu = getattr(utilisateurAttendue, champ)
        reçu = UtilisateurReçue[champ]
        if isinstance(attendu, float):
            assert reçu == pytest.approx(attendu)
        else:
            assert reçu == attendu

@then("la réponse contient les informations de l'utilisateur")
def vérifierInformationUtilisateur(utilisateurAttendue, réponse):
    UtilisateurReçue = réponse.json()
    validerInformationUtilisateur(utilisateurAttendue, UtilisateurReçue) #reçue?
    