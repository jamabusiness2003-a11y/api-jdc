# language: fr

Fonctionnalité: Remplacement d'une restriction
    En tant que gestionnaire du système
    J'ai besoin de remplacer les informations d'une restriction
    Afin de maintenir à jour les informations de la carte

    Scénario: Remplacer une restriction avec des informations valides
        Étant donné une restriction existante à remplacer
        Lorsque je remplace la restriction 4
        Alors le code de retour est 200
        Et la réponse contient les nouvelles informations de la restriction

    Scénario: Tenter de remplacer une restriction par une restriction avec un nom déjà existant
        Étant donné une restriction à remplacer avec un nom déjà existant
        Lorsque je remplace la restriction 1
        Alors le code de retour est 409
        Et le message d'erreur indique "une restriction avec ce nom existe déjà"

    Scénario: Remplacer une restriction avec un identifiant inexistant
        Étant donné une nouvelle restriction avec un identifiant inexistant
        Lorsque je remplace la restriction 999
        Alors le code de retour est 201
        Et la réponse contient les nouvelles informations de la restriction

    Scénario: Refuser le remplacement lorsque l'identifiant ne correspand pas à celui du chemin
        Étant donné une restriction avec l'identifiant 1 existe
        Lorsque je remplace la restriction 2
        Et j'utilise l'identifiant 1 dans le chemin de la requête
        Alors le code de retour est 400
        Et le message d'erreur indique "L'identifiant de la restriction ne correspond pas à celui du chemin."