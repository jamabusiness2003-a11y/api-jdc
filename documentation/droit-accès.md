# Matrice des droits d'accès

Cette matrice donne une vue synthétique des autorisations de l'API. Elle complète le contrat OpenAPI : son objectif est de rendre visibles les décisions de conception, les différentes vues d'une ressource et les cas qui restent à analyser.

## Légende

- **✓** : opération autorisée;
- **—** : opération explicitement interdite;
- **U** : vue publique destinée à l'utilisation du service;
- **T** : vue détaillée destinée aux opérations et au soutien;
- **?** : décision qui n'a pas encore été documentée dans le projet de référence;
- **à définir** : collection encore volontairement peu développée dans l'exemple.

## utilisateur

| Opération | Visiteur | Utilisateur | Administrateur |
|---|:---:|:---:|:---:|
| `GET /utilisateur` | — | ✓ | ✓ | 
| `GET /utilisateur/{utilisateurId}` | — | ✓ | ✓ | 
| `POST /utilisateur` | ✓ | ✓ | ✓ | 
| `PUT /utilisateur` | — | — | ✓ | 
| `PATCH /utilisateur/{utilisateurId}` | — | ✓ | ✓ | 
| `DELETE /utilisateur/{utilisateurId}` | — | ✓ | ✓ | 

## carte

| Opération | Visiteur | Utilisateur | Administrateur |
|---|:---:|:---:|:---:|
| `GET /carte` | ✓ | ✓ | ✓ |
| `GET /carte/{carteId}` | ✓ | ✓ | ✓ |
| `POST /carte` | — | — | ✓ |
| `PUT /carte` | — | — | ✓ | 
| `PATCH /carte/{carteId}` | — | — | ✓ | 
| `DELETE /carte/{carteId}` | — | — | ✓ |

## paquet de carte

| Opération | Visiteur | Utilisateur | Administrateur |
|---|:---:|:---:|:---:|
| `GET /paquets` | ✓ | ✓ | ✓ | 
| `GET /paquets/{paquetId}` | — | ✓ | ✓ | 
| `POST /paquets` | — | ✓ | ✓ |
| `PATCH /paquets/{paquetId}` | — | ✓ | ✓ |
| `DELETE /paquets/{paquetId}` | — | ✓ | ✓ |

## restriction

| Opération | Visiteur | Utilisateur | Administrateur |
|---|:---:|:---:|:---:|
| `GET /restriction` | ✓ | ✓ | ✓ | 
| `GET /restriction/{restrictionId}` | — | ✓ | ✓ |
| `POST /restriction` | — | — | ✓ | 
| `PUT /restriction` | — | — | ✓ | 
| `PATCH /restriction/{restrictionId}` | — | — | ✓ | 
| `DELETE /restriction/{restrictionId}` | — | — | ✓ |

### Particularités

