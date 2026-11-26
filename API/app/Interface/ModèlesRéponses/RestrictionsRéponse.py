from pydantic import BaseModel
from typing import Optional

class RestrictionRéponse(BaseModel):
    id: int
    nom: str
    description: str
    nb_cartes_disponible: int = 0

class RestrictionMiseÀJour(BaseModel):
    nom: Optional[str] = None
    description: Optional[str] = None
    nb_cartes_disponible: Optional[int] = None