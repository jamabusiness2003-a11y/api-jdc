from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

from app.Métier.Exceptions.AutorisationExceptions import DroitsInsuffisantsException
from app.Métier.Exceptions.PaquetsExceptions import (
    IdentifiantPaquetExistantException,
    NomPaquetExistantException,
    PaquetInexistantException,
)
## ajouter pour les autre modèles j'imagine

CODES_HTTP = {
    DroitsInsuffisantsException: status.HTTP_403_FORBIDDEN,
    PaquetInexistantException: status.HTTP_404_NOT_FOUND,
    IdentifiantPaquetExistantException: status.HTTP_409_CONFLICT,
    NomPaquetExistantException: status.HTTP_409_CONFLICT,
}


def traiter_exception_métier(requête: Request, erreur: Exception) -> JSONResponse:
    return JSONResponse(
        status_code=CODES_HTTP[type(erreur)],
        content={"detail": str(erreur)},
    )


def enregistrer_gestionnaires_exceptions(app: FastAPI) -> None:
    for exception in CODES_HTTP:
        app.add_exception_handler(exception, traiter_exception_métier)
