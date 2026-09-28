---
marp: true
footer: API de Jeu de cartes - Sprint 1
paginate: true
---

# API de Jeu de cartes
## Sprint 1 - Validation de problématique
### Équipe de déveleppement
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
![width:1050px](../images/personas/timothé.png)

---

# Une journée dans la vie de l'API
Chacun veut **acomplir une action concrète**. Son besoin permet de découvrir :
- le ou les points d'accès nécessaires;
- les acteurs et applications impliqués;
- les collections concernées;
- les paramètres, vues, droits ou règles révélés par le récit.

**Persona -> action -> point d'accès -> particulatités de conception**