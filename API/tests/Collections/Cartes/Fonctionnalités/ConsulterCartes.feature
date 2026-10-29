# language: fr

Fonctionnalité: Consultation d'une carte
  En tant qu'usager du service
  Je veux obtenir les informations d'une carte par son identifiant
  Afin de connaître les détails d'une carte spécifique

  Scénario: Obtenir une carte par son identifiant
    Étant donné une carte existante avec l'identifiant 1
    Lorsque je consulte la carte 1
    Alors le code de retour est 200 
    Et la réponse contient les informations de la carte

  Scénario: Obtenir une carte inexistante
    Étant donné aucune carte existante avec l'identifiant 9999
    Lorsque je consulte la carte 9999
    Alors le code de retour est 404
    Et le message d'erreur indique "carte inexistante"

  Scénario: Obtenir la liste de toutes les cartes
    Étant donné que des cartes existent dans le système
    Lorsque je consulte la liste des cartes
    Alors le code de retour est 200
    Et la réponse contient la liste de toutes les cartes