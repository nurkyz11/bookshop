PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS products (
 id INTEGER PRIMARY KEY, name TEXT NOT NULL, author TEXT NOT NULL,
 price INTEGER NOT NULL CHECK(price > 0), genre TEXT NOT NULL,
 stock INTEGER NOT NULL DEFAULT 10 CHECK(stock >= 0)
);
CREATE TABLE IF NOT EXISTS users (
 id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT NOT NULL UNIQUE,
 password_hash TEXT NOT NULL, created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS orders (
 id INTEGER PRIMARY KEY, user_id INTEGER NOT NULL, product_id INTEGER NOT NULL,
 quantity INTEGER NOT NULL CHECK(quantity BETWEEN 1 AND 20),
 created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
 FOREIGN KEY(user_id) REFERENCES users(id), FOREIGN KEY(product_id) REFERENCES products(id)
);
INSERT OR IGNORE INTO products(id,name,author,price,genre,stock) VALUES
(1,'Harry Potter and the Philosopher''s Stone','J. K. Rowling',15,'Fantasy',8),
(2,'The Little Prince','Antoine de Saint-Exupéry',10,'Fable',12),
(3,'The Hobbit','J. R. R. Tolkien',18,'Fantasy',6),
(4,'Alice''s Adventures in Wonderland','Lewis Carroll',12,'Fantasy',9),
(5,'The Adventures of Sherlock Holmes','Arthur Conan Doyle',14,'Mystery',7),
(6,'Pride and Prejudice','Jane Austen',16,'Classic',5);
