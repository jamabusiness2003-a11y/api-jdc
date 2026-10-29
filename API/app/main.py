from fastapi import FastAPI
from app.Interface.Routeurs import CartesRouteur, PaquetsRouteur, UtilisateursRouteur #, RestrictionsRouteur

app = FastAPI()
@app.get("/")
def lire_racine():
    return {
        "message": "Bonjour, API!"
    }


app.include_router(CartesRouteur.routeur)
app.include_router(PaquetsRouteur.routeur)
#app.include_router(RestrictionsRouteur.routeur)
app.include_router(UtilisateursRouteur.routeur)
