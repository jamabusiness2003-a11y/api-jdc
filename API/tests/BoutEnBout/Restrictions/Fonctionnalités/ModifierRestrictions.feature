# language: fr

Fonctionnalité: Modification partielle des informations d'une restriction
    En tant que gestionnaire du système
    Je veux modifier partiellement les informations d'une restriction
    Afin de maintenir les informations à jour

    Scénario: Modifier partiellement une restriction existante
        Étant donné une restriction existante avec l'identifiant 2
        Et de nouvelles informations valides pour modifier la restriction 2 
        Lorsque je modifie partiellement la restriction 2
        Alors le code de retour est 200
        Et la réponse contient les informations mises à jour de la restriction
        Et la restriction 2 est mise à jour dans le DAO

    Scénario: Refuser la modification d'une restriction inexistante
        Étant donné aucune restriction existante avec l'identifiant 3333
        Et de nouvelles informations valides pour modifier la restriction 3333
        Lorsque je modifie partiellement la restriction 3333
        Alors le code de retour est 404
        Et le message d'erreur indique "restriction inexistante"