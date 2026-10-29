*Fonctionnalité: Consultation d'un utilisateur
  En tant qu'usager du service
  Je veux obtenir les informations d'une station par son identifiant
  Afin de connaître les détails d'une station de vélos libre-service

*Scénario: Obtenir une station par son identifiant
    Étant donné une station existante avec l'identifiant 6001
    Lorsque je consulte la station 6001
    Alors le code de retour est 200 
    Et la réponse contient les informations de la station

*Scénario: Obtenir une station inexistante
    Étant donné aucune station existante avec l'identifiant 9999
    Lorsque je consulte la station 9999
    Alors le code de retour est 404
    Et le message d'erreur indique "station inexistante"

*Scénario: Obtenir la liste de toutes les stations
    Étant donné que des stations existent dans le système
    Lorsque je consulte la liste des stations
    Alors le code de retour est 200
    Et la réponse contient la liste de toutes les stations