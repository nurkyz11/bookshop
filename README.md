# BookNook — My Online Book Shop

**Student code:** ____________  
**My shop sells:** books (fantasy, classics, mystery and children's literature).

## 1. My files

| File | Part | What it does |
|---|---|---|
| `index.html` | Frontend | Shows the shop, catalogue and basket. |
| `css/style.css` | Frontend | Adds colours, layout and responsive styling. |
| `js/shop-api.js` | Frontend | Loads books, manages the basket and sends API requests. |
| `register.html` | Frontend | Contains the account registration form. |
| `server.py` | Backend | Runs the Python server and handles API requests. |
| `database.sql` | Database | Creates tables and inserts six books. |
| `shop.db` | Database | SQLite file created automatically when the server starts. |
| `database.dbml` | Database design | Editable source for the database diagram. |
| `images/diagram.svg` | Diagram source | Editable architecture diagram. |
| `images/database.svg` | Diagram source | Editable database diagram. |
| `images/diagram.png` | Diagram | PNG architecture diagram showing Frontend, Backend, Database and four data-flow arrows. |
| `images/database.png` | Diagram | PNG database diagram showing products, users, orders and their key relationships. |

## 2. Diagram

The architecture diagram is saved as `images/diagram.png`. It shows the frontend files, the Python backend and the SQLite database. The four arrows show the HTTP request, SQL query, result rows and JSON response.

The database diagram is saved as `images/database.png`. It shows the three tables and how the `orders` table connects `users` and `products`. The editable source diagrams are also included as `images/diagram.svg` and `images/database.svg`.

**My diagram in words:** The frontend sends an HTTP request to the Python backend. The backend runs an SQL query in SQLite. The database returns rows, and the backend sends a JSON response to the frontend.

## 3. Database

- **products** stores books available in the shop: name, author, price, genre and stock.
- **users** stores registered customers and account information. Passwords are stored as salted hashes, not plain text.
- **orders** stores which user ordered which product and the quantity.

A **primary key** gives every row a unique ID. For example, `products.id` identifies one book.

The `orders` table connects users and products with two foreign keys: `user_id` refers to `users.id`, and `product_id` refers to `products.id`. One user can have many order rows, and one product can appear in many order rows.

**My own column:** `genre` in `products`. It stores the book category, such as Fantasy or Mystery.

## 4. SQL queries

**Show all products**
```sql
SELECT * FROM products;
```

**Show products cheaper than $15**
```sql
SELECT name, price FROM products WHERE price < 15;
```

**Show products from cheap to expensive**
```sql
SELECT name, price FROM products ORDER BY price ASC;
```

**Add a new user**
```sql
INSERT INTO users (name, email, password_hash)
VALUES ('Alex Reader', 'alex@example.com', 'replace-with-a-password-hash');
```

**Show all orders of user 1**
```sql
SELECT orders.id, products.name, orders.quantity, orders.created_at
FROM orders
JOIN products ON orders.product_id = products.id
WHERE orders.user_id = 1;
```

## 5. In my words

1. **What does the frontend of my shop do?**  
   The frontend is the part customers see. It displays books, prices and the basket. It also has a registration form and sends requests to the backend.

2. **What does the backend of my shop do?**  
   The backend is the Python server. It receives requests, checks information, reads or changes database records and sends a response to the website.

3. **Why does my shop need a database?**  
   The database stores books, users and orders. The information stays available when the server is restarted.

4. **What happens when a user clicks “Register”?**  
   The browser checks the form and sends the name, email and password to the backend. The backend validates the data, hashes the password and saves the user in the users table. Then it returns the user ID and the page shows a success message.

5. **What was the most difficult part? How did I solve it?**  
   The most difficult part was connecting the website to the database. I solved it by creating API routes in Python and using JavaScript fetch requests to send and receive JSON data.

## Run the project

1. Install Python 3.
2. Open a terminal in this folder.
3. Run `python server.py`.
4. Open `http://localhost:8000` in a browser.
5. Create an account, add books to the basket and place a sample order.

The `shop.db` file is created automatically from `database.sql` on the first start.
