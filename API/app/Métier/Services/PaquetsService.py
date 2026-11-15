from dataclasses import replace
from app.AccèsAuxDonnées.DAO.PaquetsDAO import PaquetsDAO
from app.Métier.Modèle.Paquet import Paquet
from app.Métier.Exceptions.PaquetsExceptions import PaquetInexistanteException, IdentifiantPaquetExistantException, NomPaquetExistantException

class PaquetsService:
    def __init__(self, paquets_dao: PaquetsDAO | None = None):
        self.paquets_dao = paquets_dao if paquets_dao is not None else PaquetsDAO()
        
    def lister_paquets(self) -> list[Paquet]:
        return self.paquets_dao.obtenir_toutes_les_paquets()

    def obtenir_paquet(self, paquet_id: int) -> Paquet:
        paquet = self.paquets_dao.obtenir_paquet_par_id(paquet_id)
        if paquet is None:
            raise PaquetInexistanteException("Paquet inexistant")
        return paquet

    def créer_paquet(self, paquet: Paquet) -> Paquet:
        if self.paquets_dao.obtenir_paquet_par_id(paquet.id) is not None:
            raise IdentifiantPaquetExistantException("Un paquet avec cet identifiant existe déja.")
        if self.paquets_dao.obtenir_station_par_nom(paquet.nom) is not None:
            raise NomPaquetExistantException("Un paquet avec ce nom existe déja.")    
        return self.paquets_dao.ajouter_paquet(paquet)


    def retirer_paquet(self, paquet_id: int) -> None:
        self.obtenir_paquet(paquet_id) # Déclenche l'exception métier si absente.
        self.paquets_dao.supprimer_paquet(paquet_id)

    """
    def remplacer_station(self, station_id: int, station: Station) -> tuple[Station, bool]:
        # L'identifiant de la ressource est déterminé par l'URL, non par le corps.
        station = replace(station, id=station_id)
        homonyme = self.stations_dao.obtenir_station_par_nom(station.nom)
        if homonyme is not None and homonyme.id != station_id:
            raise NomStationExistantException("Une station avec ce nom existe déjà.")
        existante = self.stations_dao.obtenir_station_par_id(station_id)
        if existante is None:
            return self.stations_dao.ajouter_station(station), True
        return self.stations_dao.remplacer_station(station), False
    
    """