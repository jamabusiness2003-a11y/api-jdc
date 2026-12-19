import pytest

from app.AccèsAuxDonnées.DAO.UtilisateursDAO import UtilisateursDAO
from app.Métier.Exceptions.UtilisateursExceptions import (
    UtilisateurInexistantException,
    IdentifiantUtilisateurExistantException,
    NomUtilisateurExistantException,
)
from app.Métier.Modèle.Utilisateur import Utilisateur, Role
from app.Métier.Services.UtilisateursService import UtilisateursService


def utilisateur(
    id=2,
    nom="Marc-André Gagnon",
    courriel="marc-andre.gagnon@example.com",
    mot_de_passe="Admin#Secure42",
    date_de_creation="2025-02-03",
    role=Role.ADMINISTRATEUR,
):
    return Utilisateur(
        id=id,
        nom=nom,
        courriel=courriel,
        mot_de_passe=mot_de_passe,
        date_de_creation=date_de_creation,
        role=Role(role),
    )


@pytest.fixture
def service():
    return UtilisateursService(UtilisateursDAO([utilisateur()]))


def test_consulter_utilisateur_présent(service: UtilisateursService):
    assert service.obtenir_utilisateur(2).nom == "Marc-André Gagnon"



def test_consulter_utilisateur_absent(service: UtilisateursService):
    with pytest.raises(UtilisateurInexistantException):
        service.obtenir_utilisateur(999)



def test_lister_utilisateurs(service: UtilisateursService):
    assert len(service.lister_utilisateurs()) == 1


def test_créer_identifiant_existant(service: UtilisateursService):
    with pytest.raises(IdentifiantUtilisateurExistantException):
        service.créer_utilisateur(utilisateur(2, "autre", courriel="autre@example.com"))
    assert len(service.lister_utilisateurs()) == 1


def test_créer_nom_existant_insensible_casse(service: UtilisateursService):
    with pytest.raises(NomUtilisateurExistantException):
        service.créer_utilisateur(utilisateur(3, "MARC-ANDRÉ GAGNON", courriel="autre@example.com"))
    assert len(service.lister_utilisateurs()) == 1


def test_créer_utilisateur_valide(service: UtilisateursService):
    service.créer_utilisateur(utilisateur(3, "toto", courriel="toto@example.com"))
    assert service.obtenir_utilisateur(3).nom == "toto"
    assert len(service.lister_utilisateurs()) == 2


def test_création_conserve_identifiant_fourni(service: UtilisateursService):
    créé = service.créer_utilisateur(utilisateur(7107, "choisi", courriel="choisi@example.com", role=Role.ADMINISTRATEUR))
    assert créé.id == 7107 and créé.role == Role.ADMINISTRATEUR
    assert service.obtenir_utilisateur(7107) is créé


def test_supprimer_utilisateur_présent(service: UtilisateursService):
    service.retirer_utilisateur(2)
    with pytest.raises(UtilisateurInexistantException):
        service.obtenir_utilisateur(2)


def test_supprimer_utilisateur_absent(service: UtilisateursService):
    with pytest.raises(UtilisateurInexistantException):
        service.retirer_utilisateur(999)
    assert len(service.lister_utilisateurs()) == 1


def test_instances_dao_indépendantes():
    premier = UtilisateursDAO()
    second = UtilisateursDAO()
    premier.créer_utilisateur(utilisateur())
    assert second.obtenir_tous_utilisateurs() == []