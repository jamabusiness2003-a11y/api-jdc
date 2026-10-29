# language: fr

Fonctionnalité: Supprimer d'une carte
  En tant que gestionnaire du système
  J'ai besoin de retirer une carte
  Afin de l'éliminer du parc de carte

  Scénario: Supprimer une carte existante
    Étant donné une carte existante avec l'identifiant 1
    Lorsque je supprime la carte 1
    Alors le code de retour est 204 

  Scénario: Supprimer une carte inexistante
    Étant donné aucune carte existante avec l'identifiant 8888
    Lorsque je supprime la carte 8888
    Alors le code de retour est 404
    Et le message d'erreur indique "carte inexistante"