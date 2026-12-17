-- =====================================================
-- SCRIPT 2 : POPULATION DE LA BASE DE DONNEES API JDC
-- SGBD : MySQL / MariaDB
-- =====================================================

USE database_jdc;

-- Les insertions respectent l'ordre des dependances :
-- Utilisateurs -> Paquets -> Cartes -> Restrictions

-- -----------------------------------------------------
-- Table : Utilisateurs
-- -----------------------------------------------------

INSERT INTO Utilisateurs
    (nom, courriel, mot_de_passe, date_de_creation, `role`)
VALUES
    ('Jean', 'jean@email.com', SHA2('Jean123!', 256), NOW(), 'Utilisateur'),
    ('Marie', 'marie@email.com', SHA2('Marie123!', 256), NOW(), 'Administrateur'),
    ('Pierre', 'pierre@email.com', SHA2('Pierre123!', 256), NOW(), 'Utilisateur');

-- -----------------------------------------------------
-- Table : Paquets
-- -----------------------------------------------------

INSERT INTO Paquets
    (nom, visibilite, utilisateur_id)
VALUES
    ('Mon paquet de feu', 'Publique', 1),
    ('Mon paquet secret', 'Privée', 1),
    ('Paquet de glace', 'Publique', 2),
    ('Paquet de terre', 'Privée', 3);

-- -----------------------------------------------------
-- Table : Cartes
-- -----------------------------------------------------

INSERT INTO Cartes
    (nom, type, code_identifiant, rarete, cout,
     puissance, mots_cles, texte_effet, joueur_id, paquet_id)
VALUES
    (
        'Dragon de feu',
        'Invocation',
        'INV001',
        'L',
        '5',
        '3000 ATK / 2500 DEF',
        JSON_ARRAY('Vol', 'Feu'),
        'Inflige des degats a un adversaire.',
        1,
        1
    ),
    (
        'Boule de feu',
        'Sort',
        'SOR001',
        'R',
        '3',
        NULL,
        JSON_ARRAY('Feu', 'Degats'),
        'Inflige 1000 degats a une cible.',
        1,
        1
    ),
    (
        'Chevalier sombre',
        'Invocation',
        'INV002',
        'M',
        '6',
        '2500 ATK / 2000 DEF',
        JSON_ARRAY('Tenebres', 'Guerrier'),
        'Augmente sa puissance pendant le combat.',
        1,
        2
    ),
    (
        'Mage de glace',
        'Invocation',
        'INV003',
        'R',
        '4',
        '1800 ATK / 1500 DEF',
        JSON_ARRAY('Glace', 'Magie'),
        'Peut ralentir un adversaire.',
        2,
        3
    ),
    (
        'Seisme',
        'Sort',
        'SOR002',
        'C',
        '2',
        NULL,
        JSON_ARRAY('Terre', 'Zone'),
        'Inflige des degats a toutes les unites.',
        3,
        4
    );

-- -----------------------------------------------------
-- Table : Restrictions
-- -----------------------------------------------------

INSERT INTO Restrictions
    (nom, description, carte_id)
VALUES
    (
        'Interdiction de duplication',
        'Cette carte ne peut pas etre presente plusieurs fois dans un paquet.',
        1
    ),
    (
        'Limite de trois',
        'Un maximum de trois exemplaires est autorise.',
        2
    ),
    (
        'Carte legendaire',
        'Un seul exemplaire de cette carte est autorise.',
        3
    ),
    (
        'Restriction de puissance',
        'Cette carte ne peut pas etre utilisee dans certains modes de jeu.',
        4
    );

-- -----------------------------------------------------
-- Verification rapide des insertions
-- -----------------------------------------------------

SELECT * FROM Utilisateurs;
SELECT * FROM Paquets;
SELECT * FROM Cartes;
SELECT * FROM Restrictions;
