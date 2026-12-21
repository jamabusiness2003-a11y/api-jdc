from app.Métier.Modèle.Restriction import Restriction
from app.Métier.Modèle.Carte import Carte, Rareté, Type, Mot_Clef

RESTRICTIONS = [
    Restriction(
        id=1,
        nom="RESTRICTION_DE_TYPE",
        description="La carte ne peut être utilisée qu'avec certains types " \
        "de créatures ou de cartes",
        cartes=[
            Carte(1, "Dragon des Flammes", Type.INVOCATION, "INV001", Rareté.LÉGENDAIRE, 8, "10"),
            Carte(2, "Chevalier Noir", Type.INVOCATION, "INV002", Rareté.RARE, 5, "7"),
            Carte(3, "Démon Ancien", Type.INVOCATION, "INV003", Rareté.MYTHIQUE, 10, "12")
        ]
    ),
    Restriction(
        id=2,
        nom="ILLIMITEE",
        description= "La carte peut être utilisée " \
        "à trois exemplaires maximum dans le deck.",
        cartes=[
            Carte(4, "Gardien Céleste", Type.INVOCATION, "INV004", Rareté.ÉPIQUE, 6, "8"),
            Carte(5, "Titan de Pierre", Type.INVOCATION, "INV005", Rareté.RARE, 4, "6"),
            Carte(6, "Explosion Arcanique", Type.SORT, "SOR001", Rareté.ÉPIQUE, 5)
        ]
    ),
    Restriction(
        id=3,
        nom="INTERDITE",
        description="La carte ne peut pas être " \
        "incluse dans le deck.",
        cartes=[
            Carte(8, "Malédiction Éternelle", Type.SORT, "SOR003", Rareté.MYTHIQUE, 8)
        ]
    ),
    Restriction(
        id=4,
        nom="RESTRICTION_DE_CONDITION",
        description="La carte ne peut être jouée que " \
        "si une condition précise est remplie.",
        cartes=[
            Carte(9, "Bouclier Magique", Type.SORT, "SOR004", Rareté.COMMUNE, 2),
            Carte(10, "Invocation Interdite", Type.SORT, "SOR005", Rareté.LÉGENDAIRE, 7),
            Carte(11, "Épée du Destin", Type.RELIQUE, "REL001", Rareté.LÉGENDAIRE, 6),
            Carte(12, "Anneau des Anciens", Type.RELIQUE, "REL002", Rareté.ÉPIQUE, 4),
            Carte(13, "Couronne Divine", Type.RELIQUE, "REL003", Rareté.MYTHIQUE, 9)
        ]
    ),
]

def construire_restriction(restriction_id: int) -> Restriction:
    référence = next(
        restriction for restriction in RESTRICTIONS
        if restriction.id == restriction_id
    )

    return Restriction(
        id=référence.id,
        nom=référence.nom,
        description=référence.description,
        cartes=[
            Carte(
                id=carte.id,
                nom=carte.nom,
                type=carte.type,
                code_identifiant=carte.code_identifiant,
                rareté=carte.rareté,
                coût=carte.coût,
                puissance=carte.puissance,
                mots_clefs=carte.mots_clefs,
                texte_effet=carte.texte_effet
            )
            for carte in référence.cartes
        ]
    )