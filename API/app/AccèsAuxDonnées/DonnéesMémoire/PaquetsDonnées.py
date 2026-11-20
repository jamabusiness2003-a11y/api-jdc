from app.Métier.Modèle.Paquet import Paquet, Visibilité
from app.Métier.Modèle.Carte import Carte, Rareté, Type, Mot_Clef

#paquets initiaux
paquets = [
    Paquet(
        id=1, nom="village de gobelin",
        visibilité=Visibilité.PUB,
        cartes=[Carte(
                id=1,
                nom="Gobelin Fantassin",
                type=Type.INVOCATION,
                code_identifiant="PP01-001",
                rareté=Rareté.COMMUNE,
                coût=2,
                puissance="200",
                mots_clefs=[Mot_Clef.L_CAMOUFLÉE],
                texte_effet="")]
    ),
    Paquet(
        id=2, nom="armée de gobelin",
        visibilité=Visibilité.PUB,
        cartes=[Carte(
                id=1,
                nom="Gobelin Fantassin",
                type=Type.INVOCATION,
                code_identifiant="PP01-001",
                rareté=Rareté.COMMUNE,
                coût=2,
                puissance="200",
                mots_clefs=[Mot_Clef.L_CAMOUFLÉE],
                texte_effet="")]
    )
]