# Part 1: Calculate the tip, tax, and total meal cost

# Ask the user to enter the food charge
food_input = input("Enter the charge for the food: ")

# Convert to float only so we can do decimal math
food_charge = float(food_input)

# Tip and tax percentages
tip_rate = 0.18
tax_rate = 0.07

# Calculate tip amount
tip_amount = food_charge * tip_rate

# Calculate tax amount
tax_amount = food_charge * tax_rate

# Calculate total cost
total_price = food_charge + tip_amount + tax_amount

# Display the results using simple formatting
print("Food charge:", round(food_charge, 2))
print("Tip (18%):", round(tip_amount, 2))
print("Sales tax (7%):", round(tax_amount, 2))
print("Total price:", round(total_price, 2))
