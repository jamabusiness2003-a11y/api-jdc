# language: fr

Fonctionnalité: Créer un compte utilisateur pour un visiteur
    En tant qu'utilisateur de l'application
    J'ai besoin de créer un nouveau utilisateur
    Afin de l'ajouter à la base de données

    Scénario: Ajouter un nouveau utilisateur valide
        Étant donné un nouveau utilisateur valide à créer
        Lorsque je crée l'utilisateur
        Alors le code de retour est 201
        Et la réponse contient les informations de l'utilisateur
    
    Scénario: Tenter d'ajouter une utilisateur avec un identifiant déjà existant
        Étant donné un utilisateur avec un identifiant déjà existant
        Lorsque je crée l'utilisateur
        Alors le code de retour est 409 
        Et le message d'erreur indique "un utilisateur avec un identifiant déjà existant"
        


