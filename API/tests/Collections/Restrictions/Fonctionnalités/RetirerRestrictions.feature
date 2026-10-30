# language: fr

Fonctionnalité: Retrait d'une restriction
    En tant que gestionnaire du système
    J'ai besoin de retirer une restriction existante
    Afin de la supprimer de la carte

    Scénario: Retirer une restriction existante
        Étant donné une restriction existante
        Lorsque je retire la restriction
        Alors le code de retour est 204

    Scénario: Retirer une restriction inexistante
        Étant donné une restriction inexistante
        Lorsque je retire la restriction
        Alors le code de retour est 404
        Et le message d'erreur indique "restriction inexistante"