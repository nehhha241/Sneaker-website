import sqlite3
from flask import Flask, render_template, session, redirect, url_for, request

app = Flask(__name__)
app.secret_key = "supersecretkey"

#-- DATABASE HELPER --
def get_all_sneakers():
    conn = sqlite3.connect("sneakers.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM sneakers")
    sneakers = cursor.fetchall()
    conn.close()
    return sneakers


def get_sneaker_by_id(id):
    conn = sqlite3.connect("sneakers.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM sneakers WHERE id = ?", (id,))
    sneaker = cursor.fetchone()
    conn.close()
    return sneaker


#-- ROUTES --

@app.route("/")
def home():
    sneakers = get_all_sneakers()
    return render_template("index.html", sneakers=sneakers)


@app.route("/product/<id>")
def product(id):
    sneaker = get_sneaker_by_id(id)
    return render_template("product.html", sneaker=sneaker)


@app.route("/add-to-cart/<product_id>")
def add_to_cart(product_id):
    if "cart" not in session:
        session["cart"] = []

    session["cart"].append(product_id)
    session.modified = True
    return redirect(url_for("cart"))


@app.route("/cart")
def cart():
    cart_items = []
    total = 0

    for product_id in session.get("cart", []):
        sneaker = get_sneaker_by_id(product_id)
        if sneaker:
            cart_items.append(sneaker)
            total += sneaker["price"]

    return render_template("cart.html", cart_items=cart_items, total=total)


@app.route("/checkout")
def checkout():
    cart_items = []
    total = 0

    for product_id in session.get("cart", []):
        sneaker = get_sneaker_by_id(product_id)
        if sneaker:
            cart_items.append(sneaker)
            total += sneaker["price"]

    return render_template("checkout.html", cart=cart_items, total=total)


@app.route("/admin", methods=["GET", "POST"])
def admin():
    if request.method == "POST":
        id = request.form["id"]
        name = request.form["name"]
        price = request.form["price"]
        image = request.form["image"]
        description = request.form["description"]

        conn = sqlite3.connect("sneakers.db")
        cursor = conn.cursor()
        cursor.execute("""
        INSERT INTO sneakers (id, name, price, image, description)
        VALUES (?, ?, ?, ?, ?)
        """, (id, name, price, image, description))
        conn.commit()
        conn.close()

        return redirect(url_for("home"))

    return render_template("admin.html")


if __name__ == "__main__":
    app.run(debug=True)
