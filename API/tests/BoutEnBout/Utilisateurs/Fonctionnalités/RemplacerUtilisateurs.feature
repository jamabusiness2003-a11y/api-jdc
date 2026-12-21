# language: fr

Fonctionnalité: Remplacer les informations d'un utilisateur
  En tant que gestionnaire du système
  J'ai besoin de modifier en toutes les informations d'un utilisateur
  Afin de mettre à jour celle-ci

  Scénario: Remplacer un utilisateur existant
    Étant donné un utilisateur existant avec l'identifiant 1
    Et les informations d'un nouveau utilisateur valide
    Lorsque je remplace l'utilisateur 1
    Alors le code de retour est 200
    Et la réponse contient les informations de l'utilisateur

  Scénario: Remplacer un utilisateur qui n'existe pas
    Étant donné aucun utilisateur existant avec l'identifiant 9999
    Et les informations d'un nouveau utilisateur valide à créer
    Lorsque je remplace l'utilisateur 9999
    Alors le code de retour est 201
    Et la réponse contient les informations de l'utilisateur