from app.Métier.Modèle.Paquet import Paquet
from app.Métier.Modèle.Carte import Carte

#paquets initiaux
paquets = [
    Paquet(
        id=1, nom="village de gobelin",
        visibilité="Publique",
        cartes=[Carte(id=1)]
    ),
    Paquet(
        id=2, nom="armée de gobelin",
        visibilité="Publique",
        cartes=[Carte(id=1)]
    )
]