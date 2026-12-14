"""Backend for My Online Book Shop. Run: python server.py"""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import hashlib, json, secrets, sqlite3
BASE_DIR=Path(__file__).resolve().parent
DB_PATH=BASE_DIR/"shop.db"
SCHEMA_PATH=BASE_DIR/"database.sql"
def connect_db():
    db=sqlite3.connect(DB_PATH); db.row_factory=sqlite3.Row
    db.execute("PRAGMA foreign_keys=ON"); return db
def initialize_database():
    if not DB_PATH.exists():
        with connect_db() as db: db.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))
def hash_password(password):
    salt=secrets.token_hex(16)
    digest=hashlib.pbkdf2_hmac("sha256",password.encode(),salt.encode(),180000)
    return salt+"$"+digest.hex()
class ShopHandler(SimpleHTTPRequestHandler):
    def send_json(self,payload,status=200):
        body=json.dumps(payload).encode()
        self.send_response(status); self.send_header("Content-Type","application/json; charset=utf-8")
        self.send_header("Content-Length",str(len(body))); self.send_header("Cache-Control","no-store")
        self.end_headers(); self.wfile.write(body)
    def read_json(self):
        length=int(self.headers.get("Content-Length","0"))
        if length>20000: raise ValueError("Request is too large.")
        return json.loads(self.rfile.read(length).decode())
    def do_GET(self):
        if self.path=="/api/products":
            with connect_db() as db: rows=db.execute("SELECT id,name,author,price,genre FROM products ORDER BY id").fetchall()
            self.send_json([dict(row) for row in rows]); return
        super().do_GET()
    def do_POST(self):
        try:
            data=self.read_json()
            if self.path=="/api/register": self.register_user(data)
            elif self.path=="/api/orders": self.create_orders(data)
            else: self.send_json({"error":"Endpoint not found."},404)
        except (ValueError,json.JSONDecodeError) as error:
            self.send_json({"error":str(error) or "Invalid request."},400)
        except sqlite3.IntegrityError:
            self.send_json({"error":"Email already exists or order data is invalid."},409)
    def register_user(self,data):
        name=str(data.get("name","")).strip(); email=str(data.get("email","")).strip().lower()
        password=str(data.get("password",""))
        if len(name)<2 or "@" not in email or len(password)<8:
            self.send_json({"error":"Enter a name, valid email and password of at least 8 characters."},400); return
        with connect_db() as db:
            cursor=db.execute("INSERT INTO users(name,email,password_hash) VALUES(?,?,?)",(name,email,hash_password(password)))
            user_id=cursor.lastrowid
        self.send_json({"message":"Account created.","user_id":user_id},201)
    def create_orders(self,data):
        user_id=data.get("user_id"); items=data.get("items",[])
        if not isinstance(user_id,int) or not isinstance(items,list) or not items:
            self.send_json({"error":"A registered user and at least one item are required."},400); return
        order_ids=[]
        with connect_db() as db:
            if db.execute("SELECT id FROM users WHERE id=?",(user_id,)).fetchone() is None:
                self.send_json({"error":"Please register before ordering."},403); return
            for item in items:
                product_id=item.get("product_id"); quantity=item.get("quantity")
                if not isinstance(product_id,int) or not isinstance(quantity,int) or not 1<=quantity<=20:
                    raise ValueError("Quantity must be from 1 to 20 and product must be valid.")
                cursor=db.execute("INSERT INTO orders(user_id,product_id,quantity) VALUES(?,?,?)",(user_id,product_id,quantity))
                order_ids.append(cursor.lastrowid)
        self.send_json({"message":"Order created.","order_ids":order_ids},201)
if __name__=="__main__":
    initialize_database()
    print("BookNook is running at http://localhost:8000")
    ThreadingHTTPServer(("localhost",8000),ShopHandler).serve_forever()
