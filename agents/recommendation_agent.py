products = {
    "shoes": [
        {"name": "Nike Air Max", "price": 5999},
        {"name": "Adidas Ultraboost", "price": 7999}
    ],
    "tshirt": [
        {"name": "Polo T-Shirt", "price": 1299},
        {"name": "Oversized Tee", "price": 999}
    ],
    "jeans": [
        {"name": "Slim Fit Jeans", "price": 1999},
        {"name": "Regular Fit Jeans", "price": 1799}
    ]
}

def recommend_products(message):
    message = message.lower()
    for category in products:
        if category in message:
            options = ", ".join([p["name"] for p in products[category]])
            return f"Here are some {category} options you may like: {options}."
    return "Could you tell me which product category you're interested in?"
