from contextlib import closing

import pytest

from app.AccèsAuxDonnées.DAO.DAOMariaDB import DAOMariaDB
from app.AccèsAuxDonnées.DAO.FabriqueConnexionsMariaDB import FabriqueConnexionsMariaDB
from app.AccèsAuxDonnées.DAO.PaquetsDAOMariaDB import PaquetsDAOMariaDB
from app.Métier.Modèle.Utilisateur import Utilisateur
from app.Sécurité.ValidateurJetonsJWT import ValidateurJetonsJWT
from app.configuration import paramètres_bd
from tests.Outils.jetons import générer_clé, jwks, signer
"""
Les test ne se sont pas ajouté dans docker (connais pas la raison)

"""
@pytest.fixture
def fabrique_test():
    paramètres = paramètres_bd()
    if (paramètres['host'], paramètres['database'], paramètres['user']) != (
        'bd-tests', 'apijdc_tests', 'api_tests'
    ):
        raise RuntimeError('Cible MariaDB de tests obligatoire')
    return FabriqueConnexionsMariaDB(**paramètres)


def nettoyer(fabrique):
    dao = DAOMariaDB(fabrique)

    with dao.transaction() as connexion:
        with closing(connexion.cursor()) as curseur:
            curseur.execute('SELECT DATABASE()')

            if curseur.fetchone()[0] != 'apijdc_tests':
                raise RuntimeError(
                    'Nettoyage interdit hors de la BD de tests'
                )

            curseur.execute('DELETE FROM Paquets')
            curseur.execute('DELETE FROM Cartes')
            curseur.execute('DELETE FROM Restrictions')
            curseur.execute('DELETE FROM Utilisateurs')

@pytest.fixture
def dao_mariadb(fabrique_test):
    nettoyer(fabrique_test)
    try:
        yield PaquetsDAOMariaDB(fabrique_test)
    finally:
        nettoyer(fabrique_test)

@pytest.fixture
def dao(dao_mariadb):
    return dao_mariadb

@pytest.fixture
def fabriquer_utilisateur():
    def fabriquer(*rôles):
        return Utilisateur('utilisateur-test', list(rôles))
    return fabriquer

@pytest.fixture
def administrateur(fabriquer_utilisateur):
    return fabriquer_utilisateur('admin')

@pytest.fixture(scope='session')
def clés_rsa_test():
    return générer_clé(), générer_clé()

@pytest.fixture(scope='session')
def configuration_auth_test():
    return dict(issuer='https://auth.test/', audience='api-test',
                jwks_url='https://auth.test/jwks', roles_claim='test/roles')

@pytest.fixture
def validateur_test(clés_rsa_test, configuration_auth_test, monkeypatch):
    validateur = ValidateurJetonsJWT(**configuration_auth_test)
    # Simuler uniquement la récupération du document JWKS.
    monkeypatch.setattr(validateur.jwks, 'fetch_data', lambda: jwks(clés_rsa_test[0]))
    return validateur

@pytest.fixture
def fabriquer_jeton(clés_rsa_test, configuration_auth_test):
    def fabriquer(*rôles, autre_clé=False, **options):
        return signer(clés_rsa_test[int(autre_clé)], configuration_auth_test,
                      rôles, **options)
    return fabriquer

@pytest.fixture
def fabriquer_entêtes(fabriquer_jeton):
    def fabriquer(*rôles, **options):
        return {'Authorization': 'Bearer ' + fabriquer_jeton(*rôles, **options)}
    return fabriquer
