import jwt


class ValidateurJetonsJWT:
    def __init__(self, *, issuer, audience, jwks_url, roles_claim):
        self.issuer = issuer
        self.audience = audience
        self.roles_claim = roles_claim
        self.jwks = jwt.PyJWKClient(jwks_url, timeout=5)

    def valider(self, jeton):
        if jwt.get_unverified_header(jeton).get('alg') != 'RS256':
            raise jwt.InvalidAlgorithmError('RS256 requis')
        clé = self.jwks.get_signing_key_from_jwt(jeton)
        données = jwt.decode(jeton, clé.key, algorithms=['RS256'],
                             issuer=self.issuer, audience=self.audience,
                             options={'require': ['sub', 'iss', 'aud', 'exp']})
        if not isinstance(données['sub'], str) or not données['sub']:
            raise jwt.InvalidTokenError('Sujet invalide')
        rôles = données.get(self.roles_claim, [])
        if not isinstance(rôles, list) or not all(isinstance(r, str) for r in rôles):
            raise jwt.InvalidTokenError('Rôles invalides')
        return données['sub'], rôles
