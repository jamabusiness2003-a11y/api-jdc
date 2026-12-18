from fastapi import APIRouter, HTTPException, Response, status
from app.Interface.DTO.Carte.CarteEntrée import CarteEntrée
from app.Interface.DTO.Carte.CarteModification import CarteModification
from app.Interface.ModèlesRéponses.CartesRéponse import CartesRéponse
from app.Métier.Modèle.Carte import Carte, Mot_Clef, Rareté, Type

routeur = APIRouter(prefix="/cartes", tags=["cartes"])


def convertir_en_modèle(dto: CarteEntrée) -> Carte:
    return Carte(
        id=dto.id,
        nom=dto.nom,
        type=dto.type,
        code_identifiant=dto.code_identifiant,
        rareté=dto.rareté,
        coût=dto.coût,
        puissance=dto.puissance,
        mots_clefs=list(dto.mots_clefs),
        texte_effet=dto.texte_effet,
    )


def convertir_en_réponse(carte: Carte) -> CartesRéponse:
    return CartesRéponse(
        id=carte.id,
        nom=carte.nom,
        type=carte.type,
        code_identifiant=carte.code_identifiant,
        rareté=carte.rareté,
        coût=carte.coût,
        puissance=carte.puissance,
        mots_clefs=list(carte.mots_clefs),
        texte_effet=carte.texte_effet,
    )


cartes: list[Carte] = [
    Carte(
        id=1,
        nom="Gobelin Fantassin",
        type=Type.INVOCATION,
        code_identifiant="PP01-001",
        rareté=Rareté.COMMUNE,
        coût=2,
        puissance="200",
        mots_clefs=[Mot_Clef.L_CAMOUFLÉE],
        texte_effet="",
    ),
    Carte(
        id=2,
        nom="Loup Gris",
        type=Type.INVOCATION,
        code_identifiant="PP01-002",
        rareté=Rareté.COMMUNE,
        coût=2,
        puissance="250",
        mots_clefs=[],
        texte_effet="",
    ),
    Carte(
        id=3,
        nom="Écu de Bois",
        type=Type.RELIQUE,
        code_identifiant="PP01-003",
        rareté=Rareté.COMMUNE,
        coût=1,
        puissance="",
        mots_clefs=[],
        texte_effet="Lorsqu'une de vos Invocations serait détruite en combat, en détruisant cette carte, votre Invocation ne l'est pas.",
    ),
    Carte(
        id=4,
        nom="Boule de Feu",
        type=Type.SORT,
        code_identifiant="PP01-004",
        rareté=Rareté.RARE,
        coût=3,
        puissance="",
        mots_clefs=[],
        texte_effet="Détruisez une Invocation ayant une puissance de 500 ou moins.",
    ),
    Carte(
        id=5,
        nom="Foudre Écarlate",
        type=Type.SORT,
        code_identifiant="PP01-005",
        rareté=Rareté.ÉPIQUE,
        coût=5,
        puissance="",
        mots_clefs=[],
        texte_effet="Détruisez toutes les Invocations ayant une puissance de 300 ou moins d'un adversaire ciblé.",
    ),
    Carte(
        id=6,
        nom="Gobelin Sorcier",
        type=Type.INVOCATION,
        code_identifiant="PP01-006",
        rareté=Rareté.COMMUNE,
        coût=5,
        puissance="100",
        mots_clefs=[Mot_Clef.L_CAMOUFLÉE],
        texte_effet="Lorsque cette carte est en jeu, le coût de vos Sorts est réduit de 1 pour chaque Invocation dont le nom contient <Gobelin> autre que <Gobelin Sorcier> en jeu sur votre Terrain.",
    ),
    Carte(
        id=7,
        nom="Gobelin Pilleur",
        type=Type.INVOCATION,
        code_identifiant="PP01-007",
        rareté=Rareté.COMMUNE,
        coût=3,
        puissance="300",
        mots_clefs=[Mot_Clef.L_TRANCHANTE],
        texte_effet="Lorsque cette carte inflige des dégâts à un adversaire, celui-ci doit défausser une carte. S'il l'a fait, piochez une carte.",
    ),
    Carte(
        id=8,
        nom="Roi Gobelin",
        type=Type.INVOCATION,
        code_identifiant="PP01-008",
        rareté=Rareté.ÉPIQUE,
        coût=6,
        puissance="300",
        mots_clefs=[Mot_Clef.L_RÉSISTANTE],
        texte_effet="Toutes vos Invocations dont le nom contient <Gobelin> gagnent +300 de puissance.",
    ),
    Carte(
        id=9,
        nom="Gobelin de Front",
        type=Type.INVOCATION,
        code_identifiant="PP01-009",
        rareté=Rareté.COMMUNE,
        coût=1,
        puissance="100",
        mots_clefs=[],
        texte_effet="",
    ),
    Carte(
        id=10,
        nom="Fétiche Gobelin",
        type=Type.RELIQUE,
        code_identifiant="PP01-010",
        rareté=Rareté.RARE,
        coût=1,
        puissance="",
        mots_clefs=[],
        texte_effet="Toutes vos Invocations dont le nom contient <Gobelin> gagnent +50 de puissance.",
    ),
    Carte(
        id=11,
        nom="Épée Tranchante",
        type=Type.RELIQUE,
        code_identifiant="PP01-011",
        rareté=Rareté.COMMUNE,
        coût=1,
        puissance="",
        mots_clefs=[Mot_Clef.L_TRANCHANTE],
        texte_effet="Lorsqu'une de vos Invocations déclare une attaque, en détruisant cette carte, cette Invocation gagne +100 de puissance et l'effet [Tranchante] pour la durée de l'attaque.",
    ),
    Carte(
        id=12,
        nom="Gobelin Enragé",
        type=Type.INVOCATION,
        code_identifiant="PP01-012",
        rareté=Rareté.COMMUNE,
        coût=3,
        puissance="300",
        mots_clefs=[Mot_Clef.L_RÉSISTANTE, Mot_Clef.L_TRANCHANTE],
        texte_effet="",
    ),
    Carte(
        id=13,
        nom="Mercenaire du Royaume",
        type=Type.INVOCATION,
        code_identifiant="PP01-013",
        rareté=Rareté.COMMUNE,
        coût=3,
        puissance="350",
        mots_clefs=[],
        texte_effet="",
    ),
    Carte(
        id=14,
        nom="Paysan du Royaume",
        type=Type.INVOCATION,
        code_identifiant="PP01-014",
        rareté=Rareté.COMMUNE,
        coût=2,
        puissance="200",
        mots_clefs=[Mot_Clef.L_RÉSISTANTE],
        texte_effet="",
    ),
    Carte(
        id=15,
        nom="Prêtre du Royaume",
        type=Type.INVOCATION,
        code_identifiant="PP01-015",
        rareté=Rareté.RARE,
        coût=3,
        puissance="200",
        mots_clefs=[],
        texte_effet="Toutes vos Invocations dont le nom contient <Royaume> gagnent +150 de puissance.",
    ),
    Carte(
        id=16,
        nom="Chevalier du Royaume",
        type=Type.INVOCATION,
        code_identifiant="PP01-016",
        rareté=Rareté.ÉPIQUE,
        coût=6,
        puissance="800",
        mots_clefs=[Mot_Clef.L_RÉSISTANTE, Mot_Clef.L_TRANCHANTE],
        texte_effet="Toutes vos Invocations dont le nom contient <Royaume> gagnent +50 de puissance.",
    ),
    Carte(
        id=17,
        nom="Monarque du Royaume",
        type=Type.INVOCATION,
        code_identifiant="PP01-017",
        rareté=Rareté.LÉGENDAIRE,
        coût=8,
        puissance="250",
        mots_clefs=[Mot_Clef.L_CAMOUFLÉE, Mot_Clef.L_RÉSISTANTE],
        texte_effet="Toutes vos Invocations dont le nom contient <Royaume> gagnent +300 de puissance. Lorsque cette carte est en jeu, le coût de vos Invocations dont le nom contient <Royaume> est réduit de 1.",
    ),
]


@routeur.get("/", response_model=list[CartesRéponse])
def obtenirCartes():
    return [convertir_en_réponse(carte) for carte in cartes]


@routeur.post("/", response_model=CartesRéponse, status_code=status.HTTP_201_CREATED)
def créerCarte(nouvelle_carte: CarteEntrée):
    if any(c.id == nouvelle_carte.id for c in cartes):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="une carte avec cet identifiant existe déjà.",
        )
    carte_modèle = convertir_en_modèle(nouvelle_carte)
    cartes.append(carte_modèle)
    return convertir_en_réponse(carte_modèle)


@routeur.get("/{carte_id}", response_model=CartesRéponse)
def obtenirCarteParID(carte_id: int):
    for carte in cartes:
        if carte.id == carte_id:
            return convertir_en_réponse(carte)
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="carte inexistante")


@routeur.put("/{carte_id}", response_model=CartesRéponse)
def remplacerCarte(carte_id: int, nouvelle_carte: CarteEntrée, response: Response):
    nouvelle_carte.id = carte_id
    carte_modèle = convertir_en_modèle(nouvelle_carte)

    for index, carte in enumerate(cartes):
        if carte.id == carte_id:
            cartes[index] = carte_modèle
            response.status_code = status.HTTP_200_OK
            return convertir_en_réponse(carte_modèle)

    cartes.append(carte_modèle)
    response.status_code = status.HTTP_201_CREATED
    return convertir_en_réponse(carte_modèle)


@routeur.patch("/{carte_id}", response_model=CartesRéponse)
def modifierCarte(carte_id: int, modifications: CarteModification):
    mise_a_jour = modifications.model_dump(exclude_unset=True)

    for index, carte in enumerate(cartes):
        if carte.id == carte_id:
            données = {
                "id": carte.id,
                "nom": carte.nom,
                "type": carte.type,
                "code_identifiant": carte.code_identifiant,
                "rareté": carte.rareté,
                "coût": carte.coût,
                "puissance": carte.puissance,
                "mots_clefs": list(carte.mots_clefs),
                "texte_effet": carte.texte_effet,
            }
            données.update(mise_a_jour)
            carte_mise_a_jour = Carte(**données)
            cartes[index] = carte_mise_a_jour
            return convertir_en_réponse(carte_mise_a_jour)

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="carte inexistante")


@routeur.delete("/{carte_id}", status_code=status.HTTP_204_NO_CONTENT)
def supprimerCarte(carte_id: int):
    for index, carte in enumerate(cartes):
        if carte.id == carte_id:
            cartes.pop(index)
            return Response(status_code=status.HTTP_204_NO_CONTENT)
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="carte inexistante")