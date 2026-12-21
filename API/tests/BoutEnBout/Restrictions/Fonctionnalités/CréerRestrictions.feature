# language: fr

Fonctionnalité: Création d'une restriction
    En tant que gestionnaire du système
    Je veux créer une nouvelle restriction
    Afin de la rendre disponible dans le système

    Scénario: Créer une restriction avec des informations valides
        Étant donné une nouvelle restriction avec l'identifiant 1
        Lorsque je crée la restriction
        Alors le code de retour est 201
        Et la réponse contient les nouvelles informations de la restriction
        Et la restriction 1 est ajoutée au DAO

    Scénario: Refuser la création d'une restriction avec un nom déjà utilisé
        Étant donné une nouvelle restriction avec l'identifiant 1
        Et que le nom est déjà utilisé
        Lorsque je crée la restriction
        Alors le code de retour est 409
        Et le message d'erreur indique "une restriction avec ce nom existe déjà"

    Scénario: Refuser la création d'une restriction avec un identifiant déjà utilisé
        Étant donné une nouvelle restriction avec l'identifiant 1
        Et que l'identifiant est déjà utilisé
        Lorsque je crée la restriction
        Alors le code de retour est 409
        Et le message d'erreur indique "une restriction avec cet identifiant existe déjà"