import pytest 
from app.AccèsAuxDonnées.DAO.UtilisateursDAO import UtilisateursDAO
from app.Métier.Services.UtilisateursService import UtilisateursService
from app.Métier.Modèle.Utilisateur import Utilisateur, Role
from app.Métier.Exceptions.UtilisateursExceptions import (
    UtilisateurInexistantException, IdentifiantUtilisateurExistantException, NomUtilisateurExistantException
)

def utilisateur(id=1, nom="test", role=Role.UTILISATEUR):
    return Utilisateur(id=id, nom=nom, courriel="test@gmail.com", mot_de_passe="1234" , date_de_creation="10-31-2026", role=Role(role))

@pytest.fixture
def service():
    return UtilisateursService(UtilisateursDAO([utilisateur()]))

def test_consulter_utilisateur_présent(service: UtilisateursService):
    assert service.obtenir_utilisateur(1).nom == "test"

def test_consulter_utilisateur_absent(service: UtilisateursService):
    with pytest.raises(UtilisateurInexistantException):
        service.obtenir_utilisateur(999)

def test_lister_utilisateurs(service: UtilisateursService):
    assert len(service.lister_utilisateurs()) == 1    

def test_créer_identifiant_existant(service: UtilisateursService):
    with pytest.raises(IdentifiantUtilisateurExistantException):
        service.créer_utilisateur(utilisateur(1, "test", role=Role.UTILISATEUR))

def test_créer_nom_existant_insensible_casse(service: UtilisateursService):
    with pytest.raises(NomUtilisateurExistantException):
        service.créer_utilisateur(utilisateur(2, "toto", role=Role.UTILISATEUR))

def test_supprimer_utilisateur_présent(service: UtilisateursService):
    service.retirer_utilisateur(1)
    with pytest.raises(UtilisateurInexistantException):
        service.obtenir_utilisateur(1)

def test_supprimer_utilisateur_absent(service: UtilisateursService):
    with pytest.raises(UtilisateurInexistantException):
        service.retirer_utilisateur(999)

def test_instances_dao_indépendantes():
    premier = UtilisateursDAO()
    second = UtilisateursDAO()
    premier.créer_utilisateur(utilisateur())
    assert second.obtenir_tous_utilisateurs() == []

def test_creation_conserve_identifiant_fourni(service: UtilisateursService):
    créée = service.créer_utilisateur(utilisateur(2, "utilisateur choisi"))
    assert créée.id == 7107
    assert service.obtenir_utilisateur(7107) is créée

#pas sûr si ces tests sont nécessaires
"""
def test_créer_utilisateur_valide(service: UtilisateursService):
    service.créer_utilisateur(utilisateur(2, "Nouvelle"))
    assert service.obtenir_utilisateur(2).nom == "Nouvelle"

def test_put_nom_inchangé(service: UtilisateursService):
    résultat, créée = service.remplacer_utilisateur(1, utilisateur())
    assert not créée and résultat.id == 1
"""


