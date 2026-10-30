import pytest
from pytest_bdd import given, then


def validerInformationRestriction(restrictionAttendue, restrictionReçue):
    champs = ["id", "nom", "description", "cartes_restriction_disponibles"]
    for champ in champs:
        attendu = getattr(restrictionAttendue, champ)
        reçu = restrictionReçue[champ]
        if isinstance(attendu, float):
            assert reçu == pytest.approx(attendu)
        else:
            assert reçu == attendu

@then("la réponse contient les informations de la restriction")
def vérifierInformationRestriction(restrictionAttendue, réponse):
    restrictionReçue = réponse.json()
    validerInformationRestriction(restrictionAttendue, restrictionReçue)