from datetime import datetime, timedelta, timezone
import json

from cryptography.hazmat.primitives.asymmetric import rsa
import jwt


def générer_clé():
    return rsa.generate_private_key(public_exponent=65537, key_size=2048)


def jwks(clé):
    publique = json.loads(jwt.algorithms.RSAAlgorithm.to_jwk(clé.public_key()))
    publique.update(kid='test', alg='RS256', use='sig')
    return {'keys': [publique]}


def signer(clé, configuration, rôles=(), *, claims=None, retirer=(), kid='test'):
    maintenant = datetime.now(timezone.utc)
    données = {'sub': 'utilisateur-test', 'iss': configuration['issuer'],
               'aud': configuration['audience'], 'iat': maintenant,
               'exp': maintenant + timedelta(minutes=5),
               configuration['roles_claim']: list(rôles)}
    données.update(claims or {})
    for nom in retirer:
        données.pop(nom, None)
    return jwt.encode(données, clé, algorithm='RS256', headers={'kid': kid})
