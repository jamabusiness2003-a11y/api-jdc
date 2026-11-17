from dataclasses import dataclass, field
from enum import Enum


class Role(str, Enum):
    UTILISATEUR = "Utilisateur"
    ADMINISTRATEUR = "Administrateur"

@dataclass
class Utilisateur:
    id: int
    nom: str
    courriel: str
    mot_de_passe: str
    date_de_creation: str
    role: Role

    def __post_init__(self) -> None:
            if not isinstance(self.nom, str) or not self.nom.strip():
                raise ValueError("Le nom de l'utilisateur ne peut pas être vide.")
            if not isinstance(self.courriel, str):
                raise ValueError("Le courriel ne peut pas être vide.")
            if not isinstance(self.mot_de_passe, str):
                raise ValueError("Le mot de passe ne peut pas être vide.")
            if not isinstance(self.date_de_creation, str):
                raise ValueError("La date de création ne peut pas être vide.")
            if not isinstance(self.role, Role):
                raise ValueError("Le rôle de l'utilisateur ne peut pas être vide.")



