
from flask import Flask, render_template, jsonify

app = Flask(__name__)

PIZZAS = [
    {
        "id": 1,
        "name": "Margherita",
        "category": "Classic",
        "description": "Fresh mozzarella, tomato sauce, basil and olive oil.",
        "price": 8.90,
        "image": "https://images.unsplash.com/photo-1579751626657-72bc17010498?w=700",
        "tag": "Classic"
    },
    {
        "id": 2,
        "name": "Pepperoni",
        "category": "Classic",
        "description": "Tomato sauce, mozzarella and delicious pepperoni.",
        "price": 10.90,
        "image": "https://images.unsplash.com/photo-1628840042765-356cda07504e?w=700",
        "tag": "Bestseller"
    },
    {
        "id": 3,
        "name": "Quattro Formaggi",
        "category": "Special",
        "description": "A rich combination of mozzarella, gorgonzola, parmesan and ricotta.",
        "price": 12.50,
        "image": "https://images.unsplash.com/photo-1571407970349-bc81e7e96d47?w=700",
        "tag": "Special"
    },
    {
        "id": 4,
        "name": "Vegetarian",
        "category": "Vegetarian",
        "description": "Bell peppers, mushrooms, olives, onions and fresh tomatoes.",
        "price": 10.50,
        "image": "https://images.unsplash.com/photo-1511689660979-10d2b1aada49?w=700",
        "tag": "Vegetarian"
    },
    {
        "id": 5,
        "name": "Hawaiian",
        "category": "Special",
        "description": "Ham, pineapple, mozzarella and delicious tomato sauce.",
        "price": 11.50,
        "image": "https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?w=700",
        "tag": "Popular"
    },
    {
        "id": 6,
        "name": "BBQ Chicken",
        "category": "Special",
        "description": "Grilled chicken, BBQ sauce, red onion and mozzarella.",
        "price": 12.90,
        "image": "https://images.unsplash.com/photo-1593560708920-61dd98c46a4e?w=700",
        "tag": "Chef's choice"
    },
    {
        "id": 7,
        "name": "Diavola",
        "category": "Spicy",
        "description": "Spicy salami, mozzarella, tomato sauce and chili.",
        "price": 11.90,
        "image": "https://images.unsplash.com/photo-1571407970349-bc81e7e96d47?w=700",
        "tag": "Spicy"
    },
    {
        "id": 8,
        "name": "Prosciutto",
        "category": "Classic",
        "description": "Italian ham, mozzarella, tomato sauce and oregano.",
        "price": 11.90,
        "image": "https://images.unsplash.com/photo-1579751626657-72bc17010498?w=700",
        "tag": "Italian"
    }
]


@app.route("/")
def home():
    return render_template("index.html", pizzas=PIZZAS)


@app.route("/api/menu")
def menu():
    return jsonify(PIZZAS)


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "Pizza Restaurant Web App"
    })


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=8000,
        debug=False
    )
