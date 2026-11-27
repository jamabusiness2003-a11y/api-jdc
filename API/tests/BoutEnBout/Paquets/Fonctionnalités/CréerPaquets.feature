# language: fr

Fonctionnalité: Création d'un paquet
  En tant que gestionnaire du système
  J'ai besoin de créer un nouveau paquet
  Afin de l'ajouter à la base de données

  Scénario: Ajouter un nouveau paquet valide
    Étant donné un nouveau paquet valide à créer
    Lorsque je crée le paquet
    Alors le code de retour est 201
    Et la réponse contient les informations du paquet

  Scénario: Tenter d'ajouter une paquet avec un identifiant déjà existant
    Étant donné un paquet avec un identifiant déjà existant
    Lorsque je crée le paquet
    Alors le code de retour est 409
    Et le message d'erreur indique "un paquet avec cet identifiant existe déjà"