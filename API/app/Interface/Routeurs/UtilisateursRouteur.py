from fastapi import FastAPI, APIRouter, HTTPException
from app.Interface.ModèlesRéponses.CartesRéponses import UtilisateurBase

app = FastAPI()
router = APIRouter()

Utilisateurs = [
    UtilisateurBase(
        id=1001,
        nom="Vilmé",
        prenom="Emmnanuel Derby",
        email="emmanuel@email.com",
        password="g00F7",
        type="Utilisateur"
    ),
    UtilisateurBase(
        id=1002,
        nom="Merzon",
        prenom="Jamario",
        email="jamario@email.com",
        password="1234",
        type="Utilisateur"
    ),
    UtilisateurBase(
        id=1003,
        nom="Hua",
        prenom="Kenny",
        email="kenny@email.com",
        password="s0m3th1ng",
        type="Utilisateur"
    ),
    UtilisateurBase(
        id=1004,
        nom="Lesage",
        prenom="Tristan",
        email="tristan@email.com",
        password="gnihtem0s",
        type="Utilisateur"
    ),
    
]

