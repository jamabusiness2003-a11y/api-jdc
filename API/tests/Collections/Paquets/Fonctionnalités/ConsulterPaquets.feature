# language: fr

Fonctionnalité: Consultation d'une paquet
  En tant qu'usager du service
  Je veux obtenir les informations d'un paquet par son identifiant
  Afin de connaître les détails d'un paquet spécifique

  Scénario: Obtenir un paquet par son identifiant
    Étant donné un paquet existant avec l'identifiant 1
    Lorsque je consulte le paquet 1
    Alors le code de retour est 200 
    Et la réponse contient les informations du paquet

  Scénario: Obtenir un paquet inexistant
    Étant donné aucun paquet existant avec l'identifiant 9999
    Lorsque je consulte le paquet 9999
    Alors le code de retour est 404
    Et le message d'erreur indique "paquet inexistant"

  Scénario: Obtenir la liste de toutes les paquets
    Étant donné que des paquets existent dans le système
    Lorsque je consulte la liste des paquets
    Alors le code de retour est 200
    Et la réponse contient la liste de toutes les paquets