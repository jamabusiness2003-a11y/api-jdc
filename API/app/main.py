from fastapi import FastAPI
from app.Interface.Routeurs import CartesRouteur, PaquetsRouteur, RestrictionsRouteur, UtilisateursRouteur

app = FastAPI()
@app.get("/")
def lire_racine():
    return {
        "message": "Bonjour, API!"
    }


app.include_router(CartesRouteur.routeur)
app.include_router(PaquetsRouteur.routeur)
<<<<<<< HEAD
app.include_router(RestrictionsRouteur.routeur)
app.include_router(UtilisateursRouteur.routeur)
=======
#app.include_router(RestrictionsRouteur.routeur)
#app.include_router(UtilisateursRouteur.routeur)
>>>>>>> 350ed7c4bb2db562a8c0b744f52df28e2d0e0f06
