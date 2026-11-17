from app.AccèsAuxDonnées.DonnéesMémoire import CartesDonnées
from app.Métier.Modèle.Carte import Carte

class CartesDAO:
    def __init__(self, cartes: list[Carte] | None = None):
            self.cartes = cartes if cartes is not None else []

    def obtenir_cartes(self) -> list[Carte]:
            return self.cartes

    def créer_carte(self, carte: Carte) -> Carte:
            self.cartes.append(carte)
            return carte

    def obtenir_carte_par_id(self, carte_id: int) -> Carte | None:
            return next((c for c in self.cartes if c.id == carte_id), None)

    def remplacer_carte(self, carte: Carte) -> Carte:
        for index, courante in enumerate(self.cartes):
            if courante.id == carte.id:
                self.cartes[index] = carte
                return carte
        raise ValueError("Carte absente du stockage lors du remplacement")

    # modifier Patch

    def supprimer_carte(self, carte_id: int) -> None:
            for index, carte in enumerate(self.cartes):
                if carte.id == carte_id:
                    self.cartes.pop(index)
                    return
                return ValueError("Cadte absente du stockage lors de la suppression")