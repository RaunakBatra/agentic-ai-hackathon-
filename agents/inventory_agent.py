inventory = {
    "Nike Air Max": 12,
    "Adidas Ultraboost": 0,
    "Polo T-Shirt": 15,
    "Oversized Tee": 7,
    "Slim Fit Jeans": 5,
    "Regular Fit Jeans": 0
}

def check_inventory(message):
    message = message.lower()

    for product in inventory:
        if product.lower() in message:
            stock = inventory[product]
            if stock > 0:
                return f"Yes! '{product}' is available. {stock} units left."
            else:
                return f"Sorry, '{product}' is currently out of stock."

    return "Please tell me the exact product name to check availability."
