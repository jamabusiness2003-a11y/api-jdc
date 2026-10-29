from pydantic import BaseModel
from typing import List

class RestrictionRéponse(BaseModel):
    restriction_id: int
    nom_restriction: str
    description_restriction: str
    nb_cartes_restriction_disponibles: int = 0