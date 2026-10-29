from enum import Enum
from typing import Optional, List
from pydantic import BaseModel
from app.Interface.ModèlesRéponses.CartesRéponse import CartesRéponse, CarteMiseAJour,  Type, Rareté, Mot_Clef

class Visibilité(str, Enum):
    priv = "Privée"
    pub = "Publique"
    

class PaquetsRéponse(BaseModel):
    id: int
    nom: str
    visibilité: Visibilité
    cartes: List[CartesRéponse] = []


class PaquetMiseAJour(BaseModel):
    nom: Optional[str] = None
    visibilité: Optional[Visibilité] = None
    cartes: Optional[List[CartesRéponse]] = None