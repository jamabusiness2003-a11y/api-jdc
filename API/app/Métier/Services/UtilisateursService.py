from dataclasses import replace
from app.AccèsAuxDonnées.DAO.UtilisateursDAO import UtilisateursDAO
from app.Métier.Modèle.Utilisateur import Utilisateur
from app.Métier.Exceptions.UtilisateursExceptions import UtilisateurInexistantException, IdentifiantUtilisateurExistantException, NomUtilisateurExistantException

class UtilisateursService:
    def __init__(self, utilisateurs_dao: UtilisateursDAO | None = None):
        self.utilisateurs_dao = utilisateurs_dao if utilisateurs_dao is not None else UtilisateursDAO()

    #get tous les utilisateurs
    def lister_utilisateurs(self) -> list[Utilisateur]:
        return self.utilisateurs_dao.obtenir_tous_utilisateurs()

    #get un utilisateur par id
    def obtenir_utilisateur(self, utilisateur_id: int) -> Utilisateur:
        utilisateur = self.utilisateurs_dao.obtenir_utilisateur_par_id(utilisateur_id)
        if utilisateur is None:
            raise UtilisateurInexistantException("Utilisateur inexistante")
        return utilisateur

    #post un utilisateur
    def créer_utilisateur(self, utilisateur: Utilisateur) -> Utilisateur:
        if self.utilisateurs_dao.obtenir_utilisateur_par_id(utilisateur.id) is not None:
            raise IdentifiantUtilisateurExistantException("Un utilisateur avec cet identifiant existe déjà.")
        return self.utilisateurs_dao.créer_utilisateur(utilisateur)

    #put remplacer un utilisateur
    def remplacer_utilisateur(self, utilisateur_id: int, utilisateur: Utilisateur) -> tuple[Utilisateur, bool]:
        utilisateur = replace(utilisateur, id=utilisateur_id)
        existante = self.utilisateurs_dao.obtenir_utilisateur_par_id(utilisateur_id)
        if existante is None:
            return self.utilisateurs_dao.créer_utilisateur(utilisateur), True
        return self.utilisateurs_dao.remplacer_utilisateur(utilisateur), False

    #patch modifier un utilisateur

    #supprimer un utilisateur
    def retirer_utilisateur(self, utilisateur_id: int) -> None:
        self.obtenir_utilisateur(utilisateur_id)
        self.utilisateurs_dao.supprimer_utilisateur(utilisateur_id)


