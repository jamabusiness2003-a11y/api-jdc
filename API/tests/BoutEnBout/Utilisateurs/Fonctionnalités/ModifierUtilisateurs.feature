# language: fr

Fonctionnalité: Modification des informations d'un utilisateur
  En tant que gestionnaire du système
  J'ai besoin de modifier en tout ou en partie les informations d'un utilisateur
  Afin de mettre à jour celle-ci

  Scénario: Modifier un utilisateur existant
    Étant donné un utilisateur existant avec l'identifiant 1
    Et les informations d'un nouveau utilisateur valide
    Lorsque je remplace l'utilisateur 1
    Alors le code de retour est 200
    Et la réponse contient les informations de l'utilisateur

  Scénario: Modifier un utilisateur qui n'existe pas
    Étant donné aucun utilisateur existant avec l'identifiant 7777
    Et les informations d'un nouveau utilisateur valide à créer
    Lorsque je remplace l'utilisateur 7777
    Alors le code de retour est 404
    Et le message d'erreur indique "utilisateur inexistant"