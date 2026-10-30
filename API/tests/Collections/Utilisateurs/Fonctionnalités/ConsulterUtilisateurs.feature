# language: fr

Fonctionnalité: Consultation d'un utilisateur
  En tant qu'usager du service
  Je veux obtenir les informations d'un utilisateur par son identifiant
  Afin de connaître les détails de cet utilisateur

  Scénario: Obtenir un utilisateur par son identifiant
    Étant donné un utilisateur existant avec l'identifiant 1
    Lorsque je consulte l'utilisateur 1
    Alors le code de retour est 200 
    Et la réponse contient les informations de l'utilisateur

  Scénario: Obtenir un utilisateur inexistant
    Étant donné aucun utilisateur existant avec l'identifiant 9999
    Lorsque je consulte l'utilisateur 9999
    Alors le code de retour est 404
    Et le message d'erreur indique "utilisateur inexistant"

  Scénario: Obtenir la liste de toutes les utilisateurs
    Étant donné que des utilisateurs existent dans le système
    Lorsque je consulte la liste des utilisateurs
    Alors le code de retour est 200
    Et la réponse contient la liste de tous les utilisateurs