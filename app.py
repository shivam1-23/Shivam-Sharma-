from flask import Flask, redirect, render_template, request, session, url_for

app = Flask(__name__)
app.secret_key = "secret123"

# Dummy product database
product = [
    {"id": 1, "name": "Laptop", "price": 50000},
    {"id": 2, "name": "phone", "price": 20000},
    {"id": 3, "name": "HeadPhone", "price": 2000},
]

# Home page
@app.route("/")
def index():
    if "user" not in session:
        return redirect(url_for("login"))
    return render_template("index.html", products=product)

# Add to cart
@app.route("/add_to_cart/<int:product_id>")
def add_to_cart(product_id):
    if "cart" not in session:
        session["cart"] = []
    session["cart"].append(product_id)
    session.modified = True
    return redirect(url_for("index"))

# View cart
@app.route("/cart")
def cart():
    cart_items = []
    total = 0
    if "cart" in session:
        for item_id in session["cart"]:
            for p in product:
                if p["id"] == item_id:
                    cart_items.append(p)
                    total += p["price"]
    return render_template("cart.html", cart_items=cart_items, total=total)

# Clear cart
@app.route("/clear_cart")
def clear_cart():
    session.pop("cart", None)
    return redirect(url_for("cart"))

# Login
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]
        session["user"] = email
        return redirect(url_for("index"))
    return render_template("login.html")

# Logout
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True)