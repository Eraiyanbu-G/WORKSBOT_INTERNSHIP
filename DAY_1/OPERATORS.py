# Electricity Bill Calculator
# Write a Python program that accepts electricity consumption units and calculates the total electricity bill.
# Billing rates
# Consumption	Rate per unit
# First 100 units	₹2
# Next 100 units (101–200)	₹3
# Next 100 units (201–300)	₹5
# Above 300 units	₹7

units = int(input("Enter electricity units: "))

if units <= 100:
    bill = units * 2

elif units <= 200:
    bill = (100 * 2) + ((units - 100) * 3)

elif units <= 300:
    bill = (100 * 2) + (100 * 3) + ((units - 200) * 5)

else:
    bill = (100 * 2) + (100 * 3) + (100 * 5) + ((units - 300) * 7)

print(f"Consumed Units: {units}")
print(f"Total Electricity Bill: ₹{bill}")

# Shopping Discount Calculator
# Write a Python program that calculates the final bill for a customer purchasing three products.
# Requirements
# Get the following inputs:
# - Product 1 price
# - Product 2 price
# - Product 3 price
# - Is the customer a premium member? (True or False)
# Discount rules
# 1. Calculate the total price of all three products.
# 2. If the total exceeds ₹5,000, apply a 10% discount.
# 3. If the customer is a premium member, apply an additional 5% discount.
# 4. Calculate the final bill.
# 5. Display the total price, discount amount and final bill.

p1 = float(input("Enter product 1 price: "))
p2 = float(input("Enter product 2 price: "))
p3 = float(input("Enter product 3 price: "))

premium = input("Are you a premium member? (yes/no): ").lower() == "yes"
total = p1 + p2 + p3
discount = 0
premium_discount = 0

if total > 5000:
    discount = total * 10 / 100
discounted_price = total - discount

if premium:
    premium_discount = discounted_price * 5 / 100
final_bill = discounted_price - premium_discount

print(f"Total Price: ₹{total}")
print(f"Regular Discount: ₹{discount}")
print(f"Premium Discount: ₹{premium_discount}")
print(f"Final Bill: ₹{final_bill}")