from unittest.mock import Mock
import pytest

from app.Métier.Contrats.RestrictionsDAOContrat import RestrictionsDAOContrat
from app.Métier.Modèle.Restriction import Restriction
from app.Métier.Services.RestrictionsService import RestrictionsService
from app.Métier.Exceptions.RestrictionsExceptions import (
    RestrictionContenantDesCartesException,
    RestrictionInexistantException,
    NomRestrictionExistantException,
    IdentifiantRestrictionExistantException
)

def restriction(id=1, nom="TEST") -> Restriction:
    return Restriction(
        id=id,
        nom=nom,
        description="TestTestTestTestTestTest."
    )

@pytest.fixture
def dao_mock():
    dao = Mock(spec=RestrictionsDAOContrat)
    dao.obtenir_restriction_par_id.return_value = None
    dao.obtenir_restriction_par_nom.return_value = None
    return dao

def test_lister_restrictions(dao_mock):
    liste = [restriction(), restriction(2, "TESTTEST")]
    dao_mock.obtenir_restrictions.return_value = liste
    assert RestrictionsService(dao_mock).lister_restrictions() is liste
    dao_mock.obtenir_restrictions.assert_called_once_with()

def test_obtenir_restriction_présente(dao_mock):
    attendue = restriction()
    dao_mock.obtenir_restriction_par_id.return_value = attendue
    assert RestrictionsService(dao_mock).obtenir_restriction(1) is attendue
    dao_mock.obtenir_restriction_par_id.assert_called_once_with(1)

def test_obtenir_restriction_absente(dao_mock):
    with pytest.raises(RestrictionInexistantException):
        RestrictionsService(dao_mock).obtenir_restriction(999)
    dao_mock.obtenir_restriction_par_id.assert_called_once_with(999)

def test_créer_restriction_valide(dao_mock):
    nouvelle = restriction(1020, "NOUVELLE_TEST")
    dao_mock.ajouter_restriction.return_value = nouvelle
    assert RestrictionsService(dao_mock).créer_restriction(nouvelle) is nouvelle
    dao_mock.obtenir_restriction_par_id.assert_called_once_with(1020)
    dao_mock.obtenir_restriction_par_nom.assert_called_once_with("NOUVELLE_TEST")
    dao_mock.ajouter_restriction.assert_called_once_with(nouvelle)

def test_créer_restriction_avec_identifiant_existant(dao_mock):
    dao_mock.obtenir_restriction_par_id.return_value = restriction()
    with pytest.raises(IdentifiantRestrictionExistantException):
        RestrictionsService(dao_mock).créer_restriction(restriction(1, "AUTRE_TEST"))
    dao_mock.ajouter_restriction.assert_not_called()

def test_créer_restriction_avec_nom_existant(dao_mock):
    dao_mock.obtenir_restriction_par_nom.return_value = restriction()
    with pytest.raises(NomRestrictionExistantException):
        RestrictionsService(dao_mock).créer_restriction(restriction(2, "TEST"))
    dao_mock.ajouter_restriction.assert_not_called()

def test_put_présente_remplace_identifiant_chemin(dao_mock):
    dao_mock.obtenir_restriction_par_id.return_value = restriction()
    dao_mock.remplacer_restriction.side_effect = lambda r: r
    résultat, créée = RestrictionsService(dao_mock).remplacer_restriction(1, restriction(999, "NOUVELLE_TEST"))
    assert créée is False and résultat.id == 1 and résultat.nom == "NOUVELLE_TEST"
    dao_mock.remplacer_restriction.assert_called_once()
    assert dao_mock.remplacer_restriction.call_args.args[0].id == 1
    dao_mock.ajouter_restriction.assert_not_called()

def test_put_absente_crée_identifiant_chemin(dao_mock):
    dao_mock.ajouter_restriction.side_effect = lambda r: r
    résultat, créée = RestrictionsService(dao_mock).remplacer_restriction(77, restriction(1))
    assert créée is True and résultat.id == 77
    dao_mock.ajouter_restriction.assert_called_once()
    dao_mock.remplacer_restriction.assert_not_called()

def test_put_même_nom_autorisé(dao_mock):
    existante = restriction()
    dao_mock.obtenir_restriction_par_nom.return_value = existante
    dao_mock.obtenir_restriction_par_id.return_value = existante
    dao_mock.remplacer_restriction.side_effect = lambda r: r
    résultat, créée = RestrictionsService(dao_mock).remplacer_restriction(1, restriction(99))
    assert créée is False and résultat.id == 1
    dao_mock.remplacer_restriction.assert_called_once()

@pytest.mark.parametrize("présente", [True, False])
def test_put_nom_occupé(dao_mock, présente):
    dao_mock.obtenir_restriction_par_nom.return_value = restriction(2, "TEST_2")
    if présente:
        dao_mock.obtenir_restriction_par_id.return_value = restriction(1)
    with pytest.raises(NomRestrictionExistantException):
        RestrictionsService(dao_mock).remplacer_restriction(1, restriction(99, "TEST_2"))
    dao_mock.ajouter_restriction.assert_not_called()
    dao_mock.remplacer_restriction.assert_not_called()

def test_modifier_restriction_présente(dao_mock):
    dao_mock.obtenir_restriction_par_id.return_value = restriction()
    dao_mock.modifier_restriction.side_effect = lambda r: r
    modification = RestrictionsService(dao_mock).modifier_restriction(1, {"nom": "MODIFIER"})
    assert modification.nom == "MODIFIER"
    dao_mock.modifier_restriction.assert_called_once()
    assert dao_mock.modifier_restriction.call_args.args[0].nom == "MODIFIER"

def test_modifier_restriction_absente(dao_mock):
    with pytest.raises(RestrictionInexistantException):
        RestrictionsService(dao_mock).modifier_restriction(999, {"nom": "MODIFIER"})
    dao_mock.modifier_restriction.assert_not_called()

def test_modifier_restriction_nom_existante(dao_mock):

    dao_mock.obtenir_restriction_par_id.return_value = restriction(1)
    dao_mock.obtenir_restriction_par_nom.return_value = restriction(2, "TEST_2")
        
    with pytest.raises(NomRestrictionExistantException):
        RestrictionsService(dao_mock).modifier_restriction(1, {"nom": "TEST_2"})
    dao_mock.modifier_restriction.assert_not_called()  

def test_retirer_restriction_présente(dao_mock):
    dao_mock.obtenir_restriction_par_id.return_value = restriction()
    assert RestrictionsService(dao_mock).retirer_restriction(1) is None
    dao_mock.supprimer_restriction.assert_called_once_with(1)

def test_retirer_restriction_absente(dao_mock):
    with pytest.raises(RestrictionInexistantException):
        RestrictionsService(dao_mock).retirer_restriction(999)
    dao_mock.supprimer_restriction.assert_not_called()