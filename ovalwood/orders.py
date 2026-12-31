"""Rules and data for orders."""
PRODUCTS = {"apples": 2.40, "bread": 3.10, "fish": 7.95, "milk": 1.35}
SHOPS = {"mill": "Mill Street", "station": "At the station", "park": "Park Road", "harbour": "Harbour"}


def create_tables(db):
    db.execute("""CREATE TABLE IF NOT EXISTS orders (
        number INTEGER PRIMARY KEY, shop TEXT, email TEXT, time TEXT, status TEXT DEFAULT 'open')""")
    db.execute("CREATE TABLE IF NOT EXISTS items (number INTEGER, name TEXT, quantity INTEGER)")
    db.commit()


def total(items):
    return round(sum(PRODUCTS[name] * quantity for name, quantity in items.items()), 2)


def place(db, shop, email, time, items):
    cursor = db.execute("INSERT INTO orders (shop, email, time) VALUES (?, ?, ?)", (shop, email, time))
    for name, quantity in items.items():
        if quantity:
            db.execute("INSERT INTO items VALUES (?, ?, ?)", (cursor.lastrowid, name, quantity))
    db.commit()
    return cursor.lastrowid


def find(db, number):
    return db.execute("SELECT * FROM orders WHERE number = ?", (number,)).fetchone()


def open_orders(db, shop):
    return db.execute("SELECT * FROM orders WHERE shop = ? AND status = 'open' ORDER BY time", (shop,)).fetchall()


def set_ready(db, number):
    db.execute("UPDATE orders SET status = 'ready' WHERE number = ?", (number,))
    db.commit()
