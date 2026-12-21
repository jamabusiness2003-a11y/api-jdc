from contextlib import closing

import mariadb
import pytest

from app.AccèsAuxDonnées.DAO.CartesDAO import CartesDAO
from app.AccèsAuxDonnées.DAO.PaquetsDAOMariaDB import PaquetsDAOMariaDB
from app.Métier.Exceptions.CartesExceptions import IdentifiantCarteExistantException
from app.Métier.Exceptions.PaquetsExceptions import (
    IdentifiantPaquetExistantException,
    NomPaquetExistantException,
    PaquetInexistantException,
)
from app.Métier.Modèle.Carte import Carte, Rareté, Type
from app.Métier.Modèle.Paquet import Paquet, Visibilité
"""
dit que La table Paquet n'existe pas ()




"""


def carte(id=1, nom='Gobelin Fantassin'):
    return Carte(id, nom, Type.INVOCATION, f'PP01-{id:03}', Rareté.COMMUNE,
                 2, '200', [], '')


def paquet(id=1, nom='Érable', cartes=None):
    return Paquet(id, nom, Visibilité.PUB, cartes if cartes is not None else [carte()])


@pytest.fixture
def dao_paquets(dao_mariadb):
    # dao_mariadb nettoie la BD avant et après chaque test
    return dao_mariadb


@pytest.fixture
def dao_cartes(dao_mariadb, fabrique_test):
    return CartesDAO(fabrique_test)


@pytest.fixture
def avec_cartes(dao_cartes):
    # Les cartes doivent exister avant d'être référencées par un paquet.
    for c in (carte(1), carte(2, 'Gobelin Sorcier'), carte(3, 'Gobelin Archer')):
        dao_cartes.créer_carte(c)

"""

# ---------- Paquets ----------

# Étant donné un paquet existant
# Lorsque PaquetsDAOMariaDB.ajouter_paquet() reçoit le même identifiant
# Alors une exception d'identifiant est lancée
def test_identifiant_dupliqué(dao_paquets, avec_cartes):
    dao_paquets.ajouter_paquet(paquet())
    with pytest.raises(IdentifiantPaquetExistantException):
        dao_paquets.ajouter_paquet(paquet(1, 'Autre'))
    assert dao_paquets.obtenir_toutes_les_paquets() == [paquet()]


# Étant donné un paquet Érable
# Lorsque le DAO recherche ou ajoute un nom de casse différente
# Alors la recherche réussit et le doublon est refusé
# Et un nom sans accent reste distinct
def test_casse_et_accents(dao_paquets, avec_cartes):
    dao_paquets.ajouter_paquet(paquet())
    assert dao_paquets.obtenir_paquet_par_nom('ÉRABLE') == paquet()
    with pytest.raises(NomPaquetExistantException):
        dao_paquets.ajouter_paquet(paquet(2, 'ÉRABLE'))
    assert dao_paquets.obtenir_paquet_par_nom('Erable') is None
    dao_paquets.ajouter_paquet(paquet(2, 'Erable'))
    assert len(dao_paquets.obtenir_toutes_les_paquets()) == 2


# Étant donné une BD vide
# Lorsque SQL lie un paquet à une carte inexistante
# Alors la clé étrangère interdit l'insertion
def test_clé_étrangère(dao_paquets, avec_cartes):
    dao_paquets.ajouter_paquet(paquet())
    with pytest.raises(mariadb.IntegrityError):
        with dao_paquets.transaction() as c, closing(c.cursor()) as q:
            q.execute('INSERT INTO PaquetsCartes (paquet_id, carte_id) VALUES (?, ?)', (1, 999))


# Étant donné un paquet avec trois cartes
# Lorsque le DAO le relit
# Alors toutes les cartes sont retrouvées
def test_paquet_avec_plusieurs_cartes(dao_paquets, avec_cartes):
    attendu = paquet(1, 'Armée', [carte(1), carte(2, 'Gobelin Sorcier'), carte(3, 'Gobelin Archer')])
    dao_paquets.ajouter_paquet(attendu)
    assert dao_paquets.obtenir_paquet_par_id(1) == attendu
    assert len(dao_paquets.obtenir_paquet_par_id(1).cartes) == 3


# Étant donné un paquet enregistré
# Lorsque PaquetsDAOMariaDB.supprimer_paquet() est appelée
# Alors le paquet disparaît mais ses cartes existent toujours
def test_suppression_conserve_les_cartes(dao_paquets, dao_cartes, avec_cartes):
    dao_paquets.ajouter_paquet(paquet())
    dao_paquets.supprimer_paquet(1)
    assert dao_paquets.obtenir_paquet_par_id(1) is None
    assert dao_cartes.obtenir_carte_par_id(1) == carte()


# Étant donné une BD sans paquet
# Lorsque le DAO supprime un paquet inexistant
# Alors une ValueError est lancée
def test_suppression_paquet_absent(dao_paquets):
    with pytest.raises(ValueError):
        dao_paquets.supprimer_paquet(999)


# Étant donné un paquet avec une carte
# Lorsque modifier_paquet() remplace son nom et ses cartes
# Alors la nouvelle version est stockée et les anciens liens disparaissent
def test_modification_remplace_les_cartes(dao_paquets, avec_cartes):
    dao_paquets.ajouter_paquet(paquet())
    modifié = paquet(1, 'Renommé', [carte(2, 'Gobelin Sorcier'), carte(3, 'Gobelin Archer')])
    dao_paquets.modifier_paquet(modifié)
    assert dao_paquets.obtenir_paquet_par_id(1) == modifié
    with dao_paquets.connexion() as c, closing(c.cursor()) as q:
        q.execute('SELECT carte_id FROM PaquetsCartes WHERE paquet_id=1 ORDER BY carte_id')
        assert q.fetchall() == [(2,), (3,)]


# Étant donné une BD sans paquet
# Lorsque le DAO modifie un paquet inexistant
# Alors PaquetInexistantException est lancée
def test_modification_paquet_absent(dao_paquets, avec_cartes):
    with pytest.raises(PaquetInexistantException):
        dao_paquets.modifier_paquet(paquet(999))


# Étant donné un paquet enregistré et une nouvelle instance de DAO
# Lorsque la nouvelle instance lit le paquet
# Alors les données persistent
def test_persistance(dao_paquets, fabrique_test, avec_cartes):
    dao_paquets.ajouter_paquet(paquet())
    assert PaquetsDAOMariaDB(fabrique_test).obtenir_paquet_par_id(1) == paquet()


# Étant donné un paquet déjà enregistré
# Lorsque le DAO ajoute un paquet dont la 2e carte n'existe pas
# Alors la transaction annule toutes les insertions de cette opération
def test_rollback(dao_paquets, avec_cartes):
    attendu = paquet()
    dao_paquets.ajouter_paquet(attendu)
    with pytest.raises(mariadb.IntegrityError):
        dao_paquets.ajouter_paquet(paquet(2, 'Autre', [carte(2, 'Gobelin Sorcier'), carte(999)]))
    assert dao_paquets.obtenir_toutes_les_paquets() == [attendu]
    with dao_paquets.connexion() as c, closing(c.cursor()) as q:
        q.execute('SELECT paquet_id, carte_id FROM PaquetsCartes ORDER BY carte_id')
        assert q.fetchall() == [(1, 1)]


# ---------- Cartes ----------

# Étant donné une carte existante
# Lorsque CartesDAOMariaDB.créer_carte() reçoit le même identifiant
# Alors une exception d'identifiant est lancée
def test_carte_identifiant_dupliqué(dao_cartes):
    dao_cartes.créer_carte(carte())
    with pytest.raises(IdentifiantCarteExistantException):
        dao_cartes.créer_carte(carte(1, 'Autre'))
    assert dao_cartes.obtenir_cartes() == [carte()]


# Étant donné une BD vide
# Lorsque SQL insère une carte qui n'appartient à aucun paquet
# Alors la carte est conservée
def test_carte_sans_paquet(dao_cartes):
    dao_cartes.créer_carte(carte())
    assert dao_cartes.obtenir_carte_par_id(1) == carte()


# Étant donné une carte référencée par un paquet
# Lorsque CartesDAOMariaDB.supprimer_carte() est appelée
# Alors la clé étrangère interdit la suppression
def test_suppression_carte_référencée(dao_cartes, dao_paquets, avec_cartes):
    dao_paquets.ajouter_paquet(paquet())
    with pytest.raises(mariadb.IntegrityError):
        dao_cartes.supprimer_carte(1)
    assert dao_cartes.obtenir_carte_par_id(1) == carte()


# Étant donné une carte non référencée
# Lorsque le DAO la supprime
# Alors elle disparaît, et une seconde suppression lève une ValueError
def test_suppression_carte(dao_cartes):
    dao_cartes.créer_carte(carte())
    dao_cartes.supprimer_carte(1)
    assert dao_cartes.obtenir_carte_par_id(1) is None
    with pytest.raises(ValueError):
        dao_cartes.supprimer_carte(1)






"""
