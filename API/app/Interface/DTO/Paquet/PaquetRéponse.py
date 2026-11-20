from pydantic import Field
from app.Interface.DTO.Paquet.PaquetDTO import PaquetDTO

class PaquetRéponse(PaquetDTO):
    # pas sur quoi mettre pour l'instant
    nb_velos_disponibles: int = Field(ge=0)
    pass