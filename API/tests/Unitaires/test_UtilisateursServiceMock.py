from unittest.mock import Mock

import pytest

from app.Métier.Contrats.UtilisateursDAOContrat import UtilisateursDAOContrat
from app.Métier.Exceptions.UtilisateursExceptions import (
    UtilisateurInexistantException,
    IdentifiantUtilisateurExistantException,
    NomUtilisateurExistantException,
)
from app.Métier.Modèle.Utilisateur import Utilisateur, Role
from app.Métier.Services.UtilisateursService import UtilisateursService


def utilisateur(id=1, nom="test", role=Role.UTILISATEUR):
    return Utilisateur(
        id=id,
        nom=nom,
        courriel=f"{nom}@gmail.com",
        mot_de_passe="1234",
        date_de_creation="2026-10-31",
        role=role,
    )


@pytest.fixture
def dao_mock():
    dao = Mock(spec=UtilisateursDAOContrat)
    dao.obtenir_utilisateur_par_id.return_value = None
    dao.obtenir_utilisateur_par_nom.return_value = None
    return dao


@pytest.fixture
def service(dao_mock):
    return UtilisateursService(dao_mock)



def test_lister_utilisateurs(dao_mock, service):
    liste = [utilisateur(), utilisateur(2, "toto")]
    dao_mock.obtenir_tous_utilisateurs.return_value = liste
    assert service.lister_utilisateurs() is liste
    dao_mock.obtenir_tous_utilisateurs.assert_called_once_with()


def test_consulter_utilisateur_présent(dao_mock, service):
    attendu = utilisateur()
    dao_mock.obtenir_utilisateur_par_id.return_value = attendu
    assert service.obtenir_utilisateur(1) is attendu
    dao_mock.obtenir_utilisateur_par_id.assert_called_once_with(1)


def test_consulter_utilisateur_absent(dao_mock, service):
    with pytest.raises(UtilisateurInexistantException):
        service.obtenir_utilisateur(999)
    dao_mock.obtenir_utilisateur_par_id.assert_called_once_with(999)


@pytest.mark.parametrize("role", list(Role))
def test_créer_valide_conserve_identifiant(dao_mock, service, role):
    nouveau = utilisateur(7107, "nouveau", role)
    dao_mock.créer_utilisateur.return_value = nouveau
    créé = service.créer_utilisateur(nouveau)
    assert créé is nouveau and créé.id == 7107 and créé.role == role
    dao_mock.obtenir_utilisateur_par_id.assert_called_once_with(7107)
    dao_mock.obtenir_utilisateur_par_nom.assert_called_once_with("nouveau")
    dao_mock.créer_utilisateur.assert_called_once_with(nouveau)


def test_créer_identifiant_existant(dao_mock, service):
    dao_mock.obtenir_utilisateur_par_id.return_value = utilisateur()
    with pytest.raises(IdentifiantUtilisateurExistantException):
        service.créer_utilisateur(utilisateur(1, "autre"))
    dao_mock.créer_utilisateur.assert_not_called()


def test_créer_nom_existant(dao_mock, service):
    dao_mock.obtenir_utilisateur_par_nom.return_value = utilisateur()
    with pytest.raises(NomUtilisateurExistantException):
        service.créer_utilisateur(utilisateur(2, "test"))
    dao_mock.créer_utilisateur.assert_not_called()


def test_supprimer_utilisateur_présent(dao_mock, service):
    dao_mock.obtenir_utilisateur_par_id.return_value = utilisateur()
    assert service.retirer_utilisateur(1) is None
    dao_mock.supprimer_utilisateur.assert_called_once_with(1)


def test_supprimer_utilisateur_absent(dao_mock, service):
    with pytest.raises(UtilisateurInexistantException):
        service.retirer_utilisateur(999)
    dao_mock.supprimer_utilisateur.assert_not_called()