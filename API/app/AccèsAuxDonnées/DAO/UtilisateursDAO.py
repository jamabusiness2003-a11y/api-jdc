import mariadb
from contextlib import closing
from app.AccèsAuxDonnées.DonnéesMémoire import UtilisateursDonnées
from app.Métier.Modèle.Utilisateur import Utilisateur, Role
from app.Métier.Exceptions.UtilisateursExceptions import UtilisateurInexistantException, IdentifiantUtilisateurExistantException

class UtilisateursDAO:

    def __init__(self, utilisateurs: list[Utilisateur] | None = None):
        self.utilisateurs = utilisateurs if utilisateurs is not None else []

    #get
    def obtenir_tous_utilisateurs(self) -> list[Utilisateur]:
        return self.utilisateurs

    #get carte par id
    def obtenir_utilisateur_par_id(self, utilisateur_id: int) -> Utilisateur | None:
        return next((u for u in self.utilisateurs if u.id == utilisateur_id), None)

    #get carte par nom
    def obtenir_utilisateur_par_nom(self, nom: str) -> Utilisateur | None:
        return next((u for u in self.utilisateurs if u.nom.casefold() == nom.casefold()), None)

    #post
    def créer_utilisateur(self, utilisateur: Utilisateur) -> Utilisateur:
        self.utilisateurs.append(utilisateur)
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
    def remplacer_utilisateur(self, utilisateur: Utilisateur) -> Utilisateur:
        return self._mettre_à_jour_utilisateur(utilisateur, "remplacement")

    #patch
    def modifier_utilisateur(self, utilisateur: Utilisateur) -> Utilisateur:
        return self._mettre_à_jour_utilisateur(utilisateur, "modification")

    def _mettre_à_jour_utilisateur(self, utilisateur: Utilisateur, action: str) -> Utilisateur:
        for index, existant in enumerate(self.utilisateurs):
            if existant.id == utilisateur.id:
                self.utilisateurs[index] = utilisateur
                return utilisateur
        raise ValueError(f"Utilisateur absent du stockage lors du {action}")
   
    #delete
    def supprimer_utilisateur(self, utilisateur_id: int) -> None:
        for index, utilisateur in enumerate(self.utilisateurs):
            if utilisateur.id == utilisateur_id:
                self.utilisateurs.pop(index)
                return
        raise ValueError("Utilisateur absent du stockage lors de la suppression")

    """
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
    """
