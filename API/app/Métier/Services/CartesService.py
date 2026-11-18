from dataclasses import replace
from app.AccèsAuxDonnées.DAO.CartesDAO import CartesDAO
from app.Métier.Modèle.Carte import Carte
from app.Métier.Exceptions.CartesExceptions import CarteInexistanteException, IdentifiantCarteExistantException

class CartesService:
    def __init__(self, cartes_dao: CartesDAO | None = None):
            self.cartes_dao = cartes_dao if cartes_dao is not None else CartesDAO()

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
            existante = self.cartes_dao.obtenir_carte(carte_id)
            if existante is None:
                return self.cartes_dao.créer_carte(carte), True
            return self.cartes_dao.remplacer_carte(carte), False
        

    # PATCH

    def retirer_carte(self, carte_id: int) -> None:
            self.obtenir_carte(carte_id)
            self.cartes_dao.supprimer_carte(carte_id)