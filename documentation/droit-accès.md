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

| Opération | Visiteur | Joueur | Membre Technicien | Administrateur |
|---|:---:|:---:|:---:|:---:|
| `GET /utilisateur` | — | — | ✓ | ✓ | 
| `GET /utilisateur/{utilisateurId}` | — | ✓ | ✓ | ✓ | 
| `POST /utilisateur` | — | ✓ | ✓ | ✓ | 
| `PUT /utilisateur` | — | — | ✓ | ✓ | 
| `PATCH /utilisateur/{utilisateurId}` | — | — | ✓ | ✓ | 
| `DELETE /utilisateur/{utilisateurId}` | — | — | ✓ | ✓ | 

## carte

| Opération | Visiteur | Joueur | Membre Technicien | Administrateur |
|---|:---:|:---:|:---:|:---:|
| `GET /carte` | ✓ | ✓ | ✓ | ✓ | 
| `GET /carte/{carteId}` | ✓ | ✓ | ✓ | ✓ | 
| `POST /carte` | — | — | ✓ | ✓ | 
| `PUT /carte` | — | — | ✓ | ✓ | 
| `PATCH /carte/{carteId}` | — | — | ✓ | ✓ | 
| `DELETE /carte/{carteId}` | — | — | ✓ | — |

## paquet de carte

| Opération | Visiteur | Joueur | Membre Technicien | Administrateur |
|---|:---:|:---:|:---:|:---:|
| `GET /paquet_carte` | ✓ | ✓ | ✓ | ✓ | 
| `GET /paquet_carte/{paquet_carteId}` | — | ✓ | ✓ | ✓ | 
| `POST /paquet_carte` | — | ✓ | ✓ | ✓ | 
| `PUT /paquet_carte` | — | ✓ | ✓ | ✓ | 
| `PATCH /paquet_carte/{paquet_carteId}` | — | ✓ | ✓ | ✓ | 
| `DELETE /paquet_carte/{paquet_carteId}` | — | ✓ | ✓ | ✓ |

## restriction

| Opération | Visiteur | Joueur | Membre Technicien | Administrateur |
|---|:---:|:---:|:---:|:---:|
| `GET /restrict` | ✓ | ✓ | ✓ | ✓ | 
| `GET /restrict/{restrictId}` | — | ✓ | ✓ | ✓ | 
| `POST /restrict` | — | — | — | ✓ | 
| `PUT /restrict` | — | — | — | ✓ | 
| `PATCH /restrict/{restrictId}` | — | — | — | ✓ | 
| `DELETE /restrict/{restrictId}` | — | — | — | ✓ |

### Particularités

`GET /stations` est public. Il retourne un résumé destiné à la consultation du réseau et accepte notamment des filtres par nom, coordonnées, rayon, disponibilité de vélos et disponibilité de places.

`GET /stations/{stationId}` est également public pour la **vue utilisateur du service**. Une authentification avec un rôle autorisé permet d'obtenir plutôt une **vue technique**. 

`POST /stations` est réservé au rôle `gestionnaire`.

`PATCH /stations/{stationId}` est réservé au rôle `technicien`. Il sert notamment à modifier l'état, le nombre d'ancrages ou les coordonnées.

`DELETE /stations/{stationId}` est réservé au rôle `gestionnaire` et représente le retrait définitif d'une station.
