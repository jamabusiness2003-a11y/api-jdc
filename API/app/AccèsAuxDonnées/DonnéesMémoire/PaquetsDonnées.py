from app.Métier.Modèle.Paquet import Paquet, Visibilité
from app.Métier.Modèle.Carte import Carte

#paquets initiaux
paquets = [
    Paquet(
        id=1, nom="village de gobelin",
        visibilité=Visibilité.pub,
        cartes=[Carte(id=1)]
    ),
    Paquet(
        id=2, nom="armée de gobelin",
        visibilité=Visibilité.pub,
        cartes=[Carte(id=1)]
    )
]