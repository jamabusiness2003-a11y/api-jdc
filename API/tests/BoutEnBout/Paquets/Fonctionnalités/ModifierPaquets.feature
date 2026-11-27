# language: fr

Fonctionnalité: Modification des informations d'un paquet
  En tant que gestionnaire du système
  J'ai besoin de modifier en tout ou en partie les informations d'un paquet
  Afin de mettre à jour celle-ci

  Scénario: Modifier un paquet existant
    Étant donné un paquet existant avec l'identifiant 1
    Et les informations d'un nouveau paquet valide
    Lorsque je remplace le paquet 1
    Alors le code de retour est 200
    Et la réponse contient les informations du paquet

  Scénario: Modifier un paquet qui n'existe pas
    Étant donné aucun paquet existant avec l'identifiant 7777
    Et les informations d'un nouveau paquet valide à créer
    Lorsque je remplace le paquet 7777
    Alors le code de retour est 404
    Et le message d'erreur indique "paquet inexistant"