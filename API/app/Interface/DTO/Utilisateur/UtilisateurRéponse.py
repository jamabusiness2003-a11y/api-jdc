from typing import Optional

from pydantic import Field, BaseModel
from app.Interface.DTO.Utilisateur.UtilisateurDTO import UtilisateurDTO
from app.Métier.Modèle.Utilisateur import Role


class UtilisateurReponse(BaseModel):
    id: int
    nom: str
    courriel: str
    #mot_de_passe: str
    date_de_creation: str
    role: Role

class CarteMiseAJour(BaseModel):
    nom: Optional[str] = None 
    courriel: Optional[str] = None 
    mot_de_passe: Optional[str] = None 
    date_de_creation: Optional[str] = None 
    role: Optional[Role] = None 