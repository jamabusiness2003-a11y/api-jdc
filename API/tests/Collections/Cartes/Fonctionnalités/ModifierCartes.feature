# language: fr

Fonctionnalité: Modification des informations d'une carte
  En tant que gestionnaire du système
  J'ai besoin de modifier en tout ou en partie les informations d'une carte
  Afin de mettre à jour celle-ci

  Scénario: Modifier une carte existante
    Étant donné une carte existante avec l'identifiant 1
    Et les informations d'une nouvelle carte valide
    Lorsque je remplace la carte 1
    Alors le code de retour est 200
    Et la réponse contient les informations de la carte

  Scénario: Modifier une carte qui n'existe pas
    Étant donné aucune carte existante avec l'identifiant 7777
    Et les informations d'une nouvelle carte valide à créer
    Lorsque je remplace la carte 7777
    Alors le code de retour est 404
    Et le message d'erreur indique "carte inexistante"