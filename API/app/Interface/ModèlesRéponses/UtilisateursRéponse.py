from pydantic import BaseModel
from enum import Enum

class Type(str, Enum):
    UTILISATEUR = "Utilisateur"
    ADMINISTRATEUR = "Administrateur"

class UtilisateurBase(BaseModel):
    id: int
    nom: str
    prenom: str
    email: str
    password: str
    type: type

