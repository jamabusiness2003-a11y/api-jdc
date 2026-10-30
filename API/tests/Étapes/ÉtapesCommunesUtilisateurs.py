from datetime import datetime
from app.Interface.ModèlesRéponses.UtilisateursRéponse import UtilisateurBase
import pytest
from pytest_bdd import given, then, parsers
from tests.Collections.Utilisateurs.DonnéesTest.donnéesUtilisateurs import utilisateurs


@given(parsers.parse("un utilisateur existant avec l'identifiant 1"), target_fixture="utilisateurAttendue")
def documenterUtilisateur():
    return utilisateurs[0]

@given(parsers.parse("aucun utilisateur existant avec l'identifiant {id:d}"))
def documenterUtilisateurInexistante():
    pass

def validerInformationUtilisateur(utilisateurAttendue, UtilisateurReçue):
    # Convertir l'objet Pydantic en dictionnaire pour faciliter la comparaison
    if hasattr(utilisateurAttendue, "model_dump"):
        attendu_dict = utilisateurAttendue.model_dump()
    else:
        attendu_dict = utilisateurAttendue

    # Les vrais champs d'un utilisateur (en excluant éventuellement le mot de passe si l'API ne le renvoie pas)
    champs = ["id", "nom", "courriel", "date_de_creation", "role"]
    
    for champ in champs:
        if champ in attendu_dict:
            attendu = attendu_dict[champ]
            reçu = UtilisateurReçue.get(champ)
            
            # Si le rôle est un Enum (ex: Role.UTILISATEUR), on compare sa valeur string
            if hasattr(attendu, "value"):
                attendu = attendu.value

            # Message d'erreur clair en cas de non-correspondance
            assert reçu == attendu, f"Erreur sur le champ '{champ}' : attendu '{attendu}', reçu '{reçu}'"

@then("la réponse contient les informations de l'utilisateur")
def vérifierInformationUtilisateur(utilisateurAttendue, réponse):
    UtilisateurReçue = réponse.json()
    validerInformationUtilisateur(utilisateurAttendue, UtilisateurReçue)
    