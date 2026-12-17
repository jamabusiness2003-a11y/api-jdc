from dataclasses import replace
from app.AccèsAuxDonnées.DAO.CartesDAO import CartesDAO
from app.Métier.Modèle.Carte import Carte, Rareté, Mot_Clef
from app.Métier.Exceptions.CartesExceptions import CarteInexistanteException, IdentifiantCarteExistantException, DroitsInsuffisantsException
from app.Métier.Modèle.Utilisateur import Utilisateur

class CartesService:
    def __init__(self, cartes_dao: CartesDAO | None = None):
            self.cartes_dao = cartes_dao if cartes_dao is not None else CartesDAO()

    def _vérifier_droits(self, utilisateur: Utilisateur,
                         rôles_autorisés: tuple[str, ...],
                         action: str) -> None:
        if not any(rôle in utilisateur.role for rôle in rôles_autorisés):
            raise DroitsInsuffisantsException(
                f"Droits insuffisants pour {action} une station"
            )


    def lister_cartes(self) -> list[Carte]:
            return self.cartes_dao.obtenir_cartes()

    def créer_carte(self, carte: Carte) -> Carte:
            if self.cartes_dao.obtenir_carte_par_id(carte.id) is not None:
                raise IdentifiantCarteExistantException("Une carte avec cet identifiant existe déja.")
            return self.cartes_dao.créer_carte(carte)

    def obtenir_carte(self, carte_id: int) -> Carte:
            carte = self.cartes_dao.obtenir_carte_par_id(carte_id)
            if carte is None:
                raise CarteInexistanteException("Carte inexistante")
            return carte

    def remplacer_carte(self, carte_id: int, carte: Carte) -> tuple[Carte, bool]:
            carte = replace(carte, id=carte_id)
            existante = self.obtenir_carte(carte_id)
            if existante is None:
                return self.cartes_dao.créer_carte(carte), True
            return self.cartes_dao.remplacer_carte(carte), False
        
    def modifier_carte(self, carte_id: int, utilisateur: Utilisateur, *,
                         nom: str | None = None,
                         code_identifiant: str | None = None,
                         rareté: Rareté | None = None,
                         coût: int | None = None,
                         puissance: str | None = None,
                         mots_clefs: list[Mot_Clef] | None = None,
                         texte_effet: str | None = None) -> Carte:
        self._vérifier_droits(utilisateur, ("Administrateur"), "modifier")
        carte = self.obtenir_carte(carte_id)

        modifiée = replace(
            carte,
            nom=carte.nom if nom is None else nom,
            code_identifiant=carte.code_identifiant if code_identifiant is None else code_identifiant,
            rareté=carte.rareté if rareté is None else rareté,
            coût=carte.coût if coût is None else coût,
            puissance=carte.puissance if puissance is None else puissance,
            mots_clefs=carte.mots_clefs if mots_clefs is None else mots_clefs,
            texte_effet=carte.texte_effet if texte_effet is None else texte_effet
        )
        return self.cartes_dao.modifier_carte(modifiée)


    def retirer_carte(self, carte_id: int) -> None:
            self.obtenir_carte(carte_id)
            self.cartes_dao.supprimer_carte(carte_id)