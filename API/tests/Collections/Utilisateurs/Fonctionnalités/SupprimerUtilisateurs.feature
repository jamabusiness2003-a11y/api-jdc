# language: fr

Fonctionnalité: Supprimer d'un utilisateur
  En tant que gestionnaire du système
  J'ai besoin de retirer un utilisateur
  Afin de l'éliminer l'utilisateur

  Scénario: Supprimer un utilisateur existant
    Étant donné un utilisateur existant avec l'identifiant 1
    Lorsque je supprime l'utilisateur 1
    Alors le code de retour est 204 

  Scénario: Supprimer un utilisateur inexistant
    Étant donné aucun utilisateur existant avec l'identifiant 8888
    Lorsque je supprime l'utilisateur 8888
    Alors le code de retour est 404
    Et le message d'erreur indique "utilisateur inexistant"