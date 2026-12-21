from app.AccèsAuxDonnées.DonnéesMémoire import PaquetsDonnées
from app.Métier.Modèle.Paquet import Paquet, Visibilité
from app.Métier.Modèle.Carte import Carte
from app.Métier.Exceptions.PaquetsExceptions import PaquetInexistantException, NomPaquetExistantException, IdentifiantPaquetExistantException

class PaquetsDAO:
    def __init__(self, paquets: list[Paquet] | None = None):
        self.paquets = paquets if paquets is not None else []
    # erreur grammaire avec toutes sauf qu'il faut changer les reste donc remis à plus tard
    def obtenir_toutes_les_paquets(self) -> list[Paquet]:
        return self.paquets

    def obtenir_paquet_par_id(self, paquet_id: int) -> Paquet | None:
        return next((p for p in self.paquets if p.id == paquet_id), None)

    def obtenir_paquet_par_nom(self, nom: str) -> Paquet | None:
        return next((p for p in self.paquets if p.nom.casefold() == nom.casefold()), None)

    def ajouter_paquet(self, paquet: Paquet) -> Paquet:
        self.paquets.append(paquet)
        return paquet

    def modifier_paquet(self, paquet: Paquet) -> Paquet:
        for index, existant in enumerate(self.paquets):
            if existant.id == paquet.id:
                self.paquets[index] = paquet
                return paquet
        raise ValueError("Paquet absent du stockage lors de la modification")
    
    def supprimer_paquet(self, paquet_id: int) -> None:
        for index, paquet in enumerate(self.paquets):
            if paquet.id == paquet_id:
                self.paquets.pop(index)
                return
        raise ValueError("Paquet absent du stockage lors de la suppression")




    """
    ne s'applique pas pour paquets
    def remplacer_station(self, station: Station) -> Station:
        for index, courante in enumerate(self.stations):
            if courante.id == station.id:
                self.stations[index] = station
                return station
        raise ValueError("Station absente du stockage lors du remplacement")
    
    """