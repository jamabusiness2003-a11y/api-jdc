from fastapi import FastAPI, APIRouter, HTTPException, status
from app.Interface.ModèlesRéponses.UtilisateursRéponse import UtilisateurBase, Role

#app = FastAPI()
routeur = APIRouter(prefix="/utilisateurs", tags=["utilisateurs"])

utilisateurs = [
    UtilisateurBase(
        id=1,
        nom="Alice Tremblay",
        courriel="alice@example.com",
        mot_de_passe="motdepasse123",
        date_de_creation="2026-10-01",
        role=Role.UTILISATEUR
    ),
    UtilisateurBase(
        id=2,
        nom="Admin du système",
        courriel="admin@example.com",
        mot_de_passe="admin123",
        date_de_creation="2026-10-02",
        role=Role.ADMINISTRATEUR
    )
    
]

#get utilisateur
@routeur.get("/", response_model=list[UtilisateurBase])
def obtenir_utilisateurs():
    return utilisateurs

#get par id
@routeur.get("/{utilisateur_id}", response_model=UtilisateurBase)
def obtenir_utilisateurId(utilisateur_id: int):
    for utilisateur in utilisateurs:
        if utilisateur.id == utilisateur_id:
            return utilisateur
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Utilisateur inexistant")

#post, créer un utilisateur
@routeur.post("/", response_model=UtilisateurBase, status_code=status.HTTP_201_CREATED)
def creer_utilisateur(utilisateur: UtilisateurBase):
    if any(u.id == utilisateur.id for u in utilisateurs):
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Un utilisateur avec cet identifiant existe déjà.")
    if any(u.nom.lower() == utilisateur.nom.lower() for u in utilisateurs):
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Une station avec ce nom existe déjà.")
    utilisateurs.append(utilisateur)
    return utilisateur


#put, modifier partiellement
"""
@routeur.put("/{utilisateur_id}", response_model=UtilisateurBase)
def modifier_utilisateur(utilisateur_id: int, nouveau_utilisateur: UtilisateurBase):
    if any(u.nom.lower() == nouveau_utilisateur.nom.lower() for u in stations):
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Un utilisateur avec ce nom existe déjà.")

    nouveau_utilisateur.id = utilisateur_id
"""

