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
1. **Contexte du projet** - problème, écosystème et acteurs
2. **Une journée dans la vie l'API**
3. **Collections** - fonctionalités racontées par les personas
    - **```cartes```**
    - **```utilisateurs```**
    - **```paquets```**
    - **```restrictions```**
4. **Droits d'accès** - qui peut faire quoi ?
5. **Contrat OpenAPI** - de l'histoire au contrat
6. **Bilan du sprint** - acquis et questions ouvertes 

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

# Faire communiquer tout l'écosystème
Les personnes utilisent le service **à travers des applications** qui communiquent avec l'API.
![width:1050px](../diagrammes/écosystème.svg)

---

# Une journée dans la vie de l'API
Nous allons suivre plusieurs personas au cours d'une même journée.
![width:1050px](../images/personas/complet.png)

---

# Une journée dans la vie de l'API
Chacun veut **acomplir une action concrète**. Son besoin permet de découvrir :
- le ou les points d'accès nécessaires;
- les acteurs et applications impliqués;
- les collections concernées;
- les paramètres, vues, droits ou règles révélés par le récit.

**Persona -> action -> point d'accès -> particulatités de conception**

---

# Collections ```cartes```

---

# Trouver une carte (Visiteur)
**Bob, le visiteur**, veut chercher les informations d'une carte spécifique. Il utilise l'outil de recherche de carte.
![bg right:30% contain](../images/personas/bob.png)

---

## Point d'accès
```
GET /cartes?nom=Gobelin
```
## Ce que le récit nous apprend
- Consultation **publique**, aucune authentification requise;
- Recherche possible par attributs;
- Filtre selon les paramètres;
- Résultat clair, donnant toute l'information requise sur les cartes recherchées.

**Acteur impliqués :** visiteur - Site Web public

---

# Trouver une carte (Utilisateur)
**Sam, l'utilisateur**, clique sur l'image d'une carte de son paquet, il veut voir les informations de la carte de manière plus lisible.
![bg left:30% contain](../images/personas/sam.png)

---

## Point d'accès
```
GET /cartes/{carte_id}
```
## Ce que le récit nous apprend
- Consultation **publique**, aucune authentification requise;
- Point d'accès utilisé par défaut lors de l'observation d'une carte dans un paquet;
- Résultat clair, donnant toute l'information requise sur les cartes recherchées.

**Acteur impliqués :** utilisateur - Site Web public
**Autre collections :** ```paquet```

---

# Ajouter une carte (Administrateur)
**Timothé, l'administrateur**, veut rajouter dans l'API une carte nouvellement sortie.
![bg right:30% contain](../images/personas/timothé.png)

---

## Point d'accès
```
POST /cartes
```
## Ce que le récit nous apprend
- Accès **privé**, une authentification et le rôle ```administrateur``` est requis;
- Doit contenir en corps les attributs de la carte.

**Acteur impliqués :** administrateur - Site web privé

---

# Remplacer une carte (Administrateur)
**Timothé, l'administrateur**, veut remplacer toute les information d'une carte érronée.
![bg left:30% contain](../images/personas/timothé.png)

---

## Point d'accès
```
PUT /cartes/{carte_id}
```
## Ce que le récit nous apprend
- Accès **privé**, une authentification et le rôle ```administrateur``` est requis;
- Doit contenir en corps tout les attributs de la carte.

**Acteur impliqués :** administrateur - Site web privé

---

# Modifier une carte (Administrateur)
**Timothé, l'administrateur**, veut modifier une information d'une carte érronée.
![bg right:30% contain](../images/personas/timothé.png)

---

## Point d'accès
```
PATCH /cartes/{carte_id}
```
## Ce que le récit nous apprend
- Accès **privé**, une authentification et le rôle ```administrateur``` est requis;
- Doit contenir en corps un a plusieurs attributs de la carte.

**Acteur impliqués :** administrateur - Site web privé

---

# Supprimer une carte (Administrateur)
**Timothé, l'administrateur**, veut supprimer une carte.
![bg left:30% contain](../images/personas/timothé.png)

---

## Point d'accès
```
DELETE /cartes/{carte_id}
```
## Ce que le récit nous apprend
- Accès **privé**, une authentification et le rôle ```administrateur``` est requis.

**Acteur impliqués :** administrateur - Site web privé

---

# Qui peut faire quoi
| Opération                       | Visiteur  | Utilisateur | Administrateur |
|---------------------------------|-----------|-------------|----------------|
| ```GET /cartes```               |    ✓      |     ✓       |      ✓         |
| ```GET /cartes/{carte_id}```    |    ✓      |     ✓       |      ✓         |
| ```POST /cartes```              |    —      |     —       |      ✓         |
| ```PUT /cartes/{carte_id}```    |    —      |     —       |      ✓         |
| ```PATCH /cartes/{carte_id}```  |    —      |     —       |      ✓         |
| ```DELETE /cartes/{carte_id}``` |    —      |     —       |      ✓         |

La matrice complète est conservée dans ```documentation/droits-acces.md```.

---

# Passer de l'histoire au contrat
Les décisions découvertes dans les récits se retrouvent dans ```openapi.yml.```
```
Persona
   ↓
Action et scénario
   ↓
Récit utilisateur
   ↓
Point d'accès et données
   ↓
Droits et règles
   ↓
Contrat OpenAPI
```
Le contrat décrit formellement l'API.
La présentation et la documentation expliquent pourquoi elle a cette forme.

---

# Collections paquets

---

# Obtenir les paquets

**Sam, l'utilisateur**, veut obtenir sa liste de paquets de carte.
![bg right:30% contain](../images/personas/sam.png)

---

## Point d'accès

**```GET /paquets```**

## Ce que le récit nous apprend:
- **```l'utilisateur```** peut avoir accès à son paquets de carte.
- le paquet contient toute les cartes que l'utilisateur a mis dedans.
- recherche en fonction du nom donné.
- accès à tous ou accès limité.

**Acteurs impliqués :** utilisateur, visiteur

---

# Créer un paquet

**Sam, l'utilisateur**, veut créer un paquet de carte.
![bg left:30% contain](../images/personas/sam.png)

---

## Point d'accès

**```POST /paquets```**

## Ce que le récit nous apprend:
- un nom et une visibilité peut être attribué au paquet.
- ajoute un nouveau paquet dans la liste de paquet.
- nom obligatoire.
- visibilité automatiquement privée.

**Acteurs impliqués :** utilisateur

---

# Obtenir un paquet spécifique

**Sam, l'utilisateur**, veut obtenir un paquet spécifique de sa liste de paquets.
![bg right:30% contain](../images/personas/sam.png)

---

## Point d'accès

**```GET /paquets{paquetId}```**

## Ce que le récit nous apprend:
- mettre un nombre pour recherche le paquet à l'id correspondant.
- si on recherche l'id du paquet d'un autre **```utilisateur```**, mais qu'il est privée. **```L'utilisateur```** n'aura pas accès à ce paquet.

**Acteurs impliqués :** utilisateur

---

# Modifier un paquet

**Sam, l'utilisateur**, veut modifier un paquet de carte.
![bg left:30% contain](../images/personas/sam.png)

---

## Point d'accès

**```PATCH /paquets{paquetId}```**

## Ce que le récit nous apprend:
- permet de modifier partiellement les informations du paquet.
- après avoir confirmé, les changements seront appliqué sur le paquet. (dans le cas échéant le paquet ne se modifie pas)

**Acteurs impliqués :** utilisateur

---

# Supprimer un paquet

**Sam, l'utilisateur**, veut supprimer un paquet de carte.
![bg right:30% contain](../images/personas/sam.png)

---

## Point d'accès

**```DELETE /paquets{paquetId}```**

## Ce que le récit nous apprend:
- supprime entièrement le paquet.
- confirmation avant la suppression.

**Acteurs impliqués :** utilisateur

---

# Qui peut faire quoi
| Opération                       | Visiteur  | Utilisateur | Administrateur |
|---------------------------------|-----------|-------------|----------------|
| ```GET /paquets```               |    ✓      |     ✓       |      ✓         |
| ```GET /paquets/{paquetId}```    |    —      |     ✓       |      ✓         |
| ```POST /paquets```              |    —      |     ✓       |      ✓         |
| ```PATCH /paquets/{paquetId}```  |    —      |     ✓       |      ✓         |
| ```DELETE /paquets/{paquetId}``` |    —      |     ✓       |      ✓         |

La matrice complète est conservée dans ```documentation/droits-acces.md```.

---

# Passer de l'histoire au contrat
Les décisions découvertes dans les récits se retrouvent dans ```openapi.yml.```
```
Persona
   ↓
Action et scénario
   ↓
Récit utilisateur
   ↓
Point d'accès et données
   ↓
Droits et règles
   ↓
Contrat OpenAPI
```
Le contrat décrit formellement l'API.
La présentation et la documentation expliquent pourquoi elle a cette forme.

---

# Collection restrictions

---

# Voir les restrictions

**Sam, un utilisateur**, veut rechercher la liste de restrictions pour mettre sa carte dans un paquet appropriée qu'il aime.
![bg right:30% contain](../images/personas/sam.png)

---

## Point d'accès

**```GET /restrictions```**

## Ce que le récit nous apprend:
- **```l'utilisateur```** peut voir les restrinctions de ses cartes uniquement s'il est authentifié.
- la carte contient un ou plusieurs restrictions mit par le système.
- recherche toutes les restrictions par carte.
- accès uniquement aux utilisateurs et administrateurs.

**Acteur impliqué :** utilisateur, administrateur

---

# Voir une restriction spécifique d'une carte

**Sam, un utilisateur**, veut rechercher la restriction d'une carte spécifique pour la mettre dans un paquet de cartes appropriée qu'il aime.
![bg left:30% contain](../images/personas/sam.png)

---

## Point d'accès

**```GET /restrictions{restriction_id}```**

## Ce que le récit nous apprend:
- mettre un chiffre (id) pour rechercher la restriction spécifique.
- si on recherche l'id de la restriction d'un autre **```utilisateur```**, mais qu'il est privée. **```L'utilisateur```** n'aura pas accès à cette restrinction.

**Acteur impliqué :** utilisateur, administrateur

---

# Créer une restriction

**Timothé, un administrateur**, veut créer une restriction à l'intérieur d'une carte pour pouvoir la mettre à jour.
![bg right:30% contain](../images/personas/timothé.png)

---

## Point d'accès

**```POST /restrictions```**

## Ce que le récit nous apprend:
- ajoute une nouvelle restriction dans la liste.
- visibilité automatiquement privé.
- un nom, une description et une carte est attribué au restriction.

**Acteur impliqué :** administrateur

---

# Remplacer une restriction

**Timothé, un administrateur**, veut remplacer complètement l'ancienne restriction par une nouvelle dans une carte pour pouvoir la mettre à jour.
![bg left:30% contain](../images/personas/timothé.png)

---

## Point d'accès

**```PUT /restrictions{restrinction_id}```**

## Ce que le récit nous apprend:
- permet de remplacer l'ancienne restriction par une nouvelle restriction.
- doit avoir une restrinction existante pour pouvoir la remplacer complètement.
- après avoir confirmé, les changements seront appliqué sur la restrinction.

**Acteur impliqué :** administrateur

---

# Modifier une restriction

**Timothé, un administrateur**, veut modifier partiellement une restriction dans une carte pour pouvoir la mettre à jour.
![bg right:30% contain](../images/personas/timothé.png)

---

## Point d'accès

**```PATCH /restrictions{restrinction_id}```**

## Ce que le récit nous apprend:
- permet de modifier partiellement les informations du paquet.
- après avoir confirmé, les changements seront appliqué sur la restrinction. 
-  doit avoir une restrinction existante pour pouvoir la modifier partiellement.

**Acteur impliqué :** administrateur

---

# Supprimer une restriction

**Timothé, un administrateur**, veut supprimer  une restriction dans une carte pour pouvoir la mettre à jour.
![bg left:30% contain](../images/personas/timothé.png)

---

## Point d'accès

**```DELETE /restrictions{restrinction_id}```**

## Ce que le récit nous apprend:
- supprime entièrement la restrinction.
- confirmation avant la suppression.

---

# Qui peut faire quoi
| Opération                       | Visiteur  | Utilisateur | Administrateur |
|---------------------------------|-----------|-------------|----------------|
| ```GET /restrictions```               |    —      |     ✓       |      ✓         |
| ```GET /restrictions/{restrictionsId}```    |    —      |     ✓       |      ✓         |
| ```POST /restrictions```              |    —      |     —       |      ✓         |
| ```PUT /restrictions{restrictionsId}```              |    —      |     —       |      ✓         |
| ```PATCH /restrictions/{restrictionsId}```  |    —      |     —       |      ✓         |
| ```DELETE /restrictions/{restrictionsId}``` |    —      |     —       |      ✓         |

La matrice complète est conservée dans ```documentation/droits-acces.md```.

---

# Passer de l'histoire au contrat
Les décisions découvertes dans les récits se retrouvent dans ```openapi.yml.```
```
Persona
   ↓
Action et scénario
   ↓
Récit utilisateur
   ↓
Point d'accès et données
   ↓
Droits et règles
   ↓
Contrat OpenAPI
```
Le contrat décrit formellement l'API.
La présentation et la documentation expliquent pourquoi elle a cette forme.

---


# Collections utilisateur

---

# Trouver un utilisateur

**Sam , un utilisateur**, recherche un autre utilisateur par son nom pour voir sa liste de paquets de carte. Le résultat lui envoye une liste d'utilisateurs avec un nom similaire.

![bg right:30% contain](../images/personas/sam.png)

---

## Point d'accès

**```GET /utilisateur```**

## Ce que le récit nous apprend:
- la consultation des **```utilisateurs```** doivent être fait avec authentification
- la recherche est par le nom
- la résultat est sous forme d'une liste filtrée avec un nom similaire à celui qui est recherché

**Acteurs impliqués :** utilisateur, administrateur

---

# Consulter un utilisateur spécifique

**Sam, le même utilisateur**, veut rechercher un autre utilisateur plus facilement en raison qu'il a trop d'utilisateurs qui possèdent un similaire nom.
![bg left:30% contain](../images/personas/sam.png)

---

## Point d'accès

**```GET /utilisateur/{utilisateur_id}```**

## Ce que le récit nous apprend:
- la consultation des utilisateurs doivent être fait avec authentification
- la recherche est par seulement **```l'utilisateur_id```**
- il applique un filtre dans la collection **```utilisateur```**
- le résultat est sous forme d'une liste 

**Acteurs impliqués :** utilisateur, administrateur

---

# Création d'un nouveau compte de utilisateur
**Bob, un visiteur**, souhaite de créer un compte de utilisateur pour pouvoir créer son propre paquet de carte.
![bg left:30% contain](../images/personas/bob.png)

---

## Point d'accès

**```POST /utilisateur```** 

## Ce que le récit nous apprend:
- la création d'un compte peut être fait sans d'authentification ou avec authentification
- les données et les contraintes doivent être définies
- la création d'un compte retourne la ressource et l'id appropriée à la base de donnée

**Acteurs impliqués :** visiteur, utilisateur, administrateur

---

# Modification d'un compte utilisateur au complet
**Sam, un utilisateur**, a besoin de modifier plusieurs de ces informations dans son compte, mais il a besoin que **Timothé, un administrateur**, lui aide à faire ces modifications en raison de son rôle inférieur.
![bg right:30% contain](../images/personas/timothé.png)

---

## Point d'accès

**```PUT /utilisateur/{utilisateur_id}```** 

## Ce que le récit nous apprend:
- la modification de tous les champs de l'utilisateur est seulement permis au **```administrateur```** .
- tous les champs de données doivent être définies
- la modification d'un compte inexistant ou entrée des données invalides doivent être prévus

**Acteur(s) impliqué(s) :** administrateur

---

# Modification d'un compte utilisateur partiellement
**Sam, un utilisateur**, veut changer son mot de passe pour mettre à jour son compte.
![bg left:30% contain](../images/personas/sam.png)

---

## Point d'accès

**```PATCH /utilisateur/{utilisateur_id}```**

## Ce que le récit nous apprend:
- la modification d'un des champs peut être fait par un **```utiilisateur```**.
- le champs de données doit être défini
- la modification d'un compte inexistant ou entrée des données invalides doivent être prévus

**Acteur(s) impliqué(s) :** utiilisateur, administrateur

---

# Modification du rôle d'un compte utilisateur 
**Sam, un utiilisateur**, veut changer son rôle de **```utilisateur```** à **```administrateur```**. Cependant, il a un rôle insuffisant pour le changer et il a besoin l'aide de **Timothé, un administrateur**, pour le changer à sa place.
![bg right:30% contain](../images/personas/sam.png)

---

## Point d'accès

**```PATCH /utilisateur/{utilisateur_id}```**

## Ce que le récit nous apprend:
- la modification des champs de rôle, id et date de création est strictement réservé à **```l'administrateur```**.
- le champs de données doit être défini
- la modification d'un compte inexistant ou entrée des données invalides doivent être prévus

**Acteur(s) impliqué(s) :** administrateur

---

# Suppression d'un compte utilisateur 

**Timothé** veut supprimer des comptes de test qu'il a créé pour s'assurer que les mises à jour soient fonctionnels.
![bg left:30% contain](../images/personas/timothé.png)

---

## Point d'accès

**```DELETE /utilisateur/{utilisateur_id}```** 

## Ce que le récit nous apprend:
- la suppression est réservée au rôle **```d'administrateur```**
- les comptes inexistants et les comptes qui n'ont pas le rôle administrateur doivent être prévus

**Acteur(s) impliqué(s) :** administrateur

---

# Suppression de son compte utilisateur 

**Sam, un utilisateur**, veut supprimer son propre compte d'utilisateur afin de se créer un nouveau.
![bg right:30% contain](../images/personas/sam.png)

---

## Point d'accès

**```DELETE /utilisateur/{utilisateur_id}```** 

## Ce que le récit nous apprend:
- la suppression de compte peut être effectué à **```l'utilisateur```** lui même, mais il doit être seulement son propre compte. 
- la suppression des autres comptes, autre que son propre compte, est réservée au rôle **```d'administrateur```**
- les comptes inexistants et les comptes qui n'ont pas le rôle administrateur doivent être prévus

**Acteur(s) impliqué(s) :** administrateur

---

# Qui peut faire quoi
| Opération                       | Visiteur  | Utilisateur | Administrateur |
|---------------------------------|-----------|-------------|----------------|
| ```GET /utilisateur```               |    —      |     ✓       |      ✓         |
| ```GET /utilisateur/{utilisateurId}```    |    —      |     ✓       |      ✓         |
| ```POST /utilisateur```              |    ✓      |     ✓       |      ✓         |
| ```PUT /utilisateur{utilisateurId}```              |    —      |     —       |      ✓         |
| ```PATCH /utilisateur/{utilisateurId}```  |    —      |     ✓       |      ✓         |
| ```DELETE /utilisateur/{utilisateurId}``` |    —      |     ✓       |      ✓         |

La matrice complète est conservée dans ```documentation/droits-acces.md```.

---

# Passer de l'histoire au contrat
Les décisions découvertes dans les récits se retrouvent dans ```openapi.yml.```
```
Persona
   ↓
Action et scénario
   ↓
Récit utilisateur
   ↓
Point d'accès et données
   ↓
Droits et règles
   ↓
Contrat OpenAPI
```
Le contrat décrit formellement l'API.
La présentation et la documentation expliquent pourquoi elle a cette forme.

---

# Bilan du sprint 1
**Ce que le sprint nous a permis de définir**
- le problème et l'écosystème applicatif;
- les acteurs et personas;
- les principales fonctionnalités des collections;
- les points d'accès, vues et premiers droits;
- les scénarios d'erreur à prévoir;
- une première version du contrat OpenAPI.

---

# Bilan du sprint 1
## Ce qui reste à définir ou à valider
- les règles métier révélées par les prochains scénarios.

---

# Merci

--- 

# Questions ?
**API de jeu de cartes**

```README.md``` · ```documentation/``` · ```openapi.yml```


