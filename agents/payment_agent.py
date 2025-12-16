import random

def process_payment(amount):
    result = random.choice(["success", "failure"])

    if result == "success":
        order_id = random.randint(10000, 99999)
        return f"✅ Payment of ₹{amount} successful!\nYour order ID is #{order_id}."
    
    return "❌ Payment failed due to a gateway error. Please try again."
