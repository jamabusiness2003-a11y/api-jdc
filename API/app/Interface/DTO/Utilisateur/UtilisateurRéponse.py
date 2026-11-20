from pydantic import Field, BaseModel
from app.Interface.DTO.Utilisateur.UtilisateurDTO import UtilisateurDTO
from app.Métier.Modèle.Utilisateur import Role

"""
class UtilisateurReponse(UtilisateurDTO):
"""    
#à revoir
class UtilisateurReponse(BaseModel):
    id: int
    nom: str
    courriel: str
    date_de_creation: str
    role: Role