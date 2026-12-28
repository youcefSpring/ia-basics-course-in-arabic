-- ============================================================
-- The online shop: the database of the whole course
-- Run this file again to reset everything
-- ============================================================

SET NAMES utf8mb4;                                             -- accents in this file are read correctly on every system
DROP DATABASE IF EXISTS shop;                                  -- deletes the old database, if it exists
CREATE DATABASE shop CHARACTER SET utf8mb4;                    -- creates the database; utf8mb4 accepts Arabic and accents
USE shop;                                                      -- we work in this database

-- The customers
CREATE TABLE customer (
  customer_id INT PRIMARY KEY,                                 -- unique number of the customer
  name VARCHAR(30) NOT NULL,                                   -- name, required
  city VARCHAR(30)                                             -- city, can be unknown (NULL)
);

-- The products
CREATE TABLE product (
  product_id INT PRIMARY KEY,                                  -- unique number of the product
  label VARCHAR(40) NOT NULL,                                  -- name of the product
  category VARCHAR(20) NOT NULL,                               -- Audio, Computing...
  price INT NOT NULL CHECK (price > 0),                        -- price in dinars, always positive
  stock INT NOT NULL DEFAULT 0 CHECK (stock >= 0)              -- quantity in the warehouse
);

-- The orders: each one belongs to a customer
CREATE TABLE orders (
  order_id INT PRIMARY KEY,                                    -- unique number of the order
  order_date DATE NOT NULL,                                    -- the day of the order
  customer_id INT NOT NULL,                                    -- who ordered
  FOREIGN KEY (customer_id) REFERENCES customer(customer_id)   -- this customer must exist
);

-- What is inside the orders: which product, how many
CREATE TABLE order_line (
  order_id INT,                                                -- which order
  product_id INT,                                              -- which product
  quantity INT NOT NULL CHECK (quantity > 0),                  -- how many items
  PRIMARY KEY (order_id, product_id),                          -- a product only once per order
  FOREIGN KEY (order_id) REFERENCES orders(order_id),          -- the order exists
  FOREIGN KEY (product_id) REFERENCES product(product_id)      -- the product exists
);

-- The newsletter subscribers (some never bought anything)
CREATE TABLE subscriber (
  name VARCHAR(30) PRIMARY KEY,                                -- name of the subscriber
  city VARCHAR(30)                                             -- city of the subscriber
);

-- The discounts by price
CREATE TABLE price_band (
  min_price INT PRIMARY KEY,                                   -- start of the band
  max_price INT NOT NULL,                                      -- end of the band
  discount INT NOT NULL                                        -- discount in %
);

INSERT INTO customer VALUES
  (1, 'Amine',  'Algiers'),
  (2, 'Bilal',  'Oran'),
  (3, 'Karim',  'Algiers'),
  (4, 'Yacine', 'Setif'),
  (5, 'Omar',   NULL);                                         -- Omar did not give his city

INSERT INTO product VALUES
  (10, 'Headset',    'Audio',        4500, 12),
  (11, 'Earbuds', 'Audio',        3200, 30),
  (12, 'Keyboard',   'Computing', 2800, 15),
  (13, 'Mouse',    'Computing', 1500, 40),
  (14, 'Charger',  'Phones',   1800, 25),
  (15, 'Powerbank',  'Phones',   3900,  0);                    -- out of stock, never ordered

INSERT INTO orders VALUES
  (101, '2027-01-05', 1),
  (102, '2027-01-06', 2),
  (103, '2027-01-08', 1),
  (104, '2027-01-09', 3),
  (105, '2027-01-12', 4);

INSERT INTO order_line VALUES
  (101, 10, 1), (101, 13, 2),
  (102, 11, 1),
  (103, 11, 2), (103, 14, 1),
  (104, 12, 1), (104, 13, 1),
  (105, 10, 1), (105, 11, 1), (105, 14, 3);

INSERT INTO subscriber VALUES
  ('Amine', 'Algiers'), ('Yacine', 'Setif'), ('Sami', 'Bejaia'), ('Nabil', 'Oran');

INSERT INTO price_band VALUES (0, 1999, 0), (2000, 3999, 5), (4000, 9999, 10);
