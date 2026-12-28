-- ============================================================
-- La boutique en ligne : la base de données de tout le cours
-- Relancer ce fichier remet tout à zéro
-- ============================================================

SET NAMES utf8mb4;                                                -- les accents de ce fichier sont bien lus partout
DROP DATABASE IF EXISTS boutique;                                 -- efface l'ancienne base, si elle existe
CREATE DATABASE boutique CHARACTER SET utf8mb4;                   -- crée la base ; utf8mb4 accepte les accents et l'arabe
USE boutique;                                                     -- on travaille dans cette base

-- Les clients
CREATE TABLE client (
  num_client INT PRIMARY KEY,                                     -- numéro unique du client
  nom VARCHAR(30) NOT NULL,                                       -- nom, obligatoire
  ville VARCHAR(30)                                               -- ville, peut être inconnue (NULL)
);

-- Les produits
CREATE TABLE produit (
  num_produit INT PRIMARY KEY,                                    -- numéro unique du produit
  libelle VARCHAR(40) NOT NULL,                                   -- nom du produit
  categorie VARCHAR(20) NOT NULL,                                 -- Audio, Informatique...
  prix INT NOT NULL CHECK (prix > 0),                             -- prix en dinars, toujours positif
  stock INT NOT NULL DEFAULT 0 CHECK (stock >= 0)                 -- quantité dans le dépôt
);

-- Les commandes : chacune appartient à un client
CREATE TABLE commande (
  num_commande INT PRIMARY KEY,                                   -- numéro unique de la commande
  date_commande DATE NOT NULL,                                    -- le jour de la commande
  num_client INT NOT NULL,                                        -- qui a commandé
  FOREIGN KEY (num_client) REFERENCES client(num_client)          -- ce client doit exister
);

-- Le contenu des commandes : quel produit, combien
CREATE TABLE ligne (
  num_commande INT,                                               -- quelle commande
  num_produit INT,                                                -- quel produit
  quantite INT NOT NULL CHECK (quantite > 0),                     -- combien d'exemplaires
  PRIMARY KEY (num_commande, num_produit),                        -- un produit une seule fois par commande
  FOREIGN KEY (num_commande) REFERENCES commande(num_commande),   -- la commande existe
  FOREIGN KEY (num_produit) REFERENCES produit(num_produit)       -- le produit existe
);

-- Les abonnés à la newsletter (ils n'ont pas tous acheté)
CREATE TABLE abonne (
  nom VARCHAR(30) PRIMARY KEY,                                    -- nom de l'abonné
  ville VARCHAR(30)                                               -- ville de l'abonné
);

-- Les remises selon le prix
CREATE TABLE tranche (
  prix_min INT PRIMARY KEY,                                       -- début de la tranche
  prix_max INT NOT NULL,                                          -- fin de la tranche
  remise INT NOT NULL                                             -- remise en %
);

INSERT INTO client VALUES
  (1, 'Amine',  'Alger'),
  (2, 'Bilal',  'Oran'),
  (3, 'Karim',  'Alger'),
  (4, 'Yacine', 'Sétif'),
  (5, 'Omar',   NULL);                                            -- Omar n'a pas donné sa ville

INSERT INTO produit VALUES
  (10, 'Casque',    'Audio',        4500, 12),
  (11, 'Écouteurs', 'Audio',        3200, 30),
  (12, 'Clavier',   'Informatique', 2800, 15),
  (13, 'Souris',    'Informatique', 1500, 40),
  (14, 'Chargeur',  'Téléphonie',   1800, 25),
  (15, 'Batterie',  'Téléphonie',   3900,  0);                    -- en rupture, jamais commandée

INSERT INTO commande VALUES
  (101, '2027-01-05', 1),
  (102, '2027-01-06', 2),
  (103, '2027-01-08', 1),
  (104, '2027-01-09', 3),
  (105, '2027-01-12', 4);

INSERT INTO ligne VALUES
  (101, 10, 1), (101, 13, 2),
  (102, 11, 1),
  (103, 11, 2), (103, 14, 1),
  (104, 12, 1), (104, 13, 1),
  (105, 10, 1), (105, 11, 1), (105, 14, 3);

INSERT INTO abonne VALUES
  ('Amine', 'Alger'), ('Yacine', 'Sétif'), ('Sami', 'Béjaïa'), ('Nabil', 'Oran');

INSERT INTO tranche VALUES (0, 1999, 0), (2000, 3999, 5), (4000, 9999, 10);
