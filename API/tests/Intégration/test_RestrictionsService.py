import pytest

from app.AccèsAuxDonnées.DAO.RestrictionsDAO import RestrictionsDAO
from app.Métier.Services.RestrictionsService import RestrictionsService
from app.Métier.Modèle.Restriction import Restriction
from app.Métier.Exceptions.RestrictionsExceptions import (
    RestrictionInexistantException,
    IdentifiantRestrictionExistantException,
    NomRestrictionExistantException
)

def restriction(id=1, nom="TEST") -> Restriction:
    return Restriction(
        id=id,
        nom=nom,
        description="TestTestTestTestTestTest."
    )

@pytest.fixture
def service():
    return RestrictionsService(RestrictionsDAO([restriction()]))

def test_consulter_restriction_présente(service):
    assert service.obtenir_restriction(1).nom == "TEST"

def test_consulter_restriction_absente(service):
    with pytest.raises(RestrictionInexistantException):
        service.obtenir_restriction(999)

def test_lister_restrictions(service):
    assert len(service.lister_restrictions()) == 1

def test_créer_identifiant_existant(service):
    with pytest.raises(IdentifiantRestrictionExistantException):
        service.créer_restriction(restriction(1, "NOUVELLE"))

def test_créer_nom_existant_insensible_casse(service):
    with pytest.raises(NomRestrictionExistantException):
        service.créer_restriction(restriction(2, "TEST"))

def test_créer_restriction_valide(service):
    nouvelle = restriction(2, "NOUVELLE")
    créée = service.créer_restriction(nouvelle)
    assert créée is nouvelle
    assert service.obtenir_restriction(2) is créée

def test_put_nom_inchangé(service):
    résultat, créée = service.remplacer_restriction(1, restriction(100, "TEST"))
    assert not créée and résultat.id == 1

def test_put_nom_déjà_utilisé(service):
    service.créer_restriction(restriction(2, "NOUVELLE"))
    with pytest.raises(NomRestrictionExistantException):
        service.remplacer_restriction(1, restriction(1, "NOUVELLE"))

def test_put_restriction_absente_créé(service):
    résultat, créée = service.remplacer_restriction(3, restriction(999, "TROISIÈME"))
    assert créée and résultat.id == 3
    assert service.obtenir_restriction(3) is résultat

def test_supprimer_restriction_présente(service):
    service.retirer_restriction(1)
    with pytest.raises(RestrictionInexistantException):
        service.obtenir_restriction(1)

def test_supprimer_restriction_absente(service):
    with pytest.raises(RestrictionInexistantException):
        service.retirer_restriction(999)

def test_instances_dao_indépendantes():
    premier = RestrictionsDAO()
    second = RestrictionsDAO()
    premier.ajouter_restriction(restriction())
    assert second.obtenir_restrictions() == []