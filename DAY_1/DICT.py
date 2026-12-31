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


# Manage product inventory using a nested dictionary
inventory = {
    "Laptop": {"price": 50000, "quantity": 5},
    "Mouse": {"price": 500, "quantity": 20},
    "Keyboard": {"price": 1000, "quantity": 10}
}

# Add a new product
inventory["Monitor"] = {"price": 15000, "quantity": 4}

# Update product quantity
inventory["Laptop"]["quantity"] = 8

# Remove a product
inventory.pop("Mouse")

# Calculate inventory value
total = 0

for product, details in inventory.items():
    value = details["price"] * details["quantity"]
    total += value

    print(product, "Stock Value:", value)

print("Total Inventory Value:", total)


# Manage student marks using dictionary operations
students = {
    "Arun": 85,
    "Anbu": 90,
    "Priya": 75
}

students["Divya"] = 95
students["Arun"] = 88
students.pop("Priya")

for name, marks in students.items():
    print(name, marks)

print("Student Names:", list(students.keys()))
print("Student Marks:", list(students.values()))
print("Total Students:", len(students))


# Count character occurrences using a dictionary
text = "programming"

frequency = {}

for char in text:
    frequency[char] = frequency.get(char, 0) + 1

for char, count in frequency.items():
    print(char, count)


# Analyse employee salaries using a dictionary
employees = {
    "Arun": 30000,
    "Anbu": 45000,
    "Priya": 35000,
    "Divya": 50000
}

total = sum(employees.values())
average = total / len(employees)

highest = max(employees, key=employees.get)

print("Total Salary:", total)
print("Average Salary:", average)
print("Highest Paid Employee:", highest)
print("Highest Salary:", employees[highest])

for name, salary in employees.items():
    if salary > 35000:
        print(name, salary)


# Manage product inventory using a nested dictionary
inventory = {
    "Laptop": {"price": 50000, "quantity": 5},
    "Mouse": {"price": 500, "quantity": 20},
    "Keyboard": {"price": 1000, "quantity": 10}
}

inventory["Monitor"] = {"price": 15000, "quantity": 4}

inventory["Laptop"]["quantity"] = 8

inventory.pop("Mouse")

total = 0

for product, details in inventory.items():
    value = details["price"] * details["quantity"]
    total += value

    print(product, "Stock Value:", value)

print("Total Inventory Value:", total)