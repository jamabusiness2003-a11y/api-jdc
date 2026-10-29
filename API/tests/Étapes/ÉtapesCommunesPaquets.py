import pytest
from pytest_bdd import given, then, parsers
from tests.Collections.Paquets.DonnéesTest.donnéesPaquets import paquets

@given(parsers.parse("un paquet existant avec l'identifiant 1"), target_fixture="paquetAttendue")
def documenterPaquet():
    return paquets[0]

@given("aucun paquet existant avec l'identifiant 9999")
def documenterPaquetInexistante():
    pass

def validerInformationPaquet(paquetAttendue, paquetReçue):
    champs = ["id", "nom", "visibilité", "cartes"]
    for champ in champs:
        attendu = getattr(paquetAttendue, champ)
        reçu = paquetReçue[champ]
        if isinstance(attendu, float):
            assert reçu == pytest.approx(attendu)
        else:
            assert reçu == attendu

@then("la réponse contient les informations du paquet")
def vérifierInformationPaquet(paquetAttendue, réponse):
    paquetReçue = réponse.json()
    validerInformationPaquet(paquetAttendue, paquetReçue)