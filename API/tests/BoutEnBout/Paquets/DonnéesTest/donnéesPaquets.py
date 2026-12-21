from app.Interface.ModèlesRéponses.CartesRéponse import CartesRéponse, Type, Rareté, Mot_Clef
from app.Interface.ModèlesRéponses.PaquetsRéponse import PaquetsRéponse, Visibilité, PaquetMiseAJour 

paquets = [
    PaquetsRéponse(
        id=1,
        nom="Armée de gobelin",
        visibilité=Visibilité.PRIV,
        cartes=[
            CartesRéponse(
                id=1,
                nom="Gobelin Fantassin",
                type=Type.INVOCATION,
                code_identifiant="PP01-001",
                rareté=Rareté.COMMUNE,
                coût=2,
                puissance="200",
                mots_clefs=[Mot_Clef.L_CAMOUFLÉE],
                texte_effet=""
            )
        ]
    ),
    PaquetsRéponse(
        id=2,
        nom="patrimoine de gobelin",
        visibilité=Visibilité.PUB,
        cartes=[
            CartesRéponse(
                id=1,
                nom="Gobelin Fantassin",
                type=Type.INVOCATION,
                code_identifiant="PP01-001",
                rareté=Rareté.COMMUNE,
                coût=2,
                puissance="200",
                mots_clefs=[Mot_Clef.L_CAMOUFLÉE],
                texte_effet=""
            )
        ]
    )
]