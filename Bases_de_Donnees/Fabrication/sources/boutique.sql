-- ============================================================
-- ⟦La boutique en ligne : la base de données de tout le cours¦The online shop: the database of the whole course⟧
-- ⟦Relancer ce fichier remet tout à zéro¦Run this file again to reset everything⟧
-- ============================================================

SET NAMES utf8mb4;                                      -- ⟦les accents de ce fichier sont bien lus partout¦accents in this file are read correctly on every system⟧
DROP DATABASE IF EXISTS boutique;                       -- ⟦efface l'ancienne base, si elle existe¦deletes the old database, if it exists⟧
CREATE DATABASE boutique CHARACTER SET utf8mb4;         -- ⟦crée la base ; utf8mb4 accepte les accents et l'arabe¦creates the database; utf8mb4 accepts Arabic and accents⟧
USE boutique;                                           -- ⟦on travaille dans cette base¦we work in this database⟧

-- ⟦Les clients¦The customers⟧
CREATE TABLE client (
  num_client INT PRIMARY KEY,                           -- ⟦numéro unique du client¦unique number of the customer⟧
  nom VARCHAR(30) NOT NULL,                             -- ⟦nom, obligatoire¦name, required⟧
  ville VARCHAR(30)                                     -- ⟦ville, peut être inconnue (NULL)¦city, can be unknown (NULL)⟧
);

-- ⟦Les produits¦The products⟧
CREATE TABLE produit (
  num_produit INT PRIMARY KEY,                          -- ⟦numéro unique du produit¦unique number of the product⟧
  libelle VARCHAR(40) NOT NULL,                         -- ⟦nom du produit¦name of the product⟧
  categorie VARCHAR(20) NOT NULL,                       -- ⟦Audio, Informatique...¦Audio, Computing...⟧
  prix INT NOT NULL CHECK (prix > 0),                   -- ⟦prix en dinars, toujours positif¦price in dinars, always positive⟧
  stock INT NOT NULL DEFAULT 0 CHECK (stock >= 0)       -- ⟦quantité dans le dépôt¦quantity in the warehouse⟧
);

-- ⟦Les commandes : chacune appartient à un client¦The orders: each one belongs to a customer⟧
CREATE TABLE commande (
  num_commande INT PRIMARY KEY,                         -- ⟦numéro unique de la commande¦unique number of the order⟧
  date_commande DATE NOT NULL,                          -- ⟦le jour de la commande¦the day of the order⟧
  num_client INT NOT NULL,                              -- ⟦qui a commandé¦who ordered⟧
  FOREIGN KEY (num_client) REFERENCES client(num_client) -- ⟦ce client doit exister¦this customer must exist⟧
);

-- ⟦Le contenu des commandes : quel produit, combien¦What is inside the orders: which product, how many⟧
CREATE TABLE ligne (
  num_commande INT,                                     -- ⟦quelle commande¦which order⟧
  num_produit INT,                                      -- ⟦quel produit¦which product⟧
  quantite INT NOT NULL CHECK (quantite > 0),           -- ⟦combien d'exemplaires¦how many items⟧
  PRIMARY KEY (num_commande, num_produit),              -- ⟦un produit une seule fois par commande¦a product only once per order⟧
  FOREIGN KEY (num_commande) REFERENCES commande(num_commande), -- ⟦la commande existe¦the order exists⟧
  FOREIGN KEY (num_produit) REFERENCES produit(num_produit)     -- ⟦le produit existe¦the product exists⟧
);

-- ⟦Les abonnés à la newsletter (ils n'ont pas tous acheté)¦The newsletter subscribers (some never bought anything)⟧
CREATE TABLE abonne (
  nom VARCHAR(30) PRIMARY KEY,                          -- ⟦nom de l'abonné¦name of the subscriber⟧
  ville VARCHAR(30)                                     -- ⟦ville de l'abonné¦city of the subscriber⟧
);

-- ⟦Les remises selon le prix¦The discounts by price⟧
CREATE TABLE tranche (
  prix_min INT PRIMARY KEY,                             -- ⟦début de la tranche¦start of the band⟧
  prix_max INT NOT NULL,                                -- ⟦fin de la tranche¦end of the band⟧
  remise INT NOT NULL                                   -- ⟦remise en %¦discount in %⟧
);

INSERT INTO client VALUES
  (1, 'Amine',  'Alger'),
  (2, 'Bilal',  'Oran'),
  (3, 'Karim',  'Alger'),
  (4, 'Yacine', 'Sétif'),
  (5, 'Omar',   NULL);                                  -- ⟦Omar n'a pas donné sa ville¦Omar did not give his city⟧

INSERT INTO produit VALUES
  (10, 'Casque',    'Audio',        4500, 12),
  (11, 'Écouteurs', 'Audio',        3200, 30),
  (12, 'Clavier',   'Informatique', 2800, 15),
  (13, 'Souris',    'Informatique', 1500, 40),
  (14, 'Chargeur',  'Téléphonie',   1800, 25),
  (15, 'Batterie',  'Téléphonie',   3900,  0);          -- ⟦en rupture, jamais commandée¦out of stock, never ordered⟧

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
