import mariadb
from contextlib import closing
from .DAOMariaDB import DAOMariaDB
from app.Métier.Modèle.Paquet import Paquet, Visibilité
from app.Métier.Modèle.Carte import Carte, Type, Rareté
from app.Métier.Exceptions.PaquetsExceptions import (
    PaquetInexistantException, NomPaquetExistantException, IdentifiantPaquetExistantException
)

class PaquetsDAOMariaDB(DAOMariaDB):
    def _lire(self, filtre='', paramètres=()):
        with self.connexion() as connexion, closing(connexion.cursor()) as curseur:
            curseur.execute(
                'SELECT p.id,p.nom,p.visibilité,'
                'c.id,c.nom,c.type,c.code_identifiant,c.rareté,c.coût,c.puissance,c.mots_clefs,c.texte_effet '
                'FROM Paquets p '
                'LEFT JOIN PaquetsCartes pc ON pc.paquet_id=p.id '
                'LEFT JOIN Cartes c ON c.id=pc.carte_id '
                + filtre + ' ORDER BY p.id, c.id', paramètres)
            paquets = {}
            for (pid, pnom, visibilité,
                 cid, cnom, type, code_identifiant, rareté, coût, puissance, mots_clefs, texte_effet) in curseur.fetchall():
                if pid not in paquets:
                    paquets[pid] = Paquet(pid, pnom, Visibilité(visibilité), cartes=[])
                if cid is not None:
                    paquets[pid].cartes.append(
                        Carte(cid, cnom, Type(type), code_identifiant, Rareté(rareté),
                              coût, puissance, mots_clefs, texte_effet))
            return list(paquets.values())

    def obtenir_toutes_les_paquets(self):
        return self._lire()

    def obtenir_paquet_par_id(self, paquet_id: int):
        return next(iter(self._lire('WHERE p.id=?', (paquet_id,))), None)

    def obtenir_paquet_par_nom(self, nom: str):
        # insensible à la casse grâce à la collation par défaut (utf8mb4_general_ci)
        return next(iter(self._lire('WHERE p.nom=?', (nom,))), None)

    def ajouter_paquet(self, paquet: Paquet):
        with self.transaction() as connexion, closing(connexion.cursor()) as curseur:
            self._écrire_paquet(curseur,
                'INSERT INTO Paquets (id,nom,visibilité) VALUES (?,?,?)',
                (paquet.id, paquet.nom, paquet.visibilité.value))
            self._écrire_cartes(curseur, paquet)
        return paquet

    def modifier_paquet(self, paquet: Paquet):
        with self.transaction() as connexion, closing(connexion.cursor()) as curseur:
            curseur.execute('SELECT id FROM Paquets WHERE id=? FOR UPDATE', (paquet.id,))
            if curseur.fetchone() is None:
                raise PaquetInexistantException("Paquet inexistant")
            self._écrire_paquet(curseur,
                'UPDATE Paquets SET nom=?,visibilité=? WHERE id=?',
                (paquet.nom, paquet.visibilité.value, paquet.id))
            curseur.execute('DELETE FROM PaquetsCartes WHERE paquet_id=?', (paquet.id,))
            self._écrire_cartes(curseur, paquet)
        return paquet

    def supprimer_paquet(self, paquet_id: int):
        with self.transaction() as connexion, closing(connexion.cursor()) as curseur:
            curseur.execute('DELETE FROM PaquetsCartes WHERE paquet_id=?', (paquet_id,))
            curseur.execute('DELETE FROM Paquets WHERE id=?', (paquet_id,))
            if curseur.rowcount == 0:
                raise ValueError('Paquet absent du stockage lors de la suppression')

    @staticmethod
    def _écrire_cartes(curseur, paquet: Paquet):
        curseur.executemany(
            'INSERT INTO PaquetsCartes (paquet_id,carte_id) VALUES (?,?)',
            [(paquet.id, c.id) for c in paquet.cartes])

    @staticmethod
    def _écrire_paquet(curseur, requête, paramètres):
        try:
            curseur.execute(requête, paramètres)
        except mariadb.IntegrityError as e:
            if e.errno == 1062:
                if "'PRIMARY'" in str(e):
                    raise IdentifiantPaquetExistantException('Un paquet avec cet identifiant existe déjà') from e
                if "'nom'" in str(e):
                    raise NomPaquetExistantException('Un paquet avec ce nom existe déjà') from e
            raise