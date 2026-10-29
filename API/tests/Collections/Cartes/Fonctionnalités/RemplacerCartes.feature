# language: fr

Fonctionnalité: Remplacer les informations d'une carte
  En tant que gestionnaire du système
  J'ai besoin de modifier en toutes les informations d'une carte
  Afin de mettre à jour celle-ci

  Scénario: Remplacer une carte existante
    Étant donné une carte existante avec l'identifiant 1
    Et les informations d'une nouvelle carte valide
    Lorsque je remplace la carte 1
    Alors le code de retour est 200
    Et la réponse contient les informations de la carte

  Scénario: Remplacer une carte qui n'existe pas
    Étant donné aucune carte existante avec l'identifiant 9999
    Et les informations d'une nouvelle carte valide à créer
    Lorsque je remplace la carte 9999
    Alors le code de retour est 201
    Et la réponse contient les informations de la carte