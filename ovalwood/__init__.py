"""Ovalwood Grocers: order online and collect in the shop."""
import os
import sqlite3
from datetime import date

from flask import Flask, g, render_template, request

from . import orders

VERSION = "2.3"


def create_app(database=None):
    app = Flask(__name__)
    app.config["DATABASE"] = database or os.environ.get("DATABASE", "ovalwood.db")

    def db():
        if "db" not in g:
            g.db = sqlite3.connect(app.config["DATABASE"])
            g.db.row_factory = sqlite3.Row
        return g.db

    @app.teardown_appcontext
    def close(error):
        if "db" in g:
            g.pop("db").close()

    with app.app_context():
        orders.create_tables(db())

    @app.get("/health")
    def health():
        db().execute("SELECT 1 FROM orders LIMIT 1")
        return {"status": "ok"}

    @app.get("/")
    def home():
        return render_template("home.html", products=orders.PRODUCTS, shops=orders.SHOPS)

    @app.post("/order")
    def order():
        items = {name: int(request.form.get(name) or 0) for name in orders.PRODUCTS}
        day = request.form.get("date") or date.today().isoformat()

        try:
            number = orders.place(
                db(),
                request.form["shop"],
                request.form["email"],
                day,
                request.form["time"],
                items
            )
        except orders.SlotFull as problem:
            return render_template("problem.html", message=str(problem)), 409

        return render_template("thanks.html", number=number, total=orders.total(items))

    @app.get("/ready/<int:number>")
    def ready(number):
        row = orders.find(db(), number)
        if row is None:
            return {"error": "Order not found"}, 404
        return {"number": number, "status": row["status"]}

    @app.get("/pack/<shop>")
    def pack(shop):
        return {"orders": [{key: r[key] for key in ("number", "collection_date", "time", "status")}
                           for r in orders.open_orders(db(), shop)]}

    @app.post("/pack/<int:number>/ready")
    def mark_ready(number):
        orders.set_ready(db(), number)
        return {"number": number, "status": "ready"}

    return app
