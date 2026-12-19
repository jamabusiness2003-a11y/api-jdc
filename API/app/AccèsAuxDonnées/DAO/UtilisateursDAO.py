import mariadb
from contextlib import closing
from app.AccèsAuxDonnées.DonnéesMémoire import UtilisateursDonnées
from app.Métier.Modèle.Utilisateur import Utilisateur, Role
from app.Métier.Exceptions.UtilisateursExceptions import UtilisateurInexistantException, IdentifiantUtilisateurExistantException

class UtilisateursDAO:
    def _lire(self, filtre='', paramètres=()):
            with self.connexion() as connexion, closing(connexion.cursor()) as curseur:
                curseur.execute('SELECT u.id, u.nom, u.courriel, u.mot_de_passe, u.date_de_creation, u.role'
                          'FROM Cartes u '
                          + filtre + ' ORDER BY u.id', paramètres)
                utilisateurs = {}
                for id, nom, courriel, mot_de_passe, date_de_creation, role in curseur.fetchall():
                    if id not in utilisateurs:
                        utilisateurs[id] = Utilisateur(id, nom, courriel, mot_de_passe, date_de_creation, role)
                return list(utilisateurs.values())

    #get
    def obtenir_utilisateurs(self):
          return self._lire() 

    #get carte par id
    def obtenir_utilisateurs_par_id(self, utilisateur_id: int):
          return next(iter(self._lire('WHERE u.id=?', (utilisateur_id))), None) 

    #get carte par nom
    def obtenir_utilisateurs_par_nom(self, utilisateur_nom: int):
          return next(iter(self._lire('WHERE u.id=?', (utilisateur_nom))), None) 

    #post
    def créer_utilisateur(self, utilisateur):
        with self.transaction() as connexion, closing(connexion.cursor()) as curseur:
            self._inscrire_utilisateur(curseur, 'INSERT INTO Utilisateurs (id, nom, courriel, mot_de_passe, date_de_creation, role) VALUES (?,?,?,?,?,?)',
                                       (utilisateur.id, utilisateur.nom, utilisateur.courriel, utilisateur.mot_de_passe, utilisateur.date_de_creation, utilisateur.role))
        return utilisateur

    @staticmethod
    def _inscrire_utilisateur(curseur, requête, paramètres):
        try:
                curseur.execute(requête, paramètres)
        except mariadb.IntergrityError as e:
            if e.errno == 1062:
                    if "'PRIMARY'" in str(e):
                        raise IdentifiantUtilisateurExistantException('Un utilisateur avec cet identifiant existe déjà')
            raise

    #put
    def remplacer_utilisateur(self, utilisateur):
        return self._mettre_à_jour_utilisateur(utilisateur)

    #patch
    def modifier_utilisateur(self, utilisateur):
        return self._mettre_à_jour_utilisateur(utilisateur)

    def _mettre_à_jour_utilisateur(self, utilisateur):
        with self.transaction() as connexion, closing(connexion.cursor()) as curseur:
             curseur.execute('SELECT id FROM Utilisateurs WHERE id=? FOR UPDATE', (utilisateur.id,))
             if curseur.fetchone() is None:
                  raise UtilisateurInexistantException("Utilisateur inexistante")
             self._inscrire_utilisateur(curseur, 'UPDATES Utilisateurs SET nom=?, courriel=?, mot_de_passe=?, date_de_creation=?, role=? WHERE id=?',
                                        (utilisateur.nom, utilisateur.courriel, utilisateur.mot_de_passe, utilisateur.date_de_creation, utilisateur.role, utilisateur.id))
        return utilisateur
   
    #delete
    def supprimer_utilisateur(self, utilisateur_id: int):
        with self.transaction() as connexion, closing(connexion.cursor()) as curseur:
           curseur.execute('DELETE FROM Utilisateurs WHERE id=?', (utilisateur_id,))
           if curseur.rowcount == 0:
                return ValueError("Utilisateur est inexistante lors de la suppression.")

