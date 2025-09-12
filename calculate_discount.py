# Step 1: Define the function
def calculate_discount(price, discount_percent):
    """
    Calculates the final price after applying a discount.
    Applies the discount only if it is 20% or higher.
    """
    if discount_percent >= 20:
        discount_amount = (discount_percent / 100) * price
        final_price = price - discount_amount
        return final_price
    else:
        return price  # No discount applied

# Step 2: Keep asking user for valid input
while True:
    try:
        original_price = float(input("Enter the original price of the item: "))
        discount_percent = float(input("Enter the discount percentage: "))
        break  # Exit the loop if inputs are valid
    except ValueError:
        print("Invalid input! Please enter numbers only.")

# Step 3: Calculate final price
final_price = calculate_discount(original_price, discount_percent)

# Step 4: Print the result
if final_price < original_price:
    print(f"Discount applied! The final price is: {final_price:.2f}")
else:
    print(f"No discount applied. The original price is: {original_price:.2f}")
