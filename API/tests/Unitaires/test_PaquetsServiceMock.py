from unittest.mock import Mock
import pytest
from app.Métier.Contrats.PaquetsDAOContrat import PaquetsDAOContrat
from app.AccèsAuxDonnées.DAO.PaquetsDAO import PaquetsDAO
from app.Métier.Services.PaquetsService import PaquetsService
from app.Métier.Modèle.Paquet import Paquet
from app.Métier.Modèle.Paquet import Paquet, Visibilité
from app.Métier.Modèle.Carte import Carte, Rareté, Type, Mot_Clef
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
def dao_mock():
    dao = Mock(spec=PaquetsDAOContrat)
    dao.obtenir_paquet_par_id.return_value = None
    dao.obtenir_paquet_par_nom.return_value = None
    return dao


# Scénario : Lister les paquets sans les modifier
# Étant donné que obtenir_toutes_les_paquets retourne liste
# Lorsque PaquetsService.lister_paquets() est appelée
# Alors il transmet exactement la liste fournie par le DAO
# Et obtenir_toutes_les_paquets() du DAO simulé est appelée une seule fois
def test_lister_paquets(dao_mock):
    liste = [paquet(), paquet(2, "village de gobelin", Visibilité.PUB)]
    dao_mock.obtenir_toutes_les_paquets.return_value = liste
    assert PaquetsService(dao_mock).lister_paquets() is liste
    dao_mock.obtenir_toutes_les_paquets.assert_called_once_with()


# Scénario : Consulter un paquet présent
# Étant donné que obtenir_paquet_par_id retourne attendue
# Lorsque PaquetsService.obtenir_paquet() est appelée
# Alors il retourne ce paquet
# Et obtenir_paquet_par_id() du DAO simulé est appelée une seule fois
def test_consulter_présente(dao_mock):
    attendue = paquet()
    dao_mock.obtenir_paquet_par_id.return_value = attendue
    assert PaquetsService(dao_mock).obtenir_paquet(1) is attendue
    dao_mock.obtenir_paquet_par_id.assert_called_once_with(1)


# Scénario : Refuser de consulter un paquet absent
# Étant donné que obtenir_paquet_par_id retourne None
# Lorsque PaquetsService.obtenir_station() est appelée
# Alors l'exception PaquetInexistanteException est lancée
# Et obtenir_paquet_par_id() du DAO simulé est appelée une seule fois
def test_consulter_absente(dao_mock):
    with pytest.raises(PaquetInexistantException):
        PaquetsService(dao_mock).obtenir_paquet(999)
    dao_mock.obtenir_paquet_par_id.assert_called_once_with(999)


# Scénario : Créer un paquet avec l'identifiant fourni
# Étant donné le nouveau paquet avec un identifiant et un nom disponibles
# Et que ajouter_paquet retourne le nouveau
# Lorsque PaquetsService.créer_paquet() est appelée
# Alors le DAO reçoit exactement le paquet fourni
# Et obtenir_paquet_par_id() du DAO simulé est appelée une seule fois
# Et obtenir_paquet_par_nom() du DAO simulé est appelée une seule fois
# Et ajouter_paquet() du DAO simulé est appelée une seule fois
def test_créer_valide(dao_mock):
    nouvelle = paquet(7107, "Nouvelle")
    dao_mock.ajouter_paquet.return_value = nouvelle
    assert PaquetsService(dao_mock).créer_paquet(nouvelle) is nouvelle
    dao_mock.obtenir_paquet_par_id.assert_called_once_with(7107)
    dao_mock.obtenir_paquet_par_nom.assert_called_once_with("Nouvelle")
    dao_mock.ajouter_paquet.assert_called_once_with(nouvelle)


# Scénario : Refuser un identifiant déjà utilisé
# Étant donné que obtenir_paquet_par_id retourne paquet 1 armée de gobelin
# Lorsque PaquetsService.créer_paquet() est appelée avec la paquet 1 Autre gobelin
# Alors l'exception IdentifiantPaquetExistantException est lancée
# Et ajouter_paquet() du DAO simulé n’est pas appelée
def test_créer_identifiant_existant(dao_mock):
    dao_mock.obtenir_paquet_par_id.return_value = paquet()
    with pytest.raises(IdentifiantPaquetExistantException):
        PaquetsService(dao_mock).créer_paquet(paquet(1, "Autre gobelin"))
    dao_mock.ajouter_paquet.assert_not_called()


# Scénario : Refuser un nom déjà utilisé
# Étant donné que obtenir_paquet_par_nom retourne paquet 1 armée de gobelin
# Lorsque PaquetsService.créer_paquet() est appelée avec la paquet 2 armée de gobelin
# Alors l'exception NomPaquetExistantException est lancée
# Et ajouter_paquet() du DAO simulé n’est pas appelée
def test_créer_nom_existant(dao_mock):
    dao_mock.obtenir_paquet_par_nom.return_value = paquet()
    with pytest.raises(NomPaquetExistantException):
        PaquetsService(dao_mock).créer_paquet(paquet(2, "armée de gobelin"))
    dao_mock.ajouter_paquet.assert_not_called()


"""
# Scénario : Remplacer une station présente
# Étant donné que obtenir_station_par_id retourne station 1 Bellechasse
# Et que obtenir_station_par_nom retourne None
# Lorsque StationsService.remplacer_station() est appelée avec sur la station 1 avec la station 999 Nouveau
# Alors l'identifiant du chemin prévaut et le DAO remplace sans ajouter
# Et ajouter_station() du DAO simulé n’est pas appelée
# Et remplacer_station() du DAO simulé est appelée une seule fois
def test_put_présente_remplace_identifiant_chemin(dao_mock):
    dao_mock.obtenir_station_par_id.return_value = station()
    dao_mock.remplacer_station.side_effect = lambda s: s
    résultat, créée = StationsService(dao_mock).remplacer_station(1, station(999, "Nouveau"))
    assert créée is False and résultat.id == 1 and résultat.nom == "Nouveau"
    dao_mock.remplacer_station.assert_called_once()
    assert dao_mock.remplacer_station.call_args.args[0].id == 1
    dao_mock.ajouter_station.assert_not_called()

# Scénario : Créer une station absente avec PUT
# Étant donné que obtenir_station_par_id retourne None (aucune station 77)
# Et que ajouter_station retourne la station reçue en paramètre
# Lorsque StationsService.remplacer_station() est appelée sur la station 77 avec la station 1
# Alors le DAO ajoute une station dont l'identifiant est 77
# Et remplacer_station() du DAO simulé n’est pas appelée
# Et ajouter_station() du DAO simulé est appelée une seule fois
def test_put_absente_crée_identifiant_chemin(dao_mock):
    dao_mock.ajouter_station.side_effect = lambda s: s
    résultat, créée = StationsService(dao_mock).remplacer_station(77, station(1))
    assert créée is True and résultat.id == 77
    dao_mock.ajouter_station.assert_called_once()
    dao_mock.remplacer_station.assert_not_called()

# Scénario : Conserver le nom d'une station lors de son remplacement
# Étant donné que obtenir_station_par_id retourne existante
# Et que obtenir_station_par_nom retourne existante
# Et que remplacer_station retourne la station reçue en paramètre
# Lorsque StationsService.remplacer_station() est appelée sur la station 1 avec la station 99 Bellechasse
# Alors la station est remplacée sans créer de nouvelle station
# Et remplacer_station() du DAO simulé est appelée une seule fois
def test_put_même_nom_autorisé(dao_mock):
    existante = station()
    dao_mock.obtenir_station_par_nom.return_value = existante
    dao_mock.obtenir_station_par_id.return_value = existante
    dao_mock.remplacer_station.side_effect = lambda s: s
    résultat, créée = StationsService(dao_mock).remplacer_station(1, station(99))
    assert créée is False and résultat.id == 1
    dao_mock.remplacer_station.assert_called_once()


# Scénario : Refuser le nom d'une autre station lors d'un PUT
# Étant donné que obtenir_station_par_nom retourne la staion 2 Masson
# Et que obtenir_station_par_id retourne la station 1 Bellechasse
# Lorsque StationsService.remplacer_station() est appelée sur la station 1 avec la station 99 Masson
# Alors l'exception NomStationExistantException est lancée
# Et ajouter_station() du DAO simulé n’est pas appelée
# Et remplacer_station() du DAO simulé n’est pas appelée
# Étant donné que obtenir_station_par_nom retourne la staion 2 Masson
# Et que obtenir_station_par_id retourne None
# Lorsque StationsService.remplacer_station() est appelée sur la station 1 avec la station 99 Masson
# Alors l'exception NomStationExistantException est lancée
# Et ajouter_station() du DAO simulé n’est pas appelée
# Et remplacer_station() du DAO simulé n’est pas appelée
@pytest.mark.parametrize("présente", [True, False])
def test_put_nom_occupé(dao_mock, présente):
    dao_mock.obtenir_station_par_nom.return_value = station(2, "Masson")
    if présente:
        dao_mock.obtenir_station_par_id.return_value = station(1)
    with pytest.raises(NomStationExistantException):
        StationsService(dao_mock).remplacer_station(1, station(99, "Masson"))
    dao_mock.ajouter_station.assert_not_called()
    dao_mock.remplacer_station.assert_not_called()



"""

# Scénario : Supprimer un paquet présent
# Étant donné que obtenir_paquet_par_id retourne paquet()
# Lorsque PaquetsService.retirer_paquet() est appelée sur la paquet 1
# Alors supprimer_paquet() du DAO simulé est appelée une seule fois
# Et retirer_paquet() retourne None
def test_retirer_présente(dao_mock):
    dao_mock.obtenir_paquet_par_id.return_value = paquet()
    assert PaquetsService(dao_mock).retirer_paquet(1) is None
    dao_mock.supprimer_paquet.assert_called_once_with(1)


# Scénario : Refuser de supprimer un paquet absent
# Étant donné que obtenir_paquet_par_id retourne None
# Lorsque PaquetsService.retirer_paquet() est appelée sur le paquet 999
# Alors l'exception PaquetInexistanteException est lancée
# Et supprimer_Paquet() du DAO simulé n’est pas appelée
def test_retirer_absente(dao_mock):
    with pytest.raises(PaquetInexistantException):
        PaquetsService(dao_mock).retirer_paquet(999)
    dao_mock.supprimer_paquet.assert_not_called()