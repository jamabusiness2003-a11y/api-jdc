#visiteur

*Fonctionnalité: Créer un compte utilisateur pour un visiteur (post)

En tant qu'utilisateur de l'application,
je veux créer un compte utilisateur
afin d'avoir accès au service dans l'application de JDC.

*Scénario: Créer un compte utilisateur

Étant donné un compte d'utilisateur sera créé avec le nom "Bob", 
    le courriel "Bob@courriel.com" et le mot de passe "bob" 
    ainsi qu'il sera assigné avec l'identifiant "3" après la création
lorsque je vais créer le compte,
alors, le code de retour est 200
    et la réponse contient les informations de l'utilisateur 
    incluant son identifiant, son nom, son courriel, sa date de création et son role.

*Scénario: Créer un compte utilisateur avec les mêmes identifiants

Étant donné un compte d'utilisateur sera créé avec les mêmes identifiants de Bob,
lorsque je vais créer le compte,
alors, le code de retour est 400
et la réponse me donne qu'un compte avec les mêmes identifiants existent déjà.

*Scénario: Créer un compte utilisateur avec des identifiants manquants

Étant donné un compte d'utilisateur sera créé avec les mêmes identifiants de Bob, 
    mais il manque le courriel.
Lorsque je vais créer le compte,
alors, le code de retour est 400
et la réponse me dit qu'il manque le champ courriel à remplir.

#administrateur

*Fonctionnalité: Créer un compte utilisateur à partir du role administrateur (post)

En tant qu'administrateur de l'application,
je veux créer un compte utilisateur
afin de visionner mes droits dans l'application.

*Scénario: Créer un compte utilisateur

Étant donné un compte d'utilisateur sera créé avec le nom "Terry", 
    le courriel "Terry@courriel.com" et le mot de passe "terry" 
    ainsi qu'il sera assigné avec le role "utilisateur" avec l'identifiant "4"
lorsque je vais créer le compte,
alors, le code de retour est 200
    et la réponse contient les informations de l'utilisateur 
    incluant son identifiant, son nom, son courriel, sa date de création et son role.

*Scénario: Créer un compte utilisateur avec les mêmes identifiants

Étant donné un compte d'utilisateur sera créé avec les mêmes identifiants de Terry,
lorsque je vais créer le compte,
alors, le code de retour est 400
et la réponse me donne qu'un compte avec les mêmes identifiants existent déjà.

*Scénario: Créer un compte utilisateur avec des identifiants manquants

Étant donné un compte d'utilisateur sera créé avec les mêmes identifiants de Terry, 
    mais il manque le courriel.
Lorsque je vais créer le compte,
alors, le code de retour est 400
et la réponse me dit qu'il manque le champ courriel à remplir.
