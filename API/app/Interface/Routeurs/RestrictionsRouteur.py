from fastapi import APIRouter, HTTPException, status, Response
from typing import List
from app.Interface.ModèlesRéponses.CartesRéponse import CartesRéponse, Type, Rareté
from app.Interface.ModèlesRéponses.RestrictionsRéponse import RestrictionRéponse, RestrictionMiseÀJour

routeur = APIRouter(prefix="/restrictions", tags=["restrictions"])

RESTRICTIONS = [
    RestrictionRéponse(
        id=1,
        nom="RESTRICTION_DE_TYPE",
        description="La carte ne peut être utilisée qu'avec certains types de créatures ou de cartes",
        cartes_restriction_disponibles=3
    ), 
    RestrictionRéponse(
        id=2,
        nom="ILLIMITEE",
        description="La carte peut être utilisée à trois exemplaires maximum dans le deck.",
        cartes_restriction_disponibles=3
    ),
    RestrictionRéponse(
        id=3,
        nom="INTERDITE",
        description="La carte ne peut pas être incluse dans le deck.",
    ),
    RestrictionRéponse(
        id=4,
        nom="RESTRICTION_DE_CONDITION",
        description="La carte ne peut être jouée que si une condition précise est remplie.",
        cartes_restriction_disponibles=5
    )
]

@routeur.get("/", response_model=List[RestrictionRéponse])
def obtenirRestrictions():
    return RESTRICTIONS

@routeur.get("/{restriction_id}", response_model=RestrictionRéponse)
def obtenirRestrictionParId(restriction_id: int):
    for restriction in RESTRICTIONS:
        if restriction.id == restriction_id:
            return restriction

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Restriction inexistante"
    )

@routeur.post("/", response_model=RestrictionRéponse, status_code=status.HTTP_201_CREATED)
def créerRestriction(restriction: RestrictionRéponse):
    if any(r.id == restriction.id for r in RESTRICTIONS):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Une restriction avec cette identifiant existe déjà."
        )

    if any(r.nom.lower() == restriction.nom.lower() for r in RESTRICTIONS):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Une restriction avec ce nom existe déjà"
        )

    nouvelle_restriction = RestrictionRéponse(
        id=restriction.id,
        nom=restriction.nom,
        description=restriction.description
    )

    RESTRICTIONS.append(nouvelle_restriction)

    return RESTRICTIONS

@routeur.put("/{restriction_id}", response_model=RestrictionRéponse, status_code=status.HTTP_200_OK)
def remplacerRestriction(restriction_id: int, restriction: RestrictionRéponse):
    if restriction.id != restriction_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="L'identifiant de la restriction ne correspond pas à celui du chemin."
        )

    for restrictionExistante in RESTRICTIONS:
        if (restrictionExistante.nom.lower() == restriction.nom.lower()
            and restrictionExistante.id != restriction_id):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Une restriction avec ce nom existe déjà."
            )

    for index, restrictionExistante in enumerate(RESTRICTIONS):
        if restrictionExistante.id == restriction_id:
            RESTRICTIONS[index] = restriction

            return restriction

    RESTRICTIONS.append(restriction)

    return restriction

@routeur.patch("/{restriction_id}", response_model=RestrictionRéponse)
def modifierRestriction(restriction_id: int, nouvelle_restriction: RestrictionMiseÀJour):
    for index, restriction in enumerate(RESTRICTIONS):
        if restriction.id == restriction_id:
            miseAJour = nouvelle_restriction.model_dump(exclude_unset=True)
            restrictionActuel = restriction.model_dump()

            restrictionActuel.update(miseAJour)

            restrictionMiseAJour = RestrictionRéponse(**restrictionActuel)
            RESTRICTIONS[index] = restrictionMiseAJour

            return restrictionMiseAJour

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Restriction inexistante"
    )

@routeur.delete("/{restriction_id}", status_code=status.HTTP_204_NO_CONTENT)
def retirerRestriction(restriction_id: int):
    for restriction in RESTRICTIONS:
        if restriction.id == restriction_id:
            RESTRICTIONS.remove(restriction)
          
            return
        
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Restriction inexistante"
    )