from agents.recommendation_agent import recommend_products
from agents.inventory_agent import check_inventory
from agents.payment_agent import process_payment
from agents.fulfillment_agent import schedule_delivery
from agents.loyalty_agent import apply_loyalty
from agents.post_purchase_agent import post_purchase_help


class SalesAgent:

    def __init__(self):
        self.context = {}
        self.last_recommended = None

    def handle(self, message, channel):
        message = message.lower()
        self.context["last_message"] = message
        self.context["channel"] = channel

        # 1️⃣ Product recommendations
        product_reply = recommend_products(message)
        if product_reply != "Could you tell me which product category you're interested in?":
            self.last_recommended = message
            return product_reply + "\n\nIf you'd like to buy something, just say **'checkout'**."

        # 2️⃣ Inventory queries
        if "stock" in message or "available" in message or "availability" in message:
            return check_inventory(message)

        # 3️⃣ User wants to checkout
        if ("checkout" in message or 
            "proceed" in message or
            "place order" in message or 
            "buy now" in message):

            if not self.last_recommended:
                return "Please tell me what you want to buy first."

            price = 999  # Example price
            return process_payment(price)

        # 4️⃣ Delivery / Pickup
        if "delivery" in message or "pickup" in message:
            return schedule_delivery()

        # 5️⃣ Loyalty / Offers
        if "loyalty" in message or "discount" in message or "offers" in message:
            return apply_loyalty()

        # 6️⃣ Returns / Tracking
        if "track" in message or "refund" in message or "return" in message:
            return post_purchase_help()

        # 7️⃣ Channel switching
        if "kiosk" in message or "mobile" in message or "switch" in message:
            return f"You're now on {channel}. How may I assist you?"

        # 8️⃣ Fallback response
        return "I'm here to help! You can ask about products, checkout, delivery, loyalty, or returns."
