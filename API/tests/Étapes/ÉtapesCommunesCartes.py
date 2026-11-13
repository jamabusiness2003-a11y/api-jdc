import pytest
from pytest_bdd import given, then, parsers
from tests.Collections.Cartes.DonnéesTest.donnéesCartes import cartes

@given(parsers.parse("une carte existante avec l'identifiant 1"), target_fixture="carteAttendue")
def documenterCarte():
    return cartes[0]

@given(parsers.parse("aucune carte existante avec l'identifiant {id:d}"))
def documenterCarteInexistante(id):
    pass

def validerInformationCarte(carteAttendue, carteReçue):
    champs = ["id", "nom", "code_identifiant", "rareté", "coût", "puissance", "mots_clefs", "texte_effet"]
    for champ in champs:
        attendu = getattr(carteAttendue, champ)
        reçu = carteReçue[champ]
        if isinstance(attendu, float):
            assert reçu == pytest.approx(attendu)
        else:
            assert reçu == attendu

@then("la réponse contient les informations de la carte")
def vérifierInformationCarte(carteAttendue, réponse):
    carteReçue = réponse.json()
    validerInformationCarte(carteAttendue, carteReçue)
