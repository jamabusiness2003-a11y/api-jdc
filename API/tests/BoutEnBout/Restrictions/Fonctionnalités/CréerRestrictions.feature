# language: fr

Fonctionnalité: Création d'une restriction
    En tant que gestionnaire du système
    J'ai besoin de créer une nouvelle restriction
    Afin de l'ajouter dans une carte

    Scénario: Ajouter une nouvelle restriction valide
        Étant donné une nouvelle restriction valide à créer
        Lorsque je crée la restriction
        Alors le code de retour est 201
        Et la réponse contient les informations de la restriction

    Scénario: Tenter d'ajouter une restriction avec un nom déjà existant
        Étant donné une restriction avec un nom déjà existant
        Lorsque je crée la restriction
        Alors le code de retour est 409
        Et le message d'erreur indique "une restriction avec ce nom existe déjà"

    Scénario: Tenter d'ajouter une restriction avec un identifiant déjà existant
        Étant donné une restriction avec un identifiant déjà existant
        Lorsque je crée la restriction
        Alors le code de retour est 409
        Et le message d'erreur indique "une restriction avec cet identifiant existe déjà"