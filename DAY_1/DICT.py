# Problem: Product Inventory Management
# You are developing a simple inventory management system for a shop.
# Your tasks
# 1. Display all product details using items().
# 2. Add a new product: Monitor (price ₹12,000, quantity 8).
# 3. Update Laptop price to ₹55,000.
# 4. Sell 2 Mouse units and update its quantity.
# 5. Calculate and display the value of each product (price × quantity).
# 6. Calculate the total inventory value.
# 7. Find the highest-priced product using max().
# 8. Display products with quantity below 10.
# 9. Remove Keyboard using pop().
# 10. Display the final inventory.

inventory = {
    "Laptop": {"price": 50000, "quantity": 5},
    "Mouse": {"price": 500, "quantity": 20},
    "Keyboard": {"price": 1000, "quantity": 10}
}

print(inventory.items())

inventory["Monitor"] = {"price": 12000, "quantity": 8}

inventory["Laptop"]["price"] = 55000

inventory["Mouse"]["quantity"] = 18

for k, v in inventory.items():
    a = v["price"] * v["quantity"]
    print(k, "Value:", a)

t = 0
for k, v in inventory.items():
    a = v["price"] * v["quantity"]
    t += a

print("Total Inventory Value:", t)

highest = max(inventory.items(), key=lambda item: item[1]["price"])
print("Highest Priced Product:", highest)

for k, v in inventory.items():
    if v["quantity"] < 10:
        print("Low Stock:", k, v)

inventory.pop("Keyboard")

print("Final Inventory:", inventory.items())
