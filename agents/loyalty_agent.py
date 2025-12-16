def apply_loyalty():
    discount = 200  # mock discount
    points_earned = 50

    return (
        f"🎁 Loyalty Applied!\n"
        f"• ₹{discount} discount applied\n"
        f"• You earned {points_earned} new points\n"
        f"Your savings have been updated in your member wallet."
    )
