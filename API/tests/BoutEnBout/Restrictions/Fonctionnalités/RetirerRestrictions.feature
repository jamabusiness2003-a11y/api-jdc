# language: fr

Fonctionnalité: Retrait d'une restriction
    En tant que gestionnaire du système
    Je veux retirer une restriction existante
    Afin de la supprimer de la carte

    Scénario: Retirer une restriction existante
        Étant donné une restriction existante avec l'identifiant 1
        Et que la restriction ne contient aucune carte
        Lorsque je retire la restriction 1
        Alors le code de retour est 204
        Et la restriction 1 est supprimée du DAO

    Scénario: Refuser le retrait d'une restriction inexistante
        Étant donné aucune restriction existante avec l'identifiant 9999
        Lorsque je retire la restriction 9999
        Alors le code de retour est 404
        Et le message d'erreur indique "restriction inexistante"
        Et aucune restriction n'est supprimée du DAO
    
    Scénario: Refuser le retrait d'une restriction contenant des cartes
        Étant donné une restriction existante avec l'identifiant 1
        Et que la restriction contient 3 cartes
        Lorsque je retire la restriction 1
        Alors le code de retour est 409
        Et le message d'erreur indique "impossible de supprimer une restriction contenant des cartes"
        Et la restriction 1 est inchangée dans le DAO