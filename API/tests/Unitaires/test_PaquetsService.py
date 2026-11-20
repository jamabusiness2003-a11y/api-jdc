import pytest
from app.Métier.Modèle.Carte import Carte, Rareté, Type, Mot_Clef
from app.AccèsAuxDonnées.DAO.PaquetsDAO import PaquetsDAO
from app.Métier.Services.PaquetsService import PaquetsService
from app.Métier.Modèle.Paquet import Paquet, Visibilité
from app.Métier.Exceptions.PaquetsExceptions import (
    PaquetInexistantException, IdentifiantPaquetExistantException, NomPaquetExistantException
)

def paquet(id=1, nom="armée de gobelin", visibilité=Visibilité.PUB):
    return Paquet(id=id, nom=nom, visibilité=Visibilité(visibilité), cartes=[Carte(
                id=1,
                nom="Gobelin Fantassin",
                type=Type.INVOCATION,
                code_identifiant="PP01-001",
                rareté=Rareté.COMMUNE,
                coût=2,
                puissance="200",
                mots_clefs=[Mot_Clef.L_CAMOUFLÉE],
                texte_effet="")])

@pytest.fixture
def service():
    return PaquetsService(PaquetsDAO([paquet()]))

def test_consulter_paquet_présent(service: PaquetsService):
    assert service.obtenir_paquet(1).nom == "armée de gobelin"

def test_consulter_paquet_absent(service: PaquetsService):
    with pytest.raises(PaquetInexistantException):
        service.obtenir_paquet(999)

def test_lister_paquets(service: PaquetsService):
    assert len(service.lister_paquets()) == 1

def test_créer_identifiant_existant(service: PaquetsService):
    with pytest.raises(IdentifiantPaquetExistantException):
        service.créer_paquet(paquet(1, "armée de gobelin", Visibilité.PUB))

def test_créer_nom_existant_insensible_casse(service: PaquetsService):
    with pytest.raises(NomPaquetExistantException):
        service.créer_paquet(paquet(2, "ARMÉE DE GOBELIN", Visibilité.PUB))

def test_créer_paquet_valide(service: PaquetsService):
    service.créer_paquet(paquet(2,"poubelle"))
    assert service.obtenir_paquet(2).nom == "poubelle"

def test_supprimer_paquet_présent(service: PaquetsService):
    service.retirer_paquet(1)
    with pytest.raises(PaquetInexistantException):
        service.obtenir_paquet(1)

def test_supprimer_paquet_absent(service: PaquetsService):
    with pytest.raises(PaquetInexistantException):
        service.retirer_paquet(999)

def test_instances_dao_indépendantes():
    premier = PaquetsDAO()
    second = PaquetsDAO()
    premier.ajouter_paquet(paquet())
    assert second.obtenir_toutes_les_paquets() == []

def test_creation_conserve_identifiant_fourni(service: PaquetsService):
    créée = service.créer_paquet(paquet(2, "paquet choisi"))
    assert créée.id == 7107
    assert service.obtenir_paquet(7107) is créée

