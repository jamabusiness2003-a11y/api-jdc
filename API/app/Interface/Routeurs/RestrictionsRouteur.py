from fastapi import APIRouter, HTTPException, status, Depends
from fastapi.responses import JSONResponse
from typing import List
from app.dépendances import obtenir_restriction_service
from app.Interface.DTO.Restriction.RestrictionEntrée import (
    RestrictionEntrée,
    RestrictionEntréeMiseÀJour
)
from app.Interface.DTO.Restriction.RestrictionRéponse import RestrictionRéponse
from app.Métier.Modèle.Restriction import Restriction
from app.Métier.Services.RestrictionsService import RestrictionsService
from app.Métier.Exceptions.RestrictionsExceptions import (
    RestrictionInexistantException,
    IdentifiantRestrictionExistantException,
    NomRestrictionExistantException,
    RestrictionContenantDesCartesException
)

routeur = APIRouter(prefix="/restrictions", tags=["restrictions"])

def convertir_en_réponse(restriction: Restriction) -> RestrictionRéponse:
    return RestrictionRéponse(
        id=restriction.id,
        nom=restriction.nom,
        description=restriction.description,
        nb_cartes_disponible=restriction.nb_cartes_disponible
    )

def convertir_en_modèle(dto: RestrictionEntrée) -> Restriction:
    return Restriction(
        id=dto.id,
        nom=dto.nom,
        description=dto.description,
        cartes=[]
    )

@routeur.get("/", response_model=List[RestrictionRéponse])
def obtenirRestrictions(service: RestrictionsService = Depends(obtenir_restriction_service)):
    return service.lister_restrictions()

@routeur.get("/{restriction_id}", response_model=RestrictionRéponse)
def obtenirRestrictionParId(
    restriction_id: int, 
    service: RestrictionsService = Depends(obtenir_restriction_service)):
    try:
        return service.obtenir_restriction(restriction_id)
    except RestrictionInexistantException as erreur:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(erreur)
        ) from erreur

@routeur.post("/", response_model=RestrictionRéponse, status_code=status.HTTP_201_CREATED)
def créerRestriction(
    restriction: RestrictionEntrée,
    service: RestrictionsService = Depends(obtenir_restriction_service)):
    try:
        return service.créer_restriction(convertir_en_modèle(restriction))
    except (IdentifiantRestrictionExistantException, NomRestrictionExistantException) as erreur:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(erreur)
        ) from erreur


@routeur.put("/{restriction_id}", response_model=RestrictionRéponse)
def remplacerRestriction(
    restriction_id: int, 
    nouvelle_restriction: RestrictionEntrée,
    service: RestrictionsService = Depends(obtenir_restriction_service)):
    try:
        restriction, créée = service.remplacer_restriction(
            restriction_id, 
            convertir_en_modèle(nouvelle_restriction)
        )
    except NomRestrictionExistantException as erreur:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(erreur)
        ) from erreur
    except RestrictionContenantDesCartesException as erreur:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(erreur)
        ) from erreur
    
    réponse = convertir_en_réponse(restriction)
    return JSONResponse(
        content=réponse.model_dump(),
        status_code=status.HTTP_201_CREATED if créée else status.HTTP_200_OK
    )

@routeur.patch("/{restriction_id}", response_model=RestrictionRéponse)
def modifierRestriction(
    restriction_id: int, 
    nouvelle_restriction: RestrictionEntréeMiseÀJour,
    service: RestrictionsService = Depends(obtenir_restriction_service)):
    try:
        modifications = nouvelle_restriction.model_dump(exclude_unset=True)
        return service.modifier_restriction(restriction_id, modifications)
    except NomRestrictionExistantException as erreur:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(erreur)
        ) from erreur
    except RestrictionInexistantException as erreur:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(erreur)
        ) from erreur

@routeur.delete("/{restriction_id}", status_code=status.HTTP_204_NO_CONTENT)
def retirerRestriction(
    restriction_id: int, 
    service: RestrictionsService = Depends(obtenir_restriction_service)):
    try:
        service.retirer_restriction(restriction_id)
    except RestrictionInexistantException as erreur:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(erreur)
        ) from erreur
    except RestrictionContenantDesCartesException as erreur:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(erreur)
        ) from erreur