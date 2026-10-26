from fastapi import FastAPI, APIRouter, HTTPException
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

@routeur.get("/", response_model=list[UtilisateurBase])
def obtenir_utilisateurs():
    return utilisateurs


@routeur.get("/{utilisateur_id}", response_model=UtilisateurBase)
def obtenir_utilisateur(utilisateur_id: int):
    for utilisateur in utilisateurs:
        if utilisateur.id == utilisateur_id:
            return utilisateur

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Utilisateur inexistant"
    )



