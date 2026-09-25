# Auto-évaluation --- Sprint 1

Cette liste de vérification vous permet de faire un dernier tour de
votre projet avant la présentation du sprint 1. Elle reprend les **mêmes
critères que ceux utilisés pour l'évaluation**.

Les critères sont présentés dans l'ordre où ils interviennent
naturellement dans la conception du projet : comprendre le problème et
son écosystème, identifier les utilisateurs et leurs besoins, déterminer
leurs droits, puis traduire ces décisions dans le contrat de l'API.

L'objectif n'est pas de cocher le plus de cases possible. Utilisez
plutôt les questions pour vérifier que vos choix sont **complets,
cohérents entre eux et suffisamment bien expliqués**.

## Comment utiliser les étoiles ?

Pour chaque critère, examinez séparément la **couverture** et la
**qualité**.

| Étoiles | Interprétation |
|---|:---:|
| ★☆☆☆☆ | Très incomplet ou très faible |
| ★★☆☆☆ | Plusieurs éléments importants manquent ou doivent être retravaillés |
| ★★★☆☆ | Adéquat, mais certains éléments demeurent incomplets ou perfectibles |
| ★★★★☆ | Complet et de bonne qualité |
| ★★★★★ |Très complet, cohérent et particulièrement bien réalisé |

> **Couverture** : avons-nous traité tout ce qui devait l'être ?\
> **Qualité** : ce que nous avons produit est-il clair, pertinent,
> cohérent et suffisamment précis ?

------------------------------------------------------------------------

## 1. Description de la problématique

### Liste de vérification

-   [ ] Le problème auquel répond notre API est clairement présenté.
-   [ ] Une personne qui ne connaît pas le projet peut comprendre son
    objectif.
-   [ ] Nous expliquons à quels besoins le système répond.
-   [ ] La problématique permet de comprendre pourquoi une API est utile
    dans cet environnement.
-   [ ] La description est suffisamment précise sans entrer
    prématurément dans les détails techniques.
-   [ ] La problématique est cohérente avec les acteurs, l'écosystème et
    les récits présentés ensuite.

### Notre auto-évaluation

**Couverture :** ☆☆☆☆☆\
**Qualité :** ☆☆☆☆☆

**Un élément particulièrement réussi :**

...

**Un élément à améliorer :**

...

------------------------------------------------------------------------

## 2. Description de l'écosystème applicatif de l'API

### Liste de vérification

-   [ ] Les principales applications ou systèmes qui communiquent avec
    l'API sont identifiés.
-   [ ] Le rôle de chaque application dans l'écosystème est
    compréhensible.
-   [ ] Les utilisateurs finaux sont distingués des systèmes qui
    communiquent directement avec l'API.
-   [ ] Les liens entre les utilisateurs, les applications et l'API sont
    compréhensibles.
-   [ ] Notre diagramme de contexte représente fidèlement l'écosystème
    décrit.
-   [ ] Le diagramme et sa source PlantUML sont versionnés dans le
    projet.
-   [ ] L'écosystème est cohérent avec les acteurs et les récits
    utilisateurs.
-   [ ] Nous sommes capables d'expliquer le diagramme pendant la
    présentation sans simplement le lire.

### Notre auto-évaluation

**Couverture :** ☆☆☆☆☆\
**Qualité :** ☆☆☆☆☆

**Un élément particulièrement réussi :**

...

**Un élément à améliorer :**

...

------------------------------------------------------------------------

## 3. Identification des acteurs et personas

### Liste de vérification

-   [ ] Les principaux types d'utilisateurs de notre système sont
    identifiés.
-   [ ] Les personas représentent les acteurs importants de nos récits.
-   [ ] Chaque persona possède un contexte et des objectifs utiles à la
    compréhension du projet.
-   [ ] Les personas permettent de comprendre **pourquoi** différents
    utilisateurs n'ont pas nécessairement les mêmes besoins.
-   [ ] Les applications utilisées par les personas sont cohérentes avec
    notre écosystème.
-   [ ] Les actions attribuées aux personas correspondent à nos récits
    utilisateurs.
-   [ ] Les rôles et droits attribués aux personas sont cohérents avec
    notre documentation des accès.
-   [ ] Les personas apportent de l'information utile et ne sont pas
    seulement décoratifs.

### Notre auto-évaluation

**Couverture :** ☆☆☆☆☆\
**Qualité :** ☆☆☆☆☆

**Un élément particulièrement réussi :**

...

**Un élément à améliorer :**

...

------------------------------------------------------------------------

## 4. Identification des cas d'utilisation sous forme de récits utilisateurs

### Liste de vérification

-   [ ] Nos principales fonctionnalités sont exprimées sous forme de
    récits utilisateurs.
-   [ ] Les récits partent des besoins des acteurs plutôt que des
    opérations techniques de l'API.
-   [ ] Les différents acteurs concernés par notre API sont suffisamment
    représentés.
-   [ ] Les récits permettent de comprendre **ce que l'acteur cherche à
    accomplir et pourquoi**.
-   [ ] Les récits couvrent les principales opérations nécessaires sur
    nos ressources.
-   [ ] Les récits et scénarios sont cohérents avec nos personas.
-   [ ] Les récits permettent de comprendre les différences de besoins
    ou de droits entre les rôles.
-   [ ] Les récits sont suffisamment précis pour guider la définition du
    contrat de l'API.
-   [ ] Nos récits ne se contredisent pas entre eux.

### Notre auto-évaluation

**Couverture :** ☆☆☆☆☆\
**Qualité :** ☆☆☆☆☆

**Un élément particulièrement réussi :**

...

**Un élément à améliorer :**

...

------------------------------------------------------------------------

## 5. Description de l'authentification et des droits d'accès

### Liste de vérification

-   [ ] Nous avons identifié ce qui peut être consulté sans
    authentification.
-   [ ] Nous avons identifié les opérations qui nécessitent une
    authentification.
-   [ ] Les différents rôles nécessaires au fonctionnement de notre API
    sont définis.
-   [ ] Pour chaque rôle, nous savons quelles ressources il peut
    consulter.
-   [ ] Pour chaque rôle, nous savons quelles ressources il peut créer,
    modifier ou supprimer.
-   [ ] Les droits découlent des besoins exprimés dans les récits
    utilisateurs.
-   [ ] Notre matrice ou notre documentation des droits permet de voir
    rapidement **qui peut faire quoi**.
-   [ ] Les récits, la documentation des droits et le contrat OpenAPI
    sont cohérents entre eux.

### Notre auto-évaluation

**Couverture :** ☆☆☆☆☆\
**Qualité :** ☆☆☆☆☆

**Un élément particulièrement réussi :**

...

**Un élément à améliorer :**

...

------------------------------------------------------------------------

## 6. Définition du contrat de l'API --- OpenAPI

Le contrat doit traduire techniquement les décisions prises dans les
récits utilisateurs, les droits d'accès et la modélisation des
ressources.

### A. Le contrat répond aux récits utilisateurs

-   [ ] Pour chaque récit nécessitant un échange avec l'API, un point
    d'accès approprié est prévu.
-   [ ] Les méthodes HTTP correspondent aux opérations décrites dans les
    récits.
-   [ ] Les paramètres nécessaires aux différents scénarios sont
    définis.
-   [ ] Les corps de requête nécessaires sont définis.
-   [ ] Les réponses permettent de réaliser les scénarios décrits.
-   [ ] Il n'existe pas de point d'accès important dans OpenAPI dont
    nous sommes incapables d'expliquer le besoin.

### B. Les points d'accès sont définis

-   [ ] Les chemins sont cohérents avec les ressources de l'API.
-   [ ] Les méthodes HTTP appropriées sont utilisées.
-   [ ] Les paramètres de chemin sont définis.
-   [ ] Les paramètres de requête nécessaires sont définis.
-   [ ] Les corps de requête sont documentés lorsqu'ils sont
    nécessaires.
-   [ ] Les principaux codes de réponse sont documentés.
-   [ ] Les réponses d'erreur pertinentes sont prévues.

### C. Les schémas sont définis

-   [ ] Les principales ressources possèdent un schéma.
-   [ ] Les propriétés nécessaires sont définies.
-   [ ] Les types de données sont appropriés.
-   [ ] Les champs obligatoires et facultatifs sont distingués.
-   [ ] Les schémas sont réutilisés lorsque cela est pertinent.
-   [ ] Les schémas correspondent aux informations nécessaires dans les
    récits utilisateurs.

### D. L'authentification et les droits sont reflétés dans le contrat

-   [ ] Le mécanisme d'authentification est défini dans OpenAPI.
-   [ ] Les opérations publiques sont identifiables comme telles.
-   [ ] Les opérations protégées indiquent qu'une authentification est
    nécessaire.
-   [ ] Les droits prévus sont cohérents avec les rôles définis dans
    notre documentation.
-   [ ] Le contrat ne permet pas, par erreur, une opération que nos
    règles d'accès interdisent.

### E. Des exemples permettent de comprendre le contrat

-   [ ] Les opérations importantes possèdent des exemples
    représentatifs.
-   [ ] Les exemples utilisent des données réalistes et cohérentes entre
    elles.
-   [ ] Nous avons prévu des exemples permettant de comprendre les
    réponses destinées aux différents rôles lorsqu'elles diffèrent.
-   [ ] Les exemples illustrent les scénarios importants décrits dans
    nos récits.
-   [ ] Une personne qui découvre notre API peut comprendre son
    utilisation à partir du contrat et de ses exemples.

### F. Cohérence générale

-   [ ] Le fichier OpenAPI est valide.
-   [ ] Le contrat est cohérent avec les récits utilisateurs.
-   [ ] Le contrat est cohérent avec les droits d'accès.
-   [ ] Le contrat est cohérent avec les ressources présentées dans le
    README et la documentation.
-   [ ] Nous sommes capables d'expliquer les principaux choix du contrat
    pendant la présentation.

### Notre auto-évaluation

**Couverture :** ☆☆☆☆☆\
**Qualité et cohérence :** ☆☆☆☆☆

**Une partie du contrat particulièrement réussie :**

...

**Une partie du contrat à améliorer :**

...

------------------------------------------------------------------------

## 7. Présentation de l'équipe de développement

Ce critère sera principalement observé **pendant la présentation du
sprint**. Il ne nécessite donc pas une documentation importante
supplémentaire dans le dépôt.

### Avant la présentation

-   [ ] Tous les membres de l'équipe sont identifiés.
-   [ ] Chaque membre de l'équipe participe à la présentation.
-   [ ] La présentation permet de comprendre le travail réalisé
    collectivement.
-   [ ] Les membres sont capables d'expliquer les principaux choix faits
    par l'équipe.
-   [ ] Le README présente clairement le projet.
-   [ ] Une licence appropriée a été choisie et est indiquée dans le
    README.

**Sommes-nous prêts à présenter notre travail en équipe ?**\
☐ Oui  ☐ Presque  ☐ Pas encore

**Ce qu'il nous reste à préparer :**

...

------------------------------------------------------------------------

# Sommes-nous prêts à présenter le sprint 1 ?

Faites une dernière évaluation d'ensemble. Les étoiles ne constituent
pas une note calculée : elles servent à comparer votre perception de
votre travail avec les critères qui seront utilisés lors de
l'évaluation.

| Critère | Couverture | Qualité | À revoir |
|---|:---:|:---:|:---:|
| 1\. Problématique | ☆☆☆☆☆ | ☆☆☆☆☆ | ☐ |
| 2\. Écosystème applicatif | ☆☆☆☆☆ | ☆☆☆☆☆ | ☐ |
| 3\. Acteurs et personas | ☆☆☆☆☆ | ☆☆☆☆☆ | ☐ |
| 4\. Récits utilisateurs | ☆☆☆☆☆ | ☆☆☆☆☆ | ☐ |
| 5\. Authentification et droits d'accès | ☆☆☆☆☆ | ☆☆☆☆☆ | ☐ |
| 6\. Contrat OpenAPI | ☆☆☆☆☆ | ☆☆☆☆☆ | ☐ |
| 7\. Présentation de l'équipe | ☆☆☆☆☆ | ☆☆☆☆☆ | ☐ |

## Nos priorités avant la présentation

Parmi tout ce que nous venons de vérifier, quelles sont les **trois
améliorations les plus importantes** à apporter avant la présentation ?

1.  ...
2.  ...
3.  ...

## Vérification finale

-   [ ] Notre dépôt permet de retrouver facilement les éléments
    présentés.
-   [ ] Notre documentation, nos récits, nos droits et notre contrat
    OpenAPI racontent **la même API**.
-   [ ] La présentation du sprint montre nos choix plutôt qu'une simple
    liste de fichiers produits.
-   [ ] Chaque membre de l'équipe sait expliquer le travail réalisé et
    les décisions prises.
-   [ ] Nous avons corrigé les problèmes importants repérés pendant
    cette auto-évaluation.