---
marp: true
footer: API de Jeu de cartes - Sprint 1
paginate: true
---

# API de Jeu de cartes
## Sprint 1 - Validation de problématique
### Équipe de développement
- Tristan Lesage
- Kenny Hua
- Emmanuel Derby Vilmé
- Jamario Merzon

---

# Au programme
1. **Sommaire du projet** - problème, écosystème et actions
2. **Rappel du contexte de l'API**
3. **Collections** - Parcours d'utilisateurs à travers les points d'accès
    - **```cartes```**
    - **```utilisateurs```**
    - **```paquets```**
    - **```restrictions```**
4. **Bilan du projet** - acquis et questions ouvertes 

---

# Répondre aux besoins d'un service pour jeu de cartes
Un jeu de cartes contient de nombreuses cartes et restrictions.
Pour permettre à des utilisateurs de créer des paquets permis en tournois, le système doit :
- Permettre la recherche de cartes et afficher les informations des cartes;
- Permettre la création de paquets de cartes en suivant les restrictions officielles;
- Permettre de garder un paquet publique ou privé selon ce que l'utilisateur veux;
- Permettre de consulter les restrictions actuelles.

**L'API centralise les données et les restrictions pour toutes les applications reliées.**

---

# Collections ```cartes```

---

# Trouver une carte (Visiteur)

---

## Point d'accès
```
GET /cartes?nom=Gobelin
```
##Exemple
## Ce que le récit nous apprend
- Consultation **publique**, aucune authentification requise;
- Recherche possible par attributs;
- Filtre selon les paramètres;
- Résultat clair, donnant toute l'information requise sur les cartes recherchées.

---

# Trouver une carte (Utilisateur)

---

## Point d'accès
```
GET /cartes/{carte_id}
```
##Exemple
## Ce que le récit nous apprend
- Consultation **publique**, aucune authentification requise;
- Point d'accès utilisé par défaut lors de l'observation d'une carte dans un paquet;
- Résultat clair, donnant toute l'information requise sur les cartes recherchées.

---

# Ajouter une carte (Administrateur)

---

## Point d'accès
```
POST /cartes
```
##Exemple
## Ce que le récit nous apprend
- Accès **privé**, une authentification et le rôle ```administrateur``` est requis;
- Doit contenir en corps les attributs de la carte.

---

# Remplacer une carte (Administrateur)

---

## Point d'accès
```
PUT /cartes/{carte_id}
```
##Exemple
## Ce que le récit nous apprend
- Accès **privé**, une authentification et le rôle ```administrateur``` est requis;
- Doit contenir en corps tout les attributs de la carte.

---

# Modifier une carte (Administrateur)

---

## Point d'accès
```
PATCH /cartes/{carte_id}
```
##Exemple
## Ce que le récit nous apprend
- Accès **privé**, une authentification et le rôle ```administrateur``` est requis;
- Doit contenir en corps un a plusieurs attributs de la carte.

---

# Supprimer une carte (Administrateur)

---

## Point d'accès
```
DELETE /cartes/{carte_id}
```
##Exemple
## Ce que le récit nous apprend
- Accès **privé**, une authentification et le rôle ```administrateur``` est requis.

---

# Qui peut faire quoi
| Opération                       | 
|---------------------------------|
| ```GET /cartes```               |
| ```GET /cartes/{carte_id}```    |
| ```POST /cartes```              |
| ```PUT /cartes/{carte_id}```    |
| ```PATCH /cartes/{carte_id}```  |
| ```DELETE /cartes/{carte_id}``` |

La matrice complète est conservée dans ```documentation/droits-acces.md```.

---

# Collections paquets

---

# Obtenir les paquets

**Sam, l'utilisateur**, veut obtenir sa liste de paquets de carte.

---

## Point d'accès

**```GET /paquets```**

##Exemple
## Ce que le récit nous apprend:
- **```l'utilisateur```** peut avoir accès à son paquets de carte.
- le paquet contient toute les cartes que l'utilisateur a mis dedans.
- recherche en fonction du nom donné.
- accès à tous ou accès limité.

---

# Créer un paquet

**l'utilisateur**, veut créer un paquet de carte.

---

## Point d'accès

**```POST /paquets```**

##Exemple
## Ce que le récit nous apprend:
- un nom et une visibilité peut être attribué au paquet.
- ajoute un nouveau paquet dans la liste de paquet.
- nom obligatoire.
- visibilité automatiquement privée.

---

# Obtenir un paquet spécifique

**l'utilisateur**, veut obtenir un paquet spécifique de sa liste de paquets.

---

## Point d'accès

**```GET /paquets{paquetId}```**

##Exemple
## Ce que le récit nous apprend:
- mettre un nombre pour recherche le paquet à l'id correspondant.
- si on recherche l'id du paquet d'un autre **```utilisateur```**, mais qu'il est privée. **```L'utilisateur```** n'aura pas accès à ce paquet.

---

# Modifier un paquet

**l'utilisateur**, veut modifier un paquet de carte.

---

## Point d'accès

**```PATCH /paquets{paquetId}```**

##Exemple
## Ce que le récit nous apprend:
- permet de modifier partiellement les informations du paquet.
- après avoir confirmé, les changements seront appliqué sur le paquet. (dans le cas échéant le paquet ne se modifie pas)

---

# Supprimer un paquet

**l'utilisateur**, veut supprimer un paquet de carte.

---

## Point d'accès

**```DELETE /paquets{paquetId}```**

##Exemple
## Ce que le récit nous apprend:
- supprime entièrement le paquet.
- confirmation avant la suppression.

---

# Qui peut faire quoi
| Opération                       |
|---------------------------------|
| ```GET /paquets```               | 
| ```GET /paquets/{paquetId}```    |
| ```POST /paquets```              |
| ```PATCH /paquets/{paquetId}```  |
| ```DELETE /paquets/{paquetId}``` |

La matrice complète est conservée dans ```documentation/droits-acces.md```.

---

# Collection restrictions

---

# Voir les restrictions

**un utilisateur**, veut rechercher la liste de restrictions pour mettre sa carte dans un paquet appropriée qu'il aime.

---

## Point d'accès

**```GET /restrictions```**

##Exemple
## Ce que le récit nous apprend:
- **```l'utilisateur```** peut voir les restrictions de ses cartes uniquement s'il est authentifié.
- la carte contient un ou plusieurs restrictions mit par le système.
- recherche toutes les restrictions par carte.
- accès uniquement aux utilisateurs et administrateurs.

---

# Voir une restriction spécifique d'une carte

**un utilisateur**, veut rechercher la restriction d'une carte spécifique pour la mettre dans un paquet de cartes appropriée qu'il aime.

---

## Point d'accès

**```GET /restrictions{restriction_id}```**

##Exemple
## Ce que le récit nous apprend:
- mettre un chiffre (id) pour rechercher la restriction spécifique.
- si on recherche l'id de la restriction d'un autre **```utilisateur```**, mais qu'il est privée. **```L'utilisateur```** n'aura pas accès à cette restrinction.

---

# Créer une restriction

**un administrateur**, veut créer une restriction à l'intérieur d'une carte pour pouvoir la mettre à jour.

---

## Point d'accès

**```POST /restrictions```**

##Exemple
## Ce que le récit nous apprend:
- ajoute une nouvelle restriction dans la liste.
- visibilité automatiquement privé.
- un nom, une description et une carte est attribué au restriction.

---

# Remplacer une restriction

**un administrateur**, veut remplacer complètement l'ancienne restriction par une nouvelle dans une carte pour pouvoir la mettre à jour.

---

## Point d'accès

**```PUT /restrictions{restriction_id}```**

##Exemple
## Ce que le récit nous apprend:
- permet de remplacer l'ancienne restriction par une nouvelle restriction.
- doit avoir une restrinction existante pour pouvoir la remplacer complètement.
- après avoir confirmé, les changements seront appliqué sur la restrinction.

---

# Modifier une restriction

**un administrateur**, veut modifier partiellement une restriction dans une carte pour pouvoir la mettre à jour.

---

## Point d'accès

**```PATCH /restrictions{restriction_id}```**

##Exemple
## Ce que le récit nous apprend:
- permet de modifier partiellement les informations du paquet.
- après avoir confirmé, les changements seront appliqué sur la restrinction. 
-  doit avoir une restrinction existante pour pouvoir la modifier partiellement.

---

# Supprimer une restriction

**un administrateur**, veut supprimer  une restriction dans une carte pour pouvoir la mettre à jour.

---

## Point d'accès

**```DELETE /restrictions{restriction_id}```**

##Exemple
## Ce que le récit nous apprend:
- supprime entièrement la restriction.
- confirmation avant la suppression.

---

# Qui peut faire quoi
| Opération                       | 
|---------------------------------|
| ```GET /restrictions```               |
| ```GET /restrictions/{restrictionsId}```    |
| ```POST /restrictions```              |
| ```PUT /restrictions{restrictionsId}```              |
| ```PATCH /restrictions/{restrictionsId}```  |
| ```DELETE /restrictions/{restrictionsId}``` |

La matrice complète est conservée dans ```documentation/droits-acces.md```.

---

# Collection utilisateur

---

# Trouver un utilisateur

**un utilisateur**, recherche un autre utilisateur par son nom pour voir sa liste de paquets de carte. Le résultat lui envoye une liste d'utilisateurs avec un nom similaire.

---

## Point d'accès

**```GET /utilisateur```**

##Exemple
## Ce que le récit nous apprend:
- la consultation des **```utilisateurs```** doivent être fait avec authentification
- la recherche est par le nom
- la résultat est sous forme d'une liste filtrée avec un nom similaire à celui qui est recherché

---

# Consulter un utilisateur spécifique

**le même utilisateur**, veut rechercher un autre utilisateur plus facilement en raison qu'il a trop d'utilisateurs qui possèdent un similaire nom.

---

## Point d'accès

**```GET /utilisateur/{utilisateur_id}```**

##Exemple
## Ce que le récit nous apprend:
- la consultation des utilisateurs doivent être fait avec authentification
- la recherche est par seulement **```l'utilisateur_id```**
- il applique un filtre dans la collection **```utilisateur```**
- le résultat est sous forme d'une liste 

---

# Création d'un nouveau compte de utilisateur
**un visiteur**, souhaite de créer un compte de utilisateur pour pouvoir créer son propre paquet de carte.

---

## Point d'accès

**```POST /utilisateur```** 

##Exemple
## Ce que le récit nous apprend:
- la création d'un compte peut être fait sans d'authentification ou avec authentification
- les données et les contraintes doivent être définies
- la création d'un compte retourne la ressource et l'id appropriée à la base de donnée

---

# Modification d'un compte utilisateur au complet
**un utilisateur**, a besoin de modifier plusieurs de ces informations dans son compte, mais il a besoin que **Timothé, un administrateur**, lui aide à faire ces modifications en raison de son rôle inférieur.

---

## Point d'accès

**```PUT /utilisateur/{utilisateur_id}```** 

##Exemple
## Ce que le récit nous apprend:
- la modification de tous les champs de l'utilisateur est seulement permis au **```administrateur```** .
- tous les champs de données doivent être définies
- la modification d'un compte inexistant ou entrée des données invalides doivent être prévus

---

# Modification d'un compte utilisateur partiellement
**un utilisateur**, veut changer son mot de passe pour mettre à jour son compte.

---

## Point d'accès

**```PATCH /utilisateur/{utilisateur_id}```**

##Exemple
## Ce que le récit nous apprend:
- la modification d'un des champs peut être fait par un **```utiilisateur```**.
- le champs de données doit être défini
- la modification d'un compte inexistant ou entrée des données invalides doivent être prévus

---

# Modification du rôle d'un compte utilisateur 
**un utiilisateur**, veut changer son rôle de **```utilisateur```** à **```administrateur```**. Cependant, il a un rôle insuffisant pour le changer et il a besoin l'aide de **Timothé, un administrateur**, pour le changer à sa place.

---

## Point d'accès

**```PATCH /utilisateur/{utilisateur_id}```**

##Exemple
## Ce que le récit nous apprend:
- la modification des champs de rôle, id et date de création est strictement réservé à **```l'administrateur```**.
- le champs de données doit être défini
- la modification d'un compte inexistant ou entrée des données invalides doivent être prévus

---

# Suppression d'un compte utilisateur 

**L'administrateur** veut supprimer des comptes de test qu'il a créé pour s'assurer que les mises à jour soient fonctionnels.

---

## Point d'accès

**```DELETE /utilisateur/{utilisateur_id}```** 

## Ce que le récit nous apprend:
- la suppression est réservée au rôle **```d'administrateur```**
- les comptes inexistants et les comptes qui n'ont pas le rôle administrateur doivent être prévus

---

# Suppression de son compte utilisateur 

**un utilisateur**, veut supprimer son propre compte d'utilisateur afin de se créer un nouveau.

---

## Point d'accès

**```DELETE /utilisateur/{utilisateur_id}```** 

##Exemple
## Ce que le récit nous apprend:
- la suppression de compte peut être effectué à **```l'utilisateur```** lui même, mais il doit être seulement son propre compte. 
- la suppression des autres comptes, autre que son propre compte, est réservée au rôle **```d'administrateur```**
- les comptes inexistants et les comptes qui n'ont pas le rôle administrateur doivent être prévus

---

# Qui peut faire quoi
| Opération                       |
|---------------------------------|
| ```GET /utilisateur```               |
| ```GET /utilisateur/{utilisateurId}```    |
| ```POST /utilisateur```              |
| ```PUT /utilisateur{utilisateurId}```              |
| ```PATCH /utilisateur/{utilisateurId}```  |
| ```DELETE /utilisateur/{utilisateurId}``` |

La matrice complète est conservée dans ```documentation/droits-acces.md```.

---

# Bilan final
**Ce que le sprint nous a permis de définir**
- Nous avons appris la structure d'une API
- Nous avons appris comment une API fonctionne
- Nous avons appris biens des choses sur Python


---

# Merci

--- 

# Questions ?
**API de jeu de cartes**

```README.md``` · ```documentation/``` · ```openapi.yml```


