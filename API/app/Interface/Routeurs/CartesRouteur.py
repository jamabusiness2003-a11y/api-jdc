from fastapi import APIRouter, HTTPException, status, Response
from fastapi.responses import JSONResponse
from app.Interface.ModèlesRéponses.CartesRéponse import CartesRéponse, Type, Rareté, Mot_Clef, CarteMiseAJour

routeur = APIRouter(prefix="/cartes", tags=["cartes"])

cartes = [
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
    ),
    CartesRéponse(
        id=2,
        nom="Loup Gris",
        type=Type.INVOCATION,
        code_identifiant="PP01-002",
        rareté=Rareté.COMMUNE,
        coût=2,
        puissance="250",
        mots_clefs=[],
        texte_effet=""
    ),
    CartesRéponse(
        id=3,
        nom="Écu de Bois",
        type=Type.RELIQUE,
        code_identifiant="PP01-003",
        rareté=Rareté.COMMUNE,
        coût=1,
        puissance="",
        mots_clefs=[],
        texte_effet="Lorsqu'une de vos Invocations serait détruite en combat, en détruisant cette carte, votre Invocation ne l'est pas."
    ),
    CartesRéponse(
        id=4,
        nom="Boule de Feu",
        type=Type.SORT,
        code_identifiant="PP01-004",
        rareté=Rareté.RARE,
        coût=3,
        puissance="",
        mots_clefs=[],
        texte_effet="Détruisez une Invocation ayant une puissance de 500 ou moins."
    ),
    CartesRéponse(
        id=5,
        nom="Foudre Écarlate",
        type=Type.SORT,
        code_identifiant="PP01-005",
        rareté=Rareté.ÉPIQUE,
        coût=5,
        puissance="",
        mots_clefs=[],
        texte_effet="Détruisez toutes les Invocations ayant une puissance de 300 ou moins d'un adversaire ciblé."
    ),
    CartesRéponse(
        id=6,
        nom="Gobelin Sorcier",
        type=Type.INVOCATION,
        code_identifiant="PP01-006",
        rareté=Rareté.COMMUNE,
        coût=5,
        puissance="100",
        mots_clefs=[Mot_Clef.L_CAMOUFLÉE],
        texte_effet="Lorsque cette carte est en jeu, le coût de vos Sorts est réduit de 1 pour chaque Invocation dont le nom contient <Gobelin> autre que <Gobelin Sorcier> en jeu sur votre Terrain."
    ),
    CartesRéponse(
        id=7,
        nom="Gobelin Pilleur",
        type=Type.INVOCATION,
        code_identifiant="PP01-007",
        rareté=Rareté.COMMUNE,
        coût=3,
        puissance="300",
        mots_clefs=[Mot_Clef.L_TRANCHANTE],
        texte_effet="Lorsque cette carte inflige des dégâts à un adversaire, celui-ci doit défausser une carte. S'il l'a fait, piochez une carte."
    ),
    CartesRéponse(
        id=8,
        nom="Roi Gobelin",
        type=Type.INVOCATION,
        code_identifiant="PP01-008",
        rareté=Rareté.ÉPIQUE,
        coût=6,
        puissance="300",
        mots_clefs=[Mot_Clef.L_RÉSISTANTE],
        texte_effet="Toutes vos Invocations dont le nom contient <Gobelin> gagnent +300 de puissance."
    ),
    CartesRéponse(
        id=9,
        nom="Gobelin de Front",
        type=Type.INVOCATION,
        code_identifiant="PP01-009",
        rareté=Rareté.COMMUNE,
        coût=1,
        puissance="100",
        mots_clefs=[],
        texte_effet=""
    ),
    CartesRéponse(
        id=10,
        nom="Fétiche Gobelin",
        type=Type.RELIQUE,
        code_identifiant="PP01-010",
        rareté=Rareté.RARE,
        coût=1,
        puissance="",
        mots_clefs=[],
        texte_effet="Toutes vos Invocations dont le nom contient <Gobelin> gagnent +50 de puissance."
    ),
    CartesRéponse(
        id=11,
        nom="Épée Tranchante",
        type=Type.RELIQUE,
        code_identifiant="PP01-011",
        rareté=Rareté.COMMUNE,
        coût=1,
        puissance="",
        mots_clefs=[Mot_Clef.L_TRANCHANTE],
        texte_effet="Lorsqu'une de vos Invocations déclare une attaque, en détruisant cette carte, cette Invocation gagne +100 de puissance et l'effet [Tranchante] pour la durée de l'attaque."
    ),
    CartesRéponse(
        id=12,
        nom="Gobelin Enragé",
        type=Type.INVOCATION,
        code_identifiant="PP01-012",
        rareté=Rareté.COMMUNE,
        coût=3,
        puissance="300",
        mots_clefs=[Mot_Clef.L_RÉSISTANTE, Mot_Clef.L_TRANCHANTE],
        texte_effet=""
    ),
    CartesRéponse(
        id=13,
        nom="Mercenaire du Royaume",
        type=Type.INVOCATION,
        code_identifiant="PP01-013",
        rareté=Rareté.COMMUNE,
        coût=3,
        puissance="350",
        mots_clefs=[],
        texte_effet=""
    ),
    CartesRéponse(
        id=14,
        nom="Paysan du Royaume",
        type=Type.INVOCATION,
        code_identifiant="PP01-014",
        rareté=Rareté.COMMUNE,
        coût=2,
        puissance="200",
        mots_clefs=[Mot_Clef.L_RÉSISTANTE],
        texte_effet=""
    ),
    CartesRéponse(
        id=15,
        nom="Prêtre du Royaume",
        type=Type.INVOCATION,
        code_identifiant="PP01-015",
        rareté=Rareté.RARE,
        coût=3,
        puissance="200",
        mots_clefs=[],
        texte_effet="Toutes vos Invocations dont le nom contient <Royaume> gagnent +150 de puissance."
    ),
    CartesRéponse(
        id=16,
        nom="Chevalier du Royaume",
        type=Type.INVOCATION,
        code_identifiant="PP01-016",
        rareté=Rareté.ÉPIQUE,
        coût=6,
        puissance="800",
        mots_clefs=[Mot_Clef.L_RÉSISTANTE, Mot_Clef.L_TRANCHANTE],
        texte_effet="Toutes vos Invocations dont le nom contient <Royaume> gagnent +50 de puissance."
    ),
    CartesRéponse(
        id=17,
        nom="Monarque du Royaume",
        type=Type.INVOCATION,
        code_identifiant="PP01-017",
        rareté=Rareté.LÉGENDAIRE,
        coût=8,
        puissance="250",
        mots_clefs=[Mot_Clef.L_CAMOUFLÉE, Mot_Clef.L_RÉSISTANTE],
        texte_effet="Toutes vos Invocations dont le nom contient <Royaume> gagnent +300 de puissance. Lorsque cette carte est en jeu, le coût de vos Invocations dont le nom contient <Royaume> est réduit de 1."
    )
]

@routeur.get("/", response_model=list[CartesRéponse])
def obtenirCartes():
    return cartes

@routeur.post("/", response_model=CartesRéponse, status_code=status.HTTP_201_CREATED)
def créerCarte(nouvelle_carte: CartesRéponse):
    if any(c.id == nouvelle_carte.id for c in cartes):
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Une carte avec cet identifiant existe déjà.")
    cartes.append(nouvelle_carte)
    return nouvelle_carte


@routeur.get("/{carte_id}", response_model=CartesRéponse)
def obtenirCarteParID(carte_id: int):
    for carte in cartes:
        if carte.id == carte_id:
            return carte
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Carte inexistante")

@routeur.put("/{carte_id}", response_model=CartesRéponse)
def remplacerCarte(carte_id: int, nouvelle_carte: CartesRéponse, response: Response):
    nouvelle_carte.id = carte_id

    for index, carte in enumerate(cartes):
        if carte.id == carte_id:
            cartes[index] = nouvelle_carte
            response.status_code = status.HTTP_200_OK
            return nouvelle_carte
    
    cartes.append(nouvelle_carte)
    response.status_code = status.HTTP_201_CREATED 
    return nouvelle_carte

@routeur.patch("/{carte_id}", response_model=CartesRéponse)
def modifierCarte(carte_id: int, nouvelle_carte: CarteMiseAJour):
    for index, carte in enumerate(cartes):
        if carte.id == carte_id:
            mise_a_jour = nouvelle_carte.model_dump(exclude_unset=True)
            carte_actuelle =  carte.model_dump()
            carte_actuelle.update(mise_a_jour)
            carte_mise_a_jour = CartesRéponse(**carte_actuelle)
            cartes[index]=carte_mise_a_jour
            return carte_mise_a_jour
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Carte inexistante")

@routeur.delete("/{carte_id}", status_code=status.HTTP_204_NO_CONTENT)
def supprimerCarte(carte_id: int):
    for index, carte in enumerate(cartes):
        if carte.id == carte_id:
            cartes.pop(index)
            return Response(status_code=status.HTTP_204_NO_CONTENT)
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Carte inexistante")