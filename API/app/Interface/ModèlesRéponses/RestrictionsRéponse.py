from pydantic import BaseModel
from typing import Optional

class RestrictionRéponse(BaseModel):
    id: int
    nom: str
    description: str
    cartes_restriction_disponibles: int = 0

class RestrictionMiseÀJour(BaseModel):
    nom: Optional[str] = None
    description: Optional[str] = None
    cartes_restriction_disponibles: Optional[int] = None