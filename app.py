from flask import Flask, render_template

app = Flask(__name__)

sneakers = [
    {
        "id": "air-jordan-1",
        "name": "Air Jordan 1",
        "price": 12999,
        "image": "jordan.jpg",
        "description": "Classic Air Jordan sneaker with premium leather."
    },
    {
        "id": "nike-dunk",
        "name": "Nike Dunk Low",
        "price": 9999,
        "image": "dunk.jpg",
        "description": "Street-style sneaker perfect for everyday wear."
    },
    {
        "id": "yeezy",
        "name": "Adidas Yeezy",
        "price": 14999,
        "image": "yeezy.jpg",
        "description": "Minimal, futuristic sneaker designed by Kanye West."
    }
]

@app.route("/")
def home():
    return render_template("index.html", sneakers=sneakers)

@app.route("/product/<product_id>")
def product(product_id):
    sneaker = next((s for s in sneakers if s["id"] == product_id), None)
    return render_template("product.html", sneaker=sneaker)

if __name__ == "__main__":
    app.run(debug=True)
