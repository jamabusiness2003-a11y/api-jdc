from app.Interface.DTO.Utilisateur.UtilisateurRéponse import UtilisateurReponse
from app.Interface.DTO.Utilisateur.UtilisateurEntrée import UtilisateurEntree
from app.Métier.Modèle.Utilisateur import Utilisateur, Role
from fastapi import FastAPI, APIRouter, HTTPException, status, Response
#from fastapi.responses import JSONResponse
from app.Interface.ModèlesRéponses.UtilisateursRéponse import UtilisateurBase, Role, UtilisateurModification

#app = FastAPI()
routeur = APIRouter(prefix="/utilisateurs", tags=["utilisateurs"])

def convertir_en_modèle(dto: UtilisateurEntree) -> Utilisateur:
    return Utilisateur(
        id=dto.id, 
        nom=dto.nom, 
        courriel=dto.courriel, 
        mot_de_passe=dto.mot_de_passe, 
        date_de_creation=dto.date_de_creation, 
        role=dto.role,
    )

def convertir_en_réponse(utilisateur: Utilisateur) -> UtilisateurReponse:
    return UtilisateurReponse(
        id=utilisateur.id, 
        nom=utilisateur.nom, 
        courriel=utilisateur.courriel, 
        #mot_de_passe=utilisateur.mot_de_passe, 
        date_de_creation=utilisateur.date_de_creation, 
        role=utilisateur.role,
    )

utilisateurs = [
    UtilisateurBase(
        id=1,
        nom="Léo",
        courriel="leo@example.com",
        mot_de_passe="leo",
        date_de_creation="2026-10-01",
        role=Role.UTILISATEUR
    ),
    UtilisateurBase(
        id=2,
        nom="Drasil",
        courriel="drasil@example.com",
        mot_de_passe="admin123",
        date_de_creation="2026-10-02",
        role=Role.ADMINISTRATEUR
    ),
    UtilisateurBase(
        id=3,
        nom="Bob",
        courriel="bob@example.com",
        mot_de_passe="bob",
        date_de_creation="2026-10-03",
        role=Role.UTILISATEUR
    ),
    UtilisateurBase(
        id=4,
        nom="Terry",
        courriel="terry@example.com",
        mot_de_passe="terry",
        date_de_creation="2026-10-04",
        role=Role.UTILISATEUR
    ),
]

#get utilisateur
@routeur.get("", response_model=list[UtilisateurBase])
def obtenir_utilisateurs():
    return utilisateurs

#get par id
@routeur.get("/{utilisateur_id}", response_model=UtilisateurBase)
def obtenir_utilisateurId(utilisateur_id: int):
    for utilisateur in utilisateurs:
        if utilisateur.id == utilisateur_id:
            return utilisateur
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="utilisateur inexistant")

#post, créer un utilisateur
@routeur.post("", response_model=UtilisateurBase, status_code=status.HTTP_201_CREATED)
def creer_utilisateur(utilisateur: UtilisateurBase):
    if any(u.id == utilisateur.id for u in utilisateurs):
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="un utilisateur avec un identifiant déjà existant")
    if any(u.nom.lower() == utilisateur.nom.lower() for u in utilisateurs):
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="un utilisateur avec ce nom existe déjà")
    utilisateurs.append(utilisateur)
    return utilisateur

#put, remplacer un utilisateur
@routeur.put("/{utilisateur_id}", response_model=UtilisateurBase)
def modifier_utilisateur(utilisateur_id: int, nouveau_utilisateur: UtilisateurBase, response: Response):
    # Le nom ne doit pas appartenir à un autre utilisateur
    if any(
        u.nom.lower() == nouveau_utilisateur.nom.lower() and u.id != utilisateur_id
        for u in utilisateurs
    ):
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,
                            detail="un utilisateur avec ce nom existe déjà")

    # L'identifiant de l'URL prévaut
    nouveau_utilisateur.id = utilisateur_id

    for index, utilisateur in enumerate(utilisateurs):
        if utilisateur.id == utilisateur_id:
            utilisateurs[index] = nouveau_utilisateur
            response.status_code = status.HTTP_200_OK
            return nouveau_utilisateur

    utilisateurs.append(nouveau_utilisateur)
    response.status_code = status.HTTP_201_CREATED
    return nouveau_utilisateur


#patch, modifier partiellement un compte utilisateur/ un champ de l'utilisateur
@routeur.patch("/{utilisateur_id}", response_model=UtilisateurBase)
def modifier_partiellement_utilisateur(utilisateur_id: int, modifications: UtilisateurModification):
    for index, utilisateur in enumerate(utilisateurs):
        if utilisateur.id == utilisateur_id:
            champs_modifies = modifications.model_dump(exclude_unset=True)

            utilisateur_modifie = utilisateur.model_copy(
                update=champs_modifies
            )

            utilisateurs[index] = utilisateur_modifie
            return utilisateur_modifie

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="utilisateur inexistant")


#delete, supprimer un utilisateur
@routeur.delete("/{utilisateur_id}", status_code=status.HTTP_204_NO_CONTENT)
def supprimer_utilisateur_id(utilisateur_id: int):
    for index, utilisateur in enumerate(utilisateurs):
        if utilisateur.id == utilisateur_id:
            utilisateurs.pop(index)
            return
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="utilisateur inexistant")


