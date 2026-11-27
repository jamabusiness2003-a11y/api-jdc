# language: fr

Fonctionnalité: Création d'une carte
  En tant que gestionnaire du système
  J'ai besoin de créer une nouvelle carte
  Afin de l'ajouter à la base de données

  Scénario: Ajouter une nouvelle carte valide
    Étant donné une nouvelle carte valide à créer
    Lorsque je crée la carte
    Alors le code de retour est 201
    Et la réponse contient les informations de la carte

  Scénario: Tenter d'ajouter une carte avec un identifiant déjà existant
    Étant donné une carte avec un identifiant déjà existant
    Lorsque je crée la carte
    Alors le code de retour est 409
    Et le message d'erreur indique "une carte avec cet identifiant existe déjà"