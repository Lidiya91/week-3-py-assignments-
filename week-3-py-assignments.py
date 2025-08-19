def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        # Apply discount
        final_price = price - (price * discount_percent / 100)
        return final_price
    else:
        # No discount applied
        return price


# Ask user for inputs
original_price = float(input("Enter the original price: "))
discount_percent = float(input("Enter the discount percentage: "))

# Calculate final price
final_price = calculate_discount(original_price, discount_percent)

# Show result
if discount_percent >= 20:
    print(f"The final price after applying {discount_percent}% discount is: {final_price}")
else:
    print(f"No discount applied. The price remains: {final_price}")