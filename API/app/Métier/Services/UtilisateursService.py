from dataclasses import replace
from app.AccèsAuxDonnées.DAO.UtilisateursDAO import UtilisateursDAO
from app.Métier.Modèle.Utilisateur import Utilisateur, Role
from app.Métier.Exceptions.UtilisateursExceptions import UtilisateurInexistantException, IdentifiantUtilisateurExistantException, NomUtilisateurExistantException, droitInsuffisantException
from app.Métier.Contrats import UtilisateursDAOContrat

class UtilisateursService:
    def __init__(self, utilisateurs_dao: UtilisateursDAO | None = None):
        self.utilisateurs_dao = utilisateurs_dao if utilisateurs_dao is not None else UtilisateursDAO()

    def _vérifier_droits(self, utilisateur: Utilisateur,
                         rôles_autorisés: tuple[Role, ...],
                         action: str) -> None:
        if utilisateur.role not in rôles_autorisés:
            raise droitInsuffisantException(
                f"Droits insuffisants pour {action} un utilisateur"
            )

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
        if self.utilisateurs_dao.obtenir_utilisateur_par_nom(utilisateur.nom) is not None:
            raise NomUtilisateurExistantException("Un utilisateur avec ce nom existe déjà.")
        return self.utilisateurs_dao.créer_utilisateur(utilisateur)

    #put remplacer un utilisateur
    def remplacer_utilisateur(self, utilisateur_id: int, utilisateur: Utilisateur) -> tuple[Utilisateur, bool]:
        utilisateur = replace(utilisateur, id=utilisateur_id)
        existante = self.utilisateurs_dao.obtenir_utilisateur_par_id(utilisateur_id)
        if existante is None:
            return self.utilisateurs_dao.créer_utilisateur(utilisateur), True
        return self.utilisateurs_dao.remplacer_utilisateur(utilisateur), False

    #patch modifier un utilisateur
    def modifier_utilisateur(self, utilisateur_id: int, utilisateur: Utilisateur, *,
                             nom: str |  None = None, 
                             courriel: str | None = None, 
                             mot_de_passe: str | None = None, 
                             date_de_creation: str | None = None, 
                             role: Role | None = None) -> Utilisateur:
        self._vérifier_droits(utilisateur, (Role.ADMINISTRATEUR,), "modifier")
        utilisateur = self.obtenir_utilisateur(utilisateur_id)

        modifiée = replace(
            utilisateur,
            nom=utilisateur.nom if nom is None else nom,
            courriel=utilisateur.courriel if courriel is None else courriel,
            mot_de_passe=utilisateur.mot_de_passe if mot_de_passe is None else mot_de_passe,
            date_de_creation=utilisateur.date_de_creation if date_de_creation is None else date_de_creation,
            role=utilisateur.role if role is None else role,
        )
        return self.utilisateurs_dao.modifier_utilisateur(modifiée)

    #supprimer un utilisateur
    def retirer_utilisateur(self, utilisateur_id: int) -> None:
        self.obtenir_utilisateur(utilisateur_id)
        self.utilisateurs_dao.supprimer_utilisateur(utilisateur_id)


