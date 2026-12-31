"""Rules and data for orders."""

PRODUCTS = {"apples": 2.40, "bread": 3.10, "fish": 7.95, "milk": 1.35}

SHOPS = {
    "mill": "Mill Street",
    "station": "At the station",
    "park": "Park Road",
    "harbour": "Harbour",
}

SLOT_LIMITS = {"mill": 6}

LAST_COLLECTION = {"station": "18:00"}


class SlotFull(Exception):
    """This collection time has no space left."""


def create_tables(db):
    db.execute("""CREATE TABLE IF NOT EXISTS orders (
        number INTEGER PRIMARY KEY,
        shop TEXT,
        email TEXT,
        time TEXT,
        status TEXT DEFAULT 'open'
    )""")

    db.execute("""
        CREATE TABLE IF NOT EXISTS items (
            number INTEGER,
            name TEXT,
            quantity INTEGER
        )
    """)

    columns = [row[1] for row in db.execute("PRAGMA table_info(orders)")]
    if "collection_date" not in columns:
        db.execute("ALTER TABLE orders ADD COLUMN collection_date TEXT")

    db.commit()


def total(items):
    return round(sum(PRODUCTS[name] * quantity for name, quantity in items.items()), 2)


def place(db, shop, email, date, time, items):
    last = LAST_COLLECTION.get(shop)
    if last is not None and time > last:
        raise SlotFull(
            f"The last collection at this shop is {last}. Please choose an earlier time."
        )

    # Lock first, so that two customers cannot both take the last place.
    db.execute("BEGIN IMMEDIATE")
    limit = SLOT_LIMITS.get(shop)

    booked = db.execute(
        "SELECT COUNT(*) FROM orders WHERE shop = ? AND collection_date = ? AND time = ?",
        (shop, date, time)
    ).fetchone()[0]

    if limit is not None and booked >= limit:
        db.rollback()
        raise SlotFull(f"{time} on {date} is full. Please choose another time.")

    cursor = db.execute(
        "INSERT INTO orders (shop, email, collection_date, time) VALUES (?, ?, ?, ?)",
        (shop, email, date, time)
    )

    for name, quantity in items.items():
        if quantity:
            db.execute(
                "INSERT INTO items VALUES (?, ?, ?)",
                (cursor.lastrowid, name, quantity)
            )

    db.commit()
    return cursor.lastrowid


def find(db, number):
    return db.execute(
        "SELECT * FROM orders WHERE number = ?",
        (number,)
    ).fetchone()


def open_orders(db, shop):
    return db.execute(
        "SELECT * FROM orders WHERE shop = ? AND status = 'open' ORDER BY time",
        (shop,)
    ).fetchall()


def set_ready(db, number):
    db.execute(
        "UPDATE orders SET status = 'ready' WHERE number = ?",
        (number,)
    )
    db.commit()