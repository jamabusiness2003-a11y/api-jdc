from pydantic import BaseModel
from typing import Optional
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

class UtilisateurMiseAJour(BaseModel):
    nom: Optional[str] = None
    courriel: Optional[str] = None
    mot_de_passe: Optional[str] = None
    role : Optional[Role] = None