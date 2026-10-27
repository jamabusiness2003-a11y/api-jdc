from pydantic import BaseModel
from enum import Enum
#from datetime import date

class Role(str, Enum):
    UTILISATEUR = "Utilisateur"
    ADMINISTRATEUR = "Administrateur"

class UtilisateurBase(BaseModel):
    id: int
    nom: str
    courriel: str
    mot_de_passe: str
    date_de_creation: str
    role: Role


class UtilisateurModification(BaseModel):
    nom: str | None = None
    courriel: str | None = None
    mot_de_passe: str | None = None
    role: Role | None = None