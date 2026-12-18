from fastapi import APIRouter, HTTPException, status, Response
from typing import Optional, List
from fastapi.responses import JSONResponse
from app.Interface.ModèlesRéponses.PaquetsRéponse import PaquetsRéponse, Visibilité, PaquetMiseAJour 
from app.Interface.Routeurs.CartesRouteur import cartes
from app.Interface.ModèlesRéponses.CartesRéponse import CartesRéponse, Type, Rareté, Mot_Clef, CarteMiseAJour
from app.Interface.DTO.Paquet.PaquetEntrée import PaquetEntrée
from app.Métier.Modèle.Paquet import Paquet, Visibilité
from app.Métier.Modèle.Carte import Carte

routeur = APIRouter(prefix="/paquets", tags=["paquets"])


def convertir_en_modèle(dto: PaquetEntrée) -> Paquet:
    return Paquet(
        id=dto.id, 
        nom=dto.nom, 
        visibilité=dto.visibilité, 
        cartes=list(dto.cartes))

def convertir_carte_en_réponse(carte: Carte) -> CartesRéponse:
    return CartesRéponse(
        id=carte.id,
        nom=carte.nom,
        type=carte.type,
        code_identifiant=carte.code_identifiant,
        rareté=carte.rareté,
        coût=carte.coût,
        puissance=carte.puissance,
        mots_clefs=carte.mots_clefs,
        texte_effet=carte.texte_effet,
    )


def convertir_en_réponse(paquet: Paquet) -> PaquetsRéponse:
    return PaquetsRéponse(
        id=paquet.id,
        nom=paquet.nom,
        visibilité=paquet.visibilité, 
        cartes=[convertir_carte_en_réponse(c) for c in paquet.cartes],
    )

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

@routeur.get("/", response_model=list[PaquetsRéponse])
def obtenirPaquets():
    return paquets


@routeur.post("/", response_model=PaquetsRéponse, status_code=status.HTTP_201_CREATED)
def créerPaquet(nouveau_paquet: PaquetsRéponse):
    if any(p.id == nouveau_paquet.id for p in paquets):
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Un paquet avec cet identifiant existe déjà.")
    paquets.append(nouveau_paquet)
    return nouveau_paquet

@routeur.get("/{paquet_id}", response_model=PaquetsRéponse)
def obtenirPaquetParID(paquet_id: int):
    for paquet in paquets:
        if paquet.id == paquet_id:
            return paquet
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Paquet inexistante")

@routeur.patch("/{paquet_id}", response_model=PaquetsRéponse)
def modifierPaquet(paquet_id: int, nouveau_paquet: PaquetMiseAJour):
    for index, paquet in enumerate(paquets):
        if paquet.id == paquet_id:
            mise_a_jour = nouveau_paquet.model_dump(exclude_unset=True)
            paquet_actuel =  paquet.model_dump()
            paquet_actuel.update(mise_a_jour)
            paquet_mise_a_jour = PaquetsRéponse(**paquet_actuel)
            paquets[index]=paquet_mise_a_jour
            return paquet_mise_a_jour
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Paquet inexistante")

@routeur.delete("/{paquet_id}", status_code=status.HTTP_204_NO_CONTENT)
def supprimerPaquet(paquet_id: int):
    for index, paquet in enumerate(paquets):
        if paquet.id == paquet_id:
            paquets.pop(index)
            return Response(status_code=status.HTTP_204_NO_CONTENT)
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Paquet inexistante")