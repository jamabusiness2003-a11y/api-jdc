from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import jwt

from app.Métier.Modèle.Utilisateur import Utilisateur
from app.Sécurité.ValidateurJetonsJWT import ValidateurJetonsJWT
from app.dépendances import obtenir_validateur

porteur = HTTPBearer(auto_error=False)

def authentifier(identifiants: HTTPAuthorizationCredentials | None = Depends(porteur),
                  validateur: ValidateurJetonsJWT = Depends(obtenir_validateur)) -> Utilisateur:
    erreur = HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Jeton absent ou invalide', headers={'WWW-Authenticate': 'Bearer'})
    if identifiants is None:
        raise erreur
    try:
        identifiant, rôles = validateur.valider(identifiants.credentials)
        return Utilisateur(identifiant, rôles)
    except jwt.PyJWKClientConnectionError:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail='Service de clés publiques indisponible') from None
    except (jwt.PyJWTError, ValueError, TypeError):
        raise erreur from None