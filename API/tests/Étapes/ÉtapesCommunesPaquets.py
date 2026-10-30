import pytest
from pytest_bdd import given, then, parsers
from tests.Collections.Paquets.DonnéesTest.donnéesPaquets import paquets

@given(parsers.parse("un paquet existant avec l'identifiant {id:d}"), target_fixture="paquetAttendue")
def documenterPaquet():
    return paquets[0]

@given(parsers.parse("aucun paquet existant avec l'identifiant {id:d}"))
def documenterPaquetInexistante():
    pass

def validerInformationPaquet(paquetAttendue, paquetReçue):
    attendu = paquetAttendue.model_dump(mode="json")
    for champ in ["id", "nom", "visibilité", "cartes"]:
        assert paquetReçue[champ] == attendu[champ]

@then("la réponse contient les informations du paquet")
def vérifierInformationPaquet(paquetAttendue, réponse):
    paquetReçue = réponse.json()
    validerInformationPaquet(paquetAttendue, paquetReçue)