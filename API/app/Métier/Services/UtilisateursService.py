from dataclasses import replace
from app.AccèsAuxDonnées.DAO import UtilisateursDAO
from app.Métier.Modèle.Utilisateur import Utilisateur
from app.Métier.Exceptions.UtilisateursExceptions import UtilisateurInexistantException, IdentifiantUtilisateurExistantException, NomUtilisateurExistantException

#get tous les utilisateurs 
def lister_utilisateurs() -> list[Utilisateur]:
    return UtilisateursDAO.obtenir_tous_utilisateurs()

#get un utilisateur par id
def obtenir_utilisateur(utilisateur_id: int) -> Utilisateur:
    utilisateur = UtilisateursDAO.obtenir_utilisateur_par_id(utilisateur_id)
    if utilisateur is None:
        raise UtilisateurInexistantException("Utilisateur inexistante")
    return utilisateur

#post un utilisateur
def créer_utilisateur(utilisateur: Utilisateur) -> Utilisateur:
    if UtilisateursDAO.obtenir_utilisateur_par_id(utilisateur.id) is not None:
        raise IdentifiantUtilisateurExistantException("Un utilisateur avec cet identifiant existe déjà.")
    return UtilisateursDAO.créer_utilisateur(utilisateur)

#put remplacer un utilisateur
def remplacer_utilisateur(utilisateur_id: int, utilisateur: Utilisateur) -> tuple[Utilisateur, bool]:
    utilisateur = replace(utilisateur, id=utilisateur_id)
    existante = UtilisateursDAO.obtenir_utilisateur_par_id(utilisateur_id)
    if existante is None:
        return UtilisateursDAO.créer_utilisateur(utilisateur), True
    return UtilisateursDAO.remplacer_utilisateur(utilisateur), False

#supprimer un utilisateur
def retirer_utilisateur(utilisateur_id: int) -> None:
    obtenir_utilisateur(utilisateur_id)
    UtilisateursDAO.supprimer_utilisateur(utilisateur_id)


