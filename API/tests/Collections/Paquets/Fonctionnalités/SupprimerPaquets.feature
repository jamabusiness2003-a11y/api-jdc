# language: fr

Fonctionnalité: Supprimer d'un paquet
  En tant que gestionnaire du système
  J'ai besoin de retirer un paquet
  Afin de l'éliminer du parc de paquet

  Scénario: Supprimer un paquet existant
    Étant donné un paquet existant avec l'identifiant 1
    Lorsque je supprime le paquet 1
    Alors le code de retour est 204 

  Scénario: Supprimer un paquet inexistant
    Étant donné aucun paquet existant avec l'identifiant 8888
    Lorsque je supprime le paquet 8888
    Alors le code de retour est 404
    Et le message d'erreur indique "paquet inexistant"