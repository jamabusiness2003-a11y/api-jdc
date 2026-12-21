# language: fr

Fonctionnalité: Consultation d'une restriction
    En tant qu'usager du service
    Je veux consulter les informations d'une restriction par son identifiant
    Afin de connaître les détails d'une restriction spécifique

    Scénario: Consulter une restriction existante par son identifiant
        Étant donné une restriction existante avec l'identifiant 1
        Lorsque je consulte la restriction 1
        Alors le code de retour est 200 
        Et la réponse contient les informations de la restriction

    Scénario: Refuser la consultation d'une restriction inexistante
        Étant donné aucune restriction existante avec l'identifiant 9999
        Lorsque je consulte la restriction 9999
        Alors le code de retour est 404
        Et le message d'erreur indique "restriction inexistante"

    Scénario: Consulter la liste de toutes les restrictions
        Étant donné des restrictions existent dans le système
        Lorsque je consulte la liste des restrictions
        Alors le code de retour est 200
        Et la réponse contient la liste de toutes les restrictions