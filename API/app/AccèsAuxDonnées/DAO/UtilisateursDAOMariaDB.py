import mariadb
from contextlib import closing
from .DAOMariaDB import DAOMariaDB
from app.Métier.Modèle.Utilisateur import Utilisateur, Role
from app.Métier.Exceptions.UtilisateursExceptions import (
    UtilisateurInexistantException,
    IdentifiantUtilisateurExistantException,
    NomUtilisateurExistantException,
)


class UtilisateursDAOMariaDB(DAOMariaDB):
    def _lire(self, filtre='', paramètres=()):
        with self.connexion() as connexion, closing(connexion.cursor()) as curseur:
            curseur.execute(
                'SELECT u.id, u.nom, u.courriel, u.mot_de_passe, u.date_de_creation, u.role '
                'FROM Utilisateurs u '
                + filtre + ' ORDER BY u.id', paramètres)
            return [
                Utilisateur(id, nom, courriel, mot_de_passe, str(date_de_creation), Role(role))
                for id, nom, courriel, mot_de_passe, date_de_creation, role in curseur.fetchall()
            ]

    def obtenir_tous_utilisateurs(self):
        return self._lire()

    def obtenir_utilisateur_par_id(self, utilisateur_id: int):
        return next(iter(self._lire('WHERE u.id=?', (utilisateur_id,))), None)

    def obtenir_utilisateur_par_nom(self, nom: str):
        # insensible à la casse grâce à la collation par défaut (utf8mb4_general_ci)
        return next(iter(self._lire('WHERE u.nom=?', (nom,))), None)

    def créer_utilisateur(self, utilisateur: Utilisateur):
        with self.transaction() as connexion, closing(connexion.cursor()) as curseur:
            self._écrire_utilisateur(curseur,
                'INSERT INTO Utilisateurs (id, nom, courriel, mot_de_passe, date_de_creation, role) '
                'VALUES (?,?,?,?,?,?)',
                (utilisateur.id, utilisateur.nom, utilisateur.courriel, utilisateur.mot_de_passe,
                 utilisateur.date_de_creation, utilisateur.role.value))
        return utilisateur

    def remplacer_utilisateur(self, utilisateur: Utilisateur):
        return self._mettre_à_jour(utilisateur)

    def modifier_utilisateur(self, utilisateur: Utilisateur):
        return self._mettre_à_jour(utilisateur)

    def _mettre_à_jour(self, utilisateur: Utilisateur):
        with self.transaction() as connexion, closing(connexion.cursor()) as curseur:
            curseur.execute('SELECT id FROM Utilisateurs WHERE id=? FOR UPDATE', (utilisateur.id,))
            if curseur.fetchone() is None:
                raise UtilisateurInexistantException('Utilisateur inexistant')
            self._écrire_utilisateur(curseur,
                'UPDATE Utilisateurs SET nom=?, courriel=?, mot_de_passe=?, date_de_creation=?, role=? '
                'WHERE id=?',
                (utilisateur.nom, utilisateur.courriel, utilisateur.mot_de_passe,
                 utilisateur.date_de_creation, utilisateur.role.value, utilisateur.id))
        return utilisateur

    def supprimer_utilisateur(self, utilisateur_id: int):
        with self.transaction() as connexion, closing(connexion.cursor()) as curseur:
            curseur.execute('DELETE FROM Utilisateurs WHERE id=?', (utilisateur_id,))
            if curseur.rowcount == 0:
                raise ValueError('Utilisateur absent du stockage lors de la suppression')

    @staticmethod
    def _écrire_utilisateur(curseur, requête, paramètres):
        try:
            curseur.execute(requête, paramètres)
        except mariadb.IntegrityError as e:
            if e.errno == 1062:
                if "'PRIMARY'" in str(e):
                    raise IdentifiantUtilisateurExistantException(
                        'Un utilisateur avec cet identifiant existe déjà') from e
                if "'nom'" in str(e):
                    raise NomUtilisateurExistantException(
                        'Un utilisateur avec ce nom existe déjà') from e
            raise