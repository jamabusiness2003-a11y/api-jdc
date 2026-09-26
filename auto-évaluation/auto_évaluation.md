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

-   [x] Le problème auquel répond notre API est clairement présenté.
-   [x] Une personne qui ne connaît pas le projet peut comprendre son
    objectif.
-   [x] Nous expliquons à quels besoins le système répond.
-   [x] La problématique permet de comprendre pourquoi une API est utile
    dans cet environnement.
-   [x] La description est suffisamment précise sans entrer
    prématurément dans les détails techniques.
-   [x] La problématique est cohérente avec les acteurs, l'écosystème et
    les récits présentés ensuite.

### Notre auto-évaluation

**Couverture :** ★★★★★\
**Qualité :** ★★★★★

**Un élément particulièrement réussi :**

Les parties écrites de la description de la problématique sont écrits clairement.

**Un élément à améliorer :**

La description peut recevoir plus de contexte.

------------------------------------------------------------------------

## 2. Description de l'écosystème applicatif de l'API

### Liste de vérification

-   [x] Les principales applications ou systèmes qui communiquent avec
    l'API sont identifiés.
-   [x] Le rôle de chaque application dans l'écosystème est
    compréhensible.
-   [x] Les utilisateurs finaux sont distingués des systèmes qui
    communiquent directement avec l'API.
-   [x] Les liens entre les utilisateurs, les applications et l'API sont
    compréhensibles.
-   [x] Notre diagramme de contexte représente fidèlement l'écosystème
    décrit.
-   [x] Le diagramme et sa source PlantUML sont versionnés dans le
    projet.
-   [x] L'écosystème est cohérent avec les acteurs et les récits
    utilisateurs.
-   [x] Nous sommes capables d'expliquer le diagramme pendant la
    présentation sans simplement le lire.

### Notre auto-évaluation

**Couverture :** ★★★★★\
**Qualité :** ★★★★★

**Un élément particulièrement réussi :**

Les diagrammes sont bien séparées et lisibles.

**Un élément à améliorer :**

Ajouter plus de fonctionnalités.

------------------------------------------------------------------------

## 3. Identification des acteurs et personas

### Liste de vérification

-   [x] Les principaux types d'utilisateurs de notre système sont
    identifiés.
-   [x] Les personas représentent les acteurs importants de nos récits.
-   [x] Chaque persona possède un contexte et des objectifs utiles à la
    compréhension du projet.
-   [x] Les personas permettent de comprendre **pourquoi** différents
    utilisateurs n'ont pas nécessairement les mêmes besoins.
-   [x] Les applications utilisées par les personas sont cohérentes avec
    notre écosystème.
-   [x] Les actions attribuées aux personas correspondent à nos récits
    utilisateurs.
-   [x] Les rôles et droits attribués aux personas sont cohérents avec
    notre documentation des accès.
-   [x] Les personas apportent de l'information utile et ne sont pas
    seulement décoratifs.

### Notre auto-évaluation

**Couverture :** ★★★★★\
**Qualité :** ★★★★★

**Un élément particulièrement réussi :**

Les rôles sont bien distincts et les personnas sont uniques.

**Un élément à améliorer :**

Rajouter plus de différents scénarios.

------------------------------------------------------------------------

## 4. Identification des cas d'utilisation sous forme de récits utilisateurs

### Liste de vérification

-   [x] Nos principales fonctionnalités sont exprimées sous forme de
    récits utilisateurs.
-   [x] Les récits partent des besoins des acteurs plutôt que des
    opérations techniques de l'API.
-   [x] Les différents acteurs concernés par notre API sont suffisamment
    représentés.
-   [x] Les récits permettent de comprendre **ce que l'acteur cherche à
    accomplir et pourquoi**.
-   [x] Les récits couvrent les principales opérations nécessaires sur
    nos ressources.
-   [x] Les récits et scénarios sont cohérents avec nos personas.
-   [x] Les récits permettent de comprendre les différences de besoins
    ou de droits entre les rôles.
-   [x] Les récits sont suffisamment précis pour guider la définition du
    contrat de l'API.
-   [x] Nos récits ne se contredisent pas entre eux.

### Notre auto-évaluation

**Couverture :** ★★★★★\
**Qualité :** ★★★★★

**Un élément particulièrement réussi :**

Répondre aux nombreuses différents types de scénarios.

**Un élément à améliorer :**

Il faut que les réponses du système soient plus claire.

------------------------------------------------------------------------

## 5. Description de l'authentification et des droits d'accès

### Liste de vérification

-   [x] Nous avons identifié ce qui peut être consulté sans
    authentification.
-   [x] Nous avons identifié les opérations qui nécessitent une
    authentification.
-   [x] Les différents rôles nécessaires au fonctionnement de notre API
    sont définis.
-   [x] Pour chaque rôle, nous savons quelles ressources il peut
    consulter.
-   [x] Pour chaque rôle, nous savons quelles ressources il peut créer,
    modifier ou supprimer.
-   [x] Les droits découlent des besoins exprimés dans les récits
    utilisateurs.
-   [x] Notre matrice ou notre documentation des droits permet de voir
    rapidement **qui peut faire quoi**.
-   [x] Les récits, la documentation des droits et le contrat OpenAPI
    sont cohérents entre eux.

### Notre auto-évaluation

**Couverture :** ★★★★★\
**Qualité :** ★★★★★

**Un élément particulièrement réussi :**

Distinguer les différents droit d'accès pour chaque rôle. 

**Un élément à améliorer :**

Ajouter les éléments particulières.

------------------------------------------------------------------------

## 6. Définition du contrat de l'API --- OpenAPI

Le contrat doit traduire techniquement les décisions prises dans les
récits utilisateurs, les droits d'accès et la modélisation des
ressources.

### A. Le contrat répond aux récits utilisateurs

-   [x] Pour chaque récit nécessitant un échange avec l'API, un point
    d'accès approprié est prévu.
-   [x] Les méthodes HTTP correspondent aux opérations décrites dans les
    récits.
-   [x] Les paramètres nécessaires aux différents scénarios sont
    définis.
-   [x] Les corps de requête nécessaires sont définis.
-   [x] Les réponses permettent de réaliser les scénarios décrits.
-   [x] Il n'existe pas de point d'accès important dans OpenAPI dont
    nous sommes incapables d'expliquer le besoin.

### B. Les points d'accès sont définis

-   [x] Les chemins sont cohérents avec les ressources de l'API.
-   [x] Les méthodes HTTP appropriées sont utilisées.
-   [x] Les paramètres de chemin sont définis.
-   [x] Les paramètres de requête nécessaires sont définis.
-   [x] Les corps de requête sont documentés lorsqu'ils sont
    nécessaires.
-   [x] Les principaux codes de réponse sont documentés.
-   [x] Les réponses d'erreur pertinentes sont prévues.

### C. Les schémas sont définis

-   [x] Les principales ressources possèdent un schéma.
-   [x] Les propriétés nécessaires sont définies.
-   [x] Les types de données sont appropriés.
-   [x] Les champs obligatoires et facultatifs sont distingués.
-   [x] Les schémas sont réutilisés lorsque cela est pertinent.
-   [x] Les schémas correspondent aux informations nécessaires dans les
    récits utilisateurs.

### D. L'authentification et les droits sont reflétés dans le contrat

-   [x] Le mécanisme d'authentification est défini dans OpenAPI.
-   [x] Les opérations publiques sont identifiables comme telles.
-   [x] Les opérations protégées indiquent qu'une authentification est
    nécessaire.
-   [x] Les droits prévus sont cohérents avec les rôles définis dans
    notre documentation.
-   [x] Le contrat ne permet pas, par erreur, une opération que nos
    règles d'accès interdisent.

### E. Des exemples permettent de comprendre le contrat

-   [x] Les opérations importantes possèdent des exemples
    représentatifs.
-   [x] Les exemples utilisent des données réalistes et cohérentes entre
    elles.
-   [x] Nous avons prévu des exemples permettant de comprendre les
    réponses destinées aux différents rôles lorsqu'elles diffèrent.
-   [x] Les exemples illustrent les scénarios importants décrits dans
    nos récits.
-   [x] Une personne qui découvre notre API peut comprendre son
    utilisation à partir du contrat et de ses exemples.

### F. Cohérence générale

-   [x] Le fichier OpenAPI est valide.
-   [x] Le contrat est cohérent avec les récits utilisateurs.
-   [x] Le contrat est cohérent avec les droits d'accès.
-   [x] Le contrat est cohérent avec les ressources présentées dans le
    README et la documentation.
-   [x] Nous sommes capables d'expliquer les principaux choix du contrat
    pendant la présentation.

### Notre auto-évaluation

**Couverture :** ★★★★★\
**Qualité et cohérence :** ★★★★★

**Une partie du contrat particulièrement réussie :**

Les réponses des requêtes sont bien complètes.

**Une partie du contrat à améliorer :**

Décrire plus en détails les champs exacts que chaque rôle peut rentrer.

------------------------------------------------------------------------

## 7. Présentation de l'équipe de développement

Ce critère sera principalement observé **pendant la présentation du
sprint**. Il ne nécessite donc pas une documentation importante
supplémentaire dans le dépôt.

### Avant la présentation

-   [x] Tous les membres de l'équipe sont identifiés.
-   [x] Chaque membre de l'équipe participe à la présentation.
-   [x] La présentation permet de comprendre le travail réalisé
    collectivement.
-   [x] Les membres sont capables d'expliquer les principaux choix faits
    par l'équipe.
-   [x] Le README présente clairement le projet.
-   [x] Une licence appropriée a été choisie et est indiquée dans le
    README.

**Sommes-nous prêts à présenter notre travail en équipe ?**\
☐ Oui  ☐ Presque  ☐ Pas encore

**Ce qu'il nous reste à préparer :**

Faire le document marp et révisé.

------------------------------------------------------------------------

# Sommes-nous prêts à présenter le sprint 1 ?

Faites une dernière évaluation d'ensemble. Les étoiles ne constituent
pas une note calculée : elles servent à comparer votre perception de
votre travail avec les critères qui seront utilisés lors de
l'évaluation.

| Critère | Couverture | Qualité | À revoir |
|---|:---:|:---:|:---:|
| 1\. Problématique | ★★★★☆ | ★★★★☆ | ☐ |
| 2\. Écosystème applicatif | ★★★★☆ | ★★★★☆ | ☐ |
| 3\. Acteurs et personas | ★★★★☆ | ★★★★☆ | ☐ |
| 4\. Récits utilisateurs | ★★★★☆ | ★★★★☆ | ☐ |
| 5\. Authentification et droits d'accès | ★★★★☆ | ★★★★☆ | ☐ |
| 6\. Contrat OpenAPI | ★★★★☆ | ★★★★☆ | ☐ |
| 7\. Présentation de l'équipe | ★★★★☆ | ★★★★☆ | ☐ |

## Nos priorités avant la présentation

Parmi tout ce que nous venons de vérifier, quelles sont les **trois
améliorations les plus importantes** à apporter avant la présentation ?

1.  Améliorer les réponses des récits et potentiellement certains scénarios à révisé au long du futur.
2.  Améliorer la description de la problématique, essentiellement pour mieux donner de contexte.
3.  La communication pour l'idée commun du sprint 1.

## Vérification finale

-   [x] Notre dépôt permet de retrouver facilement les éléments
    présentés.
-   [x] Notre documentation, nos récits, nos droits et notre contrat
    OpenAPI racontent **la même API**.
-   [x] La présentation du sprint montre nos choix plutôt qu'une simple
    liste de fichiers produits.
-   [x] Chaque membre de l'équipe sait expliquer le travail réalisé et
    les décisions prises.
-   [x] Nous avons corrigé les problèmes importants repérés pendant
    cette auto-évaluation.