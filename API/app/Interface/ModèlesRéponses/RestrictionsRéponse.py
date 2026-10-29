from pydantic import BaseModel

class RestrictionRéponse(BaseModel):
    restriction_id: int
    nom_restriction: str
    description_restriction: str
    cartes_restriction_disponibles: int = 0