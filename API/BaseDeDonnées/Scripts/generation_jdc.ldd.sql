-- =====================================================
-- SCRIPT 1 : GENERATION DE LA BASE DE DONNEES API JDC
-- SGBD : MySQL / MariaDB
-- =====================================================

CREATE DATABASE IF NOT EXISTS database_jdc
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE database_jdc;

-- -----------------------------------------------------
-- Table : Utilisateurs
-- -----------------------------------------------------

CREATE TABLE IF NOT EXISTS Utilisateurs (
    id INT AUTO_INCREMENT,
    nom VARCHAR(50) NOT NULL,
    courriel VARCHAR(100) NOT NULL,
    mot_de_passe VARCHAR(255) NOT NULL,
    date_de_creation DATETIME NOT NULL,
    `role` ENUM('Utilisateur', 'Administrateur'),

    CONSTRAINT pk_utilisateurs PRIMARY KEY (id)
) ENGINE = InnoDB;

-- -----------------------------------------------------
-- Table : Paquets
-- -----------------------------------------------------

CREATE TABLE IF NOT EXISTS Paquets (
    id INT AUTO_INCREMENT,
    nom VARCHAR(100) NOT NULL,
    visibilite ENUM('Privée', 'Publique'),
    utilisateur_id INT NOT NULL,

    CONSTRAINT pk_paquets PRIMARY KEY (id),
    CONSTRAINT fk_paquets_utilisateurs
        FOREIGN KEY (utilisateur_id)
        REFERENCES Utilisateurs(id)
        ON DELETE CASCADE
        ON UPDATE CASCADE
) ENGINE = InnoDB;

-- -----------------------------------------------------
-- Table : Restrictions
-- -----------------------------------------------------

CREATE TABLE IF NOT EXISTS Restrictions (
    id INT AUTO_INCREMENT,
    nom VARCHAR(100) NOT NULL,
    description VARCHAR(255) NOT NULL,

    CONSTRAINT pk_restrictions PRIMARY KEY (id),
    CONSTRAINT uq_restrictions_nom UNIQUE (nom)
) ENGINE = InnoDB;

-- -----------------------------------------------------
-- Table : Cartes
-- -----------------------------------------------------

CREATE TABLE IF NOT EXISTS Cartes (
    id INT AUTO_INCREMENT,
    nom VARCHAR(100) NOT NULL,
    type ENUM('Invocation', 'Sort', 'Reliqué'),
    code_identifiant VARCHAR(200) NOT NULL,
    rarete ENUM('C', 'R', 'É', 'L', 'M'),
    cout VARCHAR(100) NOT NULL,
    puissance VARCHAR(255) NULL,
    mots_cles JSON,
    texte_effet VARCHAR(255) NULL,
    restriction_id INT NOT NULL,

    CONSTRAINT pk_cartes PRIMARY KEY (id),
    CONSTRAINT fk_cartes_restrictions
        FOREIGN KEY (restriction_id)
        REFERENCES Restrictions(id)
        ON DELETE CASCADE
        ON UPDATE CASCADE
) ENGINE = InnoDB;

-- -----------------------------------------------------
-- Table : PaquetsCartes
-- -----------------------------------------------------

CREATE TABLE IF NOT EXISTS PaquetsCartes (
    id INT AUTO_INCREMENT,
    carte_id INT NOT NULL,
    paquet_id INT NOT NULL,

    CONSTRAINT pk_paquets_cartes PRIMARY KEY (id),
    CONSTRAINT uq_paquets_cartes UNIQUE (carte_id, paquet_id),
    CONSTRAINT fk_paquets_cartes_cartes
        FOREIGN KEY (carte_id)
        REFERENCES Cartes(id)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    CONSTRAINT fk_paquets_cartes_paquets
        FOREIGN KEY (paquet_id)
        REFERENCES Paquets(id)
        ON DELETE CASCADE
        ON UPDATE CASCADE
) ENGINE = InnoDB;