import os

def paramètres_bd():
    return dict(
        host=os.environ['DB_HOST'],
        port=int(os.environ['DB_PORT']),
        database=os.environ['DB_NAME'],
        user=os.environ['DB_USER'],
        password=os.environ['DB_PASSWORD']
    )

def paramètres_jwt():
    return dict(issuer=os.environ['JWT_ISSUER'], audience=os.environ['JWT_AUDIENCE'],
                jwks_url=os.environ['JWT_JWKS_URL'], roles_claim=os.environ['JWT_ROLES_CLAIM'])