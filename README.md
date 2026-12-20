# API de jeu de Cartes

# L'équipe: Tristan Lesage, Emmanuel Derby Vilmé, Jamario Merzon, Kenny Hua

## Présentation du projet

Ce projet consiste à concevoir et à développer une **API REST pour un service de jeu de cartes**.

Le service permet aux utilisateurs de **rechercher des cartes, consulter leurs informations et les organiser en paquets**. Les utilisateurs peuvent expérimenter avec différents paquets et de créer leur propres compositions en respectant les règles et restriction du jeu.

L'API permet notamment de rechercher et de récupérer les informations associé aux cartes. Elle a pour objectif de fournir aux joueurs une interface simple et accessible pour **consulter, gérer et expérimenter avec les cartes et leurs paquets.**

Ce projet met en pratique les principles du développement d'un API REST, notamment la création d'endpoints, la gestion des requêtes, la manipulation de données et la validation des règles métier. Les données sont retournées dans un format structuré afin de pouvoir être facilement utilisées par différents applications clients, comme une application web ou mobile.

## Fonctionnement du service:

Le système doit notamment permettre de gérer:

* User(admins/joueurs)
* Liste de cartes
* Liste des decks
* Banlist/forbidden/restriction

Les utilisateurs du service sont majoritairement des joueurs sans besoin d'abonnement. Il y a aussi des utilisateurs qui seront des administrateurs pour gérer des problèmes techniques ou des attaques de piratages.

L'application te laisse en tout le temps de créer, de modifier et d'enlever un deck de cartes. Elle doit maintenir à jour sur les cartes qui seront dans la liste de restriction et la limite d'une quantité de chaque copie de cartes pendant la création d'un des decks. Lorsque le deck sera créé, le joueur peut le sauvegarder dans son compte pour le modifier plus tard.

## Écosystème:

Notre API est utilisé comme un point central pour notre application.

Elle pourra être utilisée par:

* le site public qui laisse les visiteurs regarder les différents decks publiés aux visiteurs
* le site web qui laisse gérer leur compte
* l'application qui laisse créer des decks ainsi que chercher les cartes
* l'application pour le support technique et la gestion des bugs
* l'application de l'admin qui laisse gérer les autres fonctionnalités comme l'ajout des nouvelles cartes, la modification de la liste de restrictions

Ces fonctionnalités dans l'application communiquent avec l'API qui fournit une espace commune pour accéder aux ressources et pour réaliser les opérations demandées.

```plantuml
@startuml
::include{file=documentation/diagrammes/écosystème.puml}
@enduml
```

## Licence:

Ce projet est distribué sous licence **[Creative Commons Attribution – Pas d'Utilisation Commerciale – Partage dans les Mêmes 
Conditions 4.0 International (CC BY-NC-SA 4.0)](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.fr)**.


## Déclaration d’utilisation de l’intelligence artificielle générative (IAg)

![Production partagée avec l’IAg](IAg_partagee.png){width=50%}

**Niveau 3 — Production partagée avec l’IAg (Assistance partagée).**

Ce projet et son matériel pédagogique ont été élaborés en collaboration avec ChatGPT (OpenAI, notamment le modèle GPT-6.2), Claude Ai (notamment le modèle 5.5) et Gemini (notamment le modèle automatique gratuit). L’IAg a contribué à la conception, à la production et à la refactorisation du code, à l’élaboration des tests, des diagrammes et des documents pédagogiques. Les orientations pédagogiques, les choix d’architecture, la révision et la validation des propositions relèvent de l’enseignante responsable du projet.

Cette déclaration se réfère au niveau 3 du cadre de l’Université du Québec à Chicoutimi (UQAC), qui décrit une contribution importante de l’IAg à une production élaborée en collaboration avec une personne.

Référence : Services de la bibliothèque – Accompagnement pédagogique et en technologies éducatives (APTE). (2025). [Pictogrammes de déclaration des niveaux d’utilisation de l’intelligence artificielle générative (IAg)](https://www.uqac.ca/ressourcespedago/iag/). Université du Québec à Chicoutimi.

Cette licence permet de partager et d'adapter le contenu du projet, à condition d'en attribuer la provenance, de ne pas l'utiliser à des fins commerciales et de distribuer les œuvres dérivées sous la même licence.