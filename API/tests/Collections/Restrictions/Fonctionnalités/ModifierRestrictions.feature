# language: fr

Fonctionnalité: Modification des informations d'une restriction
    En tant que gestionnaire du système
    J'ai besoin de modifier partiellement les informations d'une restriction
    Afin de mettre à jour celle-ci

    Scénario: Modifier une restriction existante
        Étant donné une restriction existante avec l'identifiant 2
        Et les informations d'une nouvelle restriction valide
        Lorsque je modifie la restriction 2
        Alors le code de retour est 200
        Et la réponse contient les informations de la restriction

    Scénario: Modifier une restriction inexistante
        Étant donné aucune restriction existante avec l'identifiant 3333
        Et les informations d'une nouvelle restriction valide
        Lorsque je modifie la restriction 3333
        Alors le code de retour est 404
        Et le message d'erreur indique "restriction inexistante"