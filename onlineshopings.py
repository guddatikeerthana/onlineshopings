
from flask import Flask, render_template_string, request, redirect, session

app = Flask(__name__)
app.secret_key = "my_online_store_2026"

products = [
    {"id": 1, "name": "iPhone 15", "price": 55000, "category": "Mobiles",
     "image": "https://images.unsplash.com/photo-1592750475338-74b7b21085ab?w=500"},
    {"id": 2, "name": "Samsung Mobile", "price": 25000, "category": "Mobiles",
     "image": "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=500"},
    {"id": 3, "name": "Laptop", "price": 45000, "category": "Electronics",
     "image": "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=500"},
    {"id": 4, "name": "Headphones", "price": 1500, "category": "Electronics",
     "image": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500"},
    {"id": 5, "name": "Shoes", "price": 2000, "category": "Fashion",
     "image": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=500"},
    {"id": 6, "name": "Smart Watch", "price": 3000, "category": "Electronics",
     "image": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=500"},
    {"id": 7, "name": "Camera", "price": 32000, "category": "Electronics",
     "image": "https://images.unsplash.com/photo-1516035069371-29a1b244cc32?w=500"},
    {"id": 8, "name": "Backpack", "price": 1200, "category": "Fashion",
     "image": "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=500"}
]

HTML = """
<!DOCTYPE html>
<html>
<head>
<title>ShopEasy - Online Shopping</title>
<meta name="viewport" content="width=device-width, initial-scale=1">

<style>
* { box-sizing: border-box; }

body {
    margin: 0;
    font-family: Arial, sans-serif;
    background: #f4f6f9;
    color: #222;
}

header {
    background: #131921;
    color: white;
    padding: 18px 5%;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 15px;
}

header h1 {
    margin: 0;
    font-size: 26px;
}

nav {
    background: #232f3e;
    padding: 14px;
    text-align: center;
}

nav a {
    color: white;
    text-decoration: none;
    margin: 0 18px;
    font-weight: bold;
}

nav a:hover { color: #ff9900; }

.hero {
    background: linear-gradient(120deg, #172b4d, #2874f0);
    color: white;
    padding: 45px 15px;
    text-align: center;
}

.hero h2 { font-size: 32px; }

.search {
    text-align: center;
    margin: 25px 10px;
}

.search input {
    width: 280px;
    max-width: 65%;
    padding: 13px;
    border: 1px solid #ccc;
    border-radius: 5px;
}

button {
    border: none;
    padding: 12px 18px;
    background: #ff9900;
    color: white;
    border-radius: 5px;
    cursor: pointer;
}

button:hover { background: #e68a00; }

.categories {
    text-align: center;
    margin: 20px;
}

.categories a {
    display: inline-block;
    background: white;
    color: #222;
    padding: 10px 18px;
    margin: 5px;
    border-radius: 20px;
    text-decoration: none;
    border: 1px solid #ddd;
}

.categories a:hover {
    background: #2874f0;
    color: white;
}

h2.section-title {
    text-align: center;
    margin-top: 35px;
}

.products {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 22px;
    padding: 25px 5%;
}

.product {
    background: white;
    border-radius: 12px;
    overflow: hidden;
    text-align: center;
    box-shadow: 0 3px 12px #00000012;
    transition: 0.3s;
}

.product:hover {
    transform: translateY(-5px);
    box-shadow: 0 6px 18px #00000025;
}

.product img {
    width: 100%;
    height: 190px;
    object-fit: cover;
    background: #eee;
}

.product h3 { margin-bottom: 8px; }

.price {
    color: #16833c;
    font-size: 21px;
    font-weight: bold;
}

.product form { padding: 10px 0 20px; }

.add-btn { background: #16833c; }

.add-btn:hover { background: #11672e; }

.cart-box {
    background: white;
    max-width: 850px;
    margin: 30px auto;
    padding: 25px;
    border-radius: 12px;
}

.cart-item {
    border-bottom: 1px solid #ddd;
    padding: 15px 0;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
    flex-wrap: wrap;
}

.cart-item img {
    width: 75px;
    height: 75px;
    object-fit: cover;
    border-radius: 8px;
}

.cart-item button { padding: 7px 12px; }

.remove { background: #dc3545; }

.checkout {
    margin-top: 25px;
    text-align: center;
}

.checkout input {
    padding: 12px;
    margin: 8px;
    width: 80%;
    border: 1px solid #ccc;
    border-radius: 5px;
}

footer {
    background: #131921;
    color: white;
    text-align: center;
    padding: 20px;
    margin-top: 40px;
}

@media(max-width:600px) {
    header { justify-content: center; text-align: center; }
    .hero h2 { font-size: 24px; }
    .cart-box { margin: 15px; }
}
</style>
</head>

<body>

<header>
<h1>🛍️ ShopEasy</h1>
<div>Quality Products | Best Prices</div>
</header>

<nav>
<a href="/">Home</a>
<a href="/cart">🛒 Cart ({{count}})</a>
</nav>

{% if message %}
<p style="text-align:center;color:green;font-weight:bold">
{{message}}
</p>
{% endif %}

{% if page == "home" %}

<section class="hero">
<h2>Welcome to ShopEasy!</h2>
<p>Discover amazing products at the best prices.</p>
</section>

<div class="search">
<form action="/" method="GET">
<input name="search" placeholder="Search your products..." value="{{search}}">
<button type="submit">Search</button>
</form>
</div>

<div class="categories">
<a href="/">All Products</a>
<a href="/?category=Mobiles">Mobiles</a>
<a href="/?category=Electronics">Electronics</a>
<a href="/?category=Fashion">Fashion</a>
</div>

<h2 class="section-title">Featured Products</h2>

<div class="products">
{% for p in products %}
<div class="product">
<img src="{{p.image}}" alt="{{p.name}}">
<h3>{{p.name}}</h3>
<p>{{p.category}}</p>
<p class="price">₹{{"{:,}".format(p.price)}}</p>
<form action="/add/{{p.id}}" method="POST">
<button class="add-btn">🛒 Add to Cart</button>
</form>
</div>
{% else %}
<p>No products found.</p>
{% endfor %}
</div>

{% elif page == "cart" %}

<h2 class="section-title">🛒 Your Shopping Cart</h2>

<div class="cart-box">

{% for item in items %}
<div class="cart-item">
<img src="{{item.image}}" alt="{{item.name}}">

<div>
<h3>{{item.name}}</h3>
<p>₹{{item.price}} × {{item.qty}}</p>
<strong>₹{{item.subtotal}}</strong>
</div>

<div>
<a href="/update/{{item.id}}/minus"><button>-</button></a>
<a href="/update/{{item.id}}/plus"><button>+</button></a>
<a href="/remove/{{item.id}}"><button class="remove">Remove</button></a>
</div>
</div>
{% else %}
<h3>Your cart is empty!</h3>
<a href="/">Continue Shopping</a>
{% endfor %}

<h2>Total: ₹{{total}}</h2>

{% if items %}
<div class="checkout">
<h2>Checkout</h2>
<form action="/checkout" method="POST">
<input name="name" placeholder="Enter your name" required>
<br>
<input name="phone" placeholder="Enter phone number" required>
<br>
<input name="address" placeholder="Enter delivery address" required>
<br><br>
<button type="submit">Place Order</button>
</form>
</div>
{% endif %}

</div>

{% elif page == "success" %}
<div class="cart-box" style="text-align:center">
<h1>🎉 Order Placed Successfully!</h1>
<p>Thank you for shopping with ShopEasy.</p>
<a href="/">Continue Shopping</a>
</div>
{% endif %}

<footer>
<p>© 2026 ShopEasy Online Shopping Store</p>
<p>Thank you for visiting our website!</p>
</footer>

</body>
</html>
"""

def get_cart():
    return session.get("cart", {})

@app.route("/")
def home():
    search = request.args.get("search", "").lower()
    category = request.args.get("category", "")

    filtered = [
        p for p in products
        if search in p["name"].lower()
        and (not category or p["category"] == category)
    ]

    return render_template_string(
        HTML,
        page="home",
        products=filtered,
        count=sum(get_cart().values()),
        search=search,
        message=request.args.get("message", "")
    )

@app.route("/add/<int:pid>", methods=["POST"])
def add(pid):
    if not any(p["id"] == pid for p in products):
        return "Product not found", 404

    cart = get_cart()
    key = str(pid)
    cart[key] = cart.get(key, 0) + 1
    session["cart"] = cart
    return redirect("/cart")

@app.route("/cart")
def cart():
    cart_data = get_cart()
    items = []
    total = 0

    for p in products:
        qty = cart_data.get(str(p["id"]), 0)
        if qty:
            subtotal = p["price"] * qty
            items.append({
                **p,
                "qty": qty,
                "subtotal": subtotal
            })
            total += subtotal

    return render_template_string(
        HTML,
        page="cart",
        items=items,
        total=total,
        count=sum(cart_data.values())
    )

@app.route("/update/<int:pid>/<action>")
def update(pid, action):
    cart = get_cart()
    key = str(pid)

    if key in cart:
        if action == "plus":
            cart[key] += 1
        elif action == "minus":
            cart[key] -= 1
            if cart[key] <= 0:
                cart.pop(key)

    session["cart"] = cart
    return redirect("/cart")

@app.route("/remove/<int:pid>")
def remove(pid):
    cart = get_cart()
    cart.pop(str(pid), None)
    session["cart"] = cart
    return redirect("/cart")

@app.route("/checkout", methods=["POST"])
def checkout():
    name = request.form.get("name", "").strip()
    phone = request.form.get("phone", "").strip()
    address = request.form.get("address", "").strip()

    if not name or not phone or not address or not get_cart():
        return redirect("/cart")

    session["cart"] = {}

    return render_template_string(
        HTML,
        page="success",
        count=0
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
