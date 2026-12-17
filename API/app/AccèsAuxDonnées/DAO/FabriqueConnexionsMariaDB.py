import mariadb

class FabriqueConnexionsMariaDB:
    def __init__(self, *, host, port, database, user, password):
        self._paramètres = dict(host=host, port=port, database=database, user=user, password=password)

    def obtenir_connexion(self):
        return mariadb.connect(**self._paramètres, autocommit=False)
