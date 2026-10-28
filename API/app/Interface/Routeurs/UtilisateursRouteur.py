from fastapi import FastAPI, APIRouter, HTTPException, status
from app.Interface.ModèlesRéponses.UtilisateursRéponse import UtilisateurBase, Role, UtilisateurModification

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


#put, modifier un utilisateur au complet
"""
@routeur.put("/{utilisateur_id}", response_model=UtilisateurBase)
def modifier_utilisateur(utilisateur_id: int, nouveau_utilisateur: UtilisateurBase):
    if any(u.nom.lower() == nouveau_utilisateur.nom.lower() for u in stations):
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Un utilisateur avec ce nom existe déjà.")

    nouveau_utilisateur.id = utilisateur_id
"""

# put, remplacer un utilisateur
@routeur.put("/{utilisateur_id}", response_model=UtilisateurBase)
def modifier_utilisateur(utilisateur_id: int, nouveau_utilisateur: UtilisateurBase):
    for index, utilisateur in enumerate(utilisateurs):
        if utilisateur.id == utilisateur_id:

            # Vérifier si le nom est déjà utilisé
            if any(
                u.nom.lower() == nouveau_utilisateur.nom.lower()
                and u.id != utilisateur_id
                for u in utilisateurs
            ):
                raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Un utilisateur avec ce nom existe déjà.")

            # Conserver l'identifiant de l'URL
            nouveau_utilisateur.id = utilisateur_id

            # Remplacer l'ancien utilisateur
            utilisateurs[index] = nouveau_utilisateur

            return nouveau_utilisateur

    raise HTTPException( status_code=status.HTTP_404_NOT_FOUND, detail="Cet utilisateur n'existe pas.")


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

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Cet utilisateur n'existe pas.")


#delete, supprimer un utilisateur
@routeur.delete("/{utilisateur_id}", status_code=status.HTTP_204_NO_CONTENT)
def supprimer_utilisateur_id(utilisateur_id: int):
    for index, utilisateur in enumerate(utilisateurs):
        if utilisateur.id == utilisateur_id:
            utilisateurs.pop(index)
            return
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Cet utilisateur n'existe pas")


