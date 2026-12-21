# language: fr

Fonctionnalité: Remplacement complet d'une restriction
    En tant que gestionnaire du système
    Je veux remplacer les informations d'une restriction
    Afin de maintenir les informations des restrictions à jour

    Scénario: Remplacer une restriction existante avec des informations valides
        Étant donné une restriction existante avec l'identifiant 4
        Et que la restriction ne contient aucune carte
        Et de nouvelles informations valides pour remplacer la restriction 4
        Lorsque je remplace la restriction 4
        Alors le code de retour est 200
        Et la réponse contient les nouvelles informations de la restriction
        Et la restriction 4 est remplacée dans le DAO

    Scénario: Refuser le remplacement d'une restriction par un nom déjà utilisé
        Étant donné une restriction existante avec l'identifiant 1
        Et une autre restriction existante avec le nom "ILLIMITEE"
        Et de nouvelles informations valides pour remplacer la restriction 1
        Et que le nouveau nom est "ILLIMITEE"
        Lorsque je remplace la restriction 1
        Alors le code de retour est 409
        Et le message d'erreur indique "une restriction avec ce nom existe déjà"
        Et la restriction 1 est inchangée dans le DAO

    Scénario: Créer une restriction lorsque l'identifiant n'existe pas
        Étant donné aucune restriction existante avec l'identifiant 999
        Et de nouvelles informations valides pour créer la restriction 999
        Lorsque je remplace la restriction 999
        Alors le code de retour est 201
        Et la réponse contient les nouvelles informations de la restriction
        Et la restriction 999 est ajoutée au DAO

    Scénario: Refuser le remplacement d'une restriction contenant des cartes
        Étant donné une restriction existante avec l'identifiant 1
        Et que la restriction contient 3 cartes
        Et de nouvelles informations valides pour remplacer la restriction 1
        Et que le nouveau nom est "FIRE_TYPE_ONLY"
        Lorsque je remplace la restriction 1
        Alors le code de retour est 409
        Et le message d'erreur indique "impossible de remplacer une restriction contenant des cartes"
        Et la restriction 1 est inchangée dans le DAO