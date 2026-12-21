from contextlib import contextmanager
from .FabriqueConnexionsMariaDB import FabriqueConnexionsMariaDB

class DAOMariaDB:
    def __init__(self, fabrique: FabriqueConnexionsMariaDB):
        self.fabrique = fabrique

    @contextmanager
    def connexion(self):
        connexion = self.fabrique.obtenir_connexion()
        try:
            yield connexion
        finally:
            connexion.close()

    @contextmanager
    def transaction(self):
        with self.connexion() as connexion:
            try:
                yield connexion
                connexion.commit()
            except BaseException:
                connexion.rollback()
                raise
