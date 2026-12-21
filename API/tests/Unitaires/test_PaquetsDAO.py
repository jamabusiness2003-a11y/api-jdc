import pytest
from app.AccèsAuxDonnées.DAO.PaquetsDAO import PaquetsDAO
from app.Métier.Modèle.Paquet import Paquet
from app.Métier.Modèle.Paquet import Paquet, Visibilité
from app.Métier.Modèle.Carte import Carte, Rareté, Type, Mot_Clef



def paquet(id=1, nom="armée de gobelin", visibilité=Visibilité.PUB):
    return Paquet(id=id, nom=nom, visibilité=Visibilité(visibilité), cartes=[Carte(
                id=1,
                nom="Gobelin Fantassin",
                type=Type.INVOCATION,
                code_identifiant="PP01-001",
                rareté=Rareté.COMMUNE,
                coût=2,
                puissance="200",
                mots_clefs=[Mot_Clef.L_CAMOUFLÉE],
                texte_effet="")])


# Scénario : Une collection initialement vide ne contient aucun paquet
# Étant donné un DAO sans données
# Lorsque PaquetsDAO.obtenir_toutes_les_paquets() est appelée
# Alors la collection est vide 
def test_collection_vide():
    dao = PaquetsDAO()
    assert dao.obtenir_toutes_les_paquets() == []


# Scénario : Retrouver les paquets par identifiant et nom
# Étant donné deux paquets enregistrées
# Lorsque PaquetsDAO.obtenir_paquet_par_id() est appelée avec un id existant
# Alors le DAO retourne le bon paquet; 
# Lorsque PaquetsDAO.obtenir_paquet_par_nom() est appelée avec un nom existant
# Alors le DAO retourne le bon paquet; 
# Lorsque PaquetsDAO.obtenir_paquet_par_id() est appelée avec un id inexistant
# Alors le DAO retourne None
# Lorsque PaquetsDAO.obtenir_paquet_par_nom() est appelée avec un nom inexistant
# Alors le DAO retourne None; 
def test_recherches_présentes_et_absentes():
    a, b = paquet(), paquet(2, "village de gobelin", Visibilité.PUB)
    dao = PaquetsDAO([a, b])
    assert dao.obtenir_paquet_par_id(1) is a
    assert dao.obtenir_paquet_par_id(2) is b
    assert dao.obtenir_paquet_par_nom("ARMÉE DE GOBELIN") is a
    assert dao.obtenir_paquet_par_nom("village de gobelin") is b
    assert dao.obtenir_paquet_par_id(999) is None
    assert dao.obtenir_paquet_par_nom("Inconnue") is None


# Scénario : Ajouter un paquet au DAO
# Étant donné un DAO vide
# Lorsque PaquetsDAO.ajouter_paquet() est appelée
# Alors le paquet retourné est le même 
# Et elle est dans la collection
def test_ajouter_et_lister():
    dao = PaquetsDAO()
    ajoutée = paquet()
    assert dao.ajouter_paquet(ajoutée) is ajoutée
    assert dao.obtenir_toutes_les_paquets() == [ajoutée]


"""
# Scénario : Remplacer une station sans toucher aux autres
# Étant donné deux stations
# Lorsque StationsDAO.remplacer_station() est appelée
# Alors son contenu est remplacé 
# Et la seconde reste inchangée
def test_remplacer_station_présente():
    autre = station(2, "Masson")
    dao = StationsDAO([station(), autre])
    nouvelle = station(1, "Nouveau")
    assert dao.remplacer_station(nouvelle) is nouvelle
    assert dao.obtenir_toutes_les_stations() == [nouvelle, autre]

# Scénario : Refuser de remplacer une station absente
# Étant donné un DAO contenant une station
# Et qu'aucune station 999 n'existe 
# Lorsque StationsDAO.remplacer_station() est appelée sur la station 999
# Alors une ValueError est levée 
# Et la collection est inchangée
def test_remplacer_absente():
    existante = station()
    dao = StationsDAO([existante])
    with pytest.raises(ValueError):
        dao.remplacer_station(station(999))
    assert dao.obtenir_toutes_les_stations() == [existante]

"""

# Scénario : Supprimer un paquet sans toucher aux autres
# Étant donné deux paquets
# Lorsque PaquetsDAO.supprimer_paquet() est appelée sur le premier
# Alors le premier paquet est supprimée
# Et la collection contient seulement le second
def test_supprimer_présente():
    autre = paquet(2, "village de gobelin", Visibilité.PUB)
    dao = PaquetsDAO([paquet(), autre])
    assert dao.supprimer_paquet(1) is None
    assert dao.obtenir_toutes_les_paquets() == [autre]


# Scénario : Refuser de supprimer un paquet absent
# Étant donné un DAO contenant un paquet
# Et qu'aucun paquet 999 n'existe 
# Lorsque PaquetsDAO.supprimer_paquet() est appelée sur le paquet 999
# Alors une ValueError est levée 
# Et la collection est inchangée
def test_supprimer_absente():
    existante = paquet()
    dao = PaquetsDAO([existante])
    with pytest.raises(ValueError):
        dao.supprimer_paquet(999)
    assert dao.obtenir_toutes_les_paquets() == [existante]


# Scénario : Deux DAO créés sans collection ne partagent pas leurs données
# Étant donné deux instance du DAO
# Lorsque PaquetsDAO.ajouter_paquet() est appelée sur le premier
# Alors le second reste vide
def test_instances_indépendantes():
    première, seconde = PaquetsDAO(), PaquetsDAO()
    première.ajouter_paquet(paquet())
    assert seconde.obtenir_toutes_les_paquets() == []


# Scénario : Un DAO utilise la collection reçue à la construction
# Étant donné une collection fournie au DAO
# Lorsque PaquetsDAO.ajouter_paquet() est appelée
# Alors la collection fournie contient aussi le paquet
def test_collection_injectée():
    données = []
    dao = PaquetsDAO(données)
    dao.ajouter_paquet(paquet())
    assert len(données) == 1