from app.AccèsAuxDonnées.DonnéesMémoire import UtilisateursDonnées
from app.Métier.Modèle.Utilisateur import Utilisateur, Role

class UtilisateursDAO:
    def __init__(self, utilisateurs: list[Utilisateur] | None = None):
            self.utilisateurs = utilisateurs if utilisateurs is not None else []

    #get
    def obtenir_tous_utilisateurs(self) -> list[Utilisateur]:
            return self.utilisateurs
    #post
    def créer_utilisateur(self, utilisateur: Utilisateur) -> Utilisateur:
            self.utilisateurs.append(utilisateur)
            return utilisateur

    #what? à revoir
    #get/{id}
    def obtenir_utilisateur_par_id(self, utilisateur_id: int) -> Utilisateur | None:
            return next((u for u in self.utilisateurs if u.id == utilisateur_id), None)

    #put (remplacer)
    def remplacer_utilisateur(self, utilisateur: Utilisateur) -> Utilisateur:
            for index, utilisateur_courrant in enumerate(self.utilisateurs):
                if utilisateur_courrant.id == utilisateur.id:
                        self.utilisateurs[index] = utilisateur
                        return utilisateur
            raise ValueError("Utilisateur est inexistante lors du remplacement.")      

    #patch (modifer)
    """
    def modifier_utilisateur(self, utilisateur_id: int) -> Utilisateur:
           for index, self.utilisateur_courrant in enumerate(self.utilisateurs):
    """            
    
    #delete
    def supprimer_utilisateur(self, utilisateur_id: int) -> None:
           for index, utilisateur in enumerate(self.utilisateurs):
                if utilisateur.id == utilisateur_id:
                    self.utilisateurs.pop(index)
                    return
                return ValueError("Utilisateur est inexistante lors de la suppression.")

