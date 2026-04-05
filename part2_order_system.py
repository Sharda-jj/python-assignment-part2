# restaurant system assignment

#  DATA SET


menu = {
    "Paneer Tikka":   {"category": "Starters",  "price": 180.0, "available": True},
    "Chicken Wings":  {"category": "Starters",  "price": 220.0, "available": False},
    "Veg Soup":       {"category": "Starters",  "price": 120.0, "available": True},
    "Butter Chicken": {"category": "Mains",     "price": 320.0, "available": True},
    "Dal Tadka":      {"category": "Mains",     "price": 180.0, "available": True},
    "Veg Biryani":    {"category": "Mains",     "price": 250.0, "available": True},
    "Garlic Naan":    {"category": "Mains",     "price":  40.0, "available": True},
    "Gulab Jamun":    {"category": "Desserts",  "price":  90.0, "available": True},
    "Rasgulla":       {"category": "Desserts",  "price":  80.0, "available": True},
    "Ice Cream":      {"category": "Desserts",  "price": 110.0, "available": False},
}

inventory = {
    "Paneer Tikka":   {"stock": 10, "reorder_level": 3},
    "Chicken Wings":  {"stock":  8, "reorder_level": 2},
    "Veg Soup":       {"stock": 15, "reorder_level": 5},
    "Butter Chicken": {"stock": 12, "reorder_level": 4},
    "Dal Tadka":      {"stock": 20, "reorder_level": 5},
    "Veg Biryani":    {"stock":  6, "reorder_level": 3},
    "Garlic Naan":    {"stock": 30, "reorder_level": 10},
    "Gulab Jamun":    {"stock":  5, "reorder_level": 2},
    "Rasgulla":       {"stock":  4, "reorder_level": 3},
    "Ice Cream":      {"stock":  7, "reorder_level": 4},
}

#  sales log-stores orders for each day
sales_log = {
    "2025-01-01": [
        {"order_id": 1,  "items": ["Paneer Tikka", "Garlic Naan"],          "total": 220.0},
        {"order_id": 2,  "items": ["Gulab Jamun", "Veg Soup"],              "total": 210.0},
        {"order_id": 3,  "items": ["Butter Chicken", "Garlic Naan"],        "total": 360.0},
    ],
    "2025-01-02": [
        {"order_id": 4,  "items": ["Dal Tadka", "Garlic Naan"],             "total": 220.0},
        {"order_id": 5,  "items": ["Veg Biryani", "Gulab Jamun"],           "total": 340.0},
    ],
    "2025-01-03": [
        {"order_id": 6,  "items": ["Paneer Tikka", "Rasgulla"],             "total": 260.0},
        {"order_id": 7,  "items": ["Butter Chicken", "Veg Biryani"],        "total": 570.0},
        {"order_id": 8,  "items": ["Garlic Naan", "Gulab Jamun"],           "total": 130.0},
    ],
    "2025-01-04": [
        {"order_id": 9,  "items": ["Dal Tadka", "Garlic Naan", "Rasgulla"], "total": 300.0},
        {"order_id": 10, "items": ["Paneer Tikka", "Gulab Jamun"],          "total": 270.0},
    ],
}



# TASK 1 — MENU


print("\n--- MENU BY CATEGORY ---")
# keeping order fixed manually so it prints in menu in order.
categories = ["Starters", "Mains", "Desserts"]

for cat in categories:
    print(f"\n===== {cat} =====")
    for name, details in menu.items():
        if details["category"] == cat:
 # showing availability in readable format
            status = "Available" if details["available"] else "Unavailable"
            print(f"{name:<15} ₹{details['price']} [{status}]")

print("\nTotal items:", len(menu))

# counting how many are available using generator expression
available_items = sum(1 for x in menu.values() if x["available"])
print("Available items:", available_items)

exp_item = max(menu, key=lambda x: menu[x]["price"])
print("Most expensive:", exp_item, menu[exp_item]["price"])

print("\nItems under ₹150:")
for name, d in menu.items():
    if d["price"] < 150:
        print(name, d["price"])



# TASK 2 — CART

cart = []

# function to add item into cart with all checks 
def add_item(item, qty):
    if item not in menu:
        print("Item not found in menu")
        return
    if not menu[item]["available"]:
        print("Item currently unavailable")
        return

    for c in cart:
        if c["item"] == item:
            c["quantity"] += qty
            return

    cart.append({"item": item, "quantity": qty, "price": menu[item]["price"]})


def remove_item(item):
    for c in cart:
        if c["item"] == item:
            cart.remove(c)
            return
    print("Item not present in cart")


# simulation
add_item("Paneer Tikka", 2)
add_item("Gulab Jamun", 1)
add_item("Paneer Tikka", 1)# quantity should update
add_item("Mystery Burger", 1)# not in menu
add_item("Chicken Wings", 1) # unavailable
remove_item("Gulab Jamun")

print("\nCart:", cart)

# order summary
print("\n--- ORDER SUMMARY ---")

subtotal = 0
for c in cart:
    total = c["quantity"] * c["price"]
    subtotal += total
    print(f"{c['item']} x{c['quantity']} ₹{total}")

gst = subtotal * 0.05
total_amount = subtotal + gst

print("Subtotal:", subtotal)
print("GST:", round(gst, 2))
print("Total:", round(total_amount, 2))



# TASK 3 — INVENTORY


import copy
# making deep copy so original data is not affected
inventory_backup = copy.deepcopy(inventory)

# test change
inventory["Paneer Tikka"]["stock"] = 2

print("\nChanged:", inventory["Paneer Tikka"])
print("Backup:", inventory_backup["Paneer Tikka"])

# # restoring original inventory
inventory = copy.deepcopy(inventory_backup)

# deducting stock based on cart
for c in cart:
    item = c["item"]
    qty = c["quantity"]

    if inventory[item]["stock"] >= qty:
        inventory[item]["stock"] -= qty
    else:
        print("Low stock for", item)
        inventory[item]["stock"] = 0

# reorder alert
for item, d in inventory.items():
    if d["stock"] <= d["reorder_level"]:
        print(f"⚠ Reorder Alert: {item} — {d['stock']} left")

# final comparison
print("\nFinal inventory:", inventory["Paneer Tikka"])
print("Backup inventory:", inventory_backup["Paneer Tikka"])



# TASK 4 — SALES


print("\n--- SALES REPORT ---")

for date, orders in sales_log.items():
    total = sum(o["total"] for o in orders)
    print(date, "->", total)

best_day = max(sales_log, key=lambda d: sum(o["total"] for o in sales_log[d]))
print("Best day:", best_day)

item_count = {}
for orders in sales_log.values():
    for o in orders:
        for item in o["items"]:
            item_count[item] = item_count.get(item, 0) + 1

print("Most ordered item:", max(item_count, key=item_count.get))

# add new day
sales_log["2025-01-05"] = [
    {"order_id": 11, "items": ["Butter Chicken", "Gulab Jamun", "Garlic Naan"], "total": 490.0},
    {"order_id": 12, "items": ["Paneer Tikka", "Rasgulla"], "total": 260.0},
]

print("\nUpdated revenue:")
for date, orders in sales_log.items():
    total = sum(o["total"] for o in orders)
    print(date, total)

# printing all orders with numbering using enumerate
print("\nAll Orders:")
all_orders = []

for date, orders in sales_log.items():
    for o in orders:
        all_orders.append((date, o))

for i, (date, o) in enumerate(all_orders, 1):
    print(f"{i}. [{date}] Order #{o['order_id']} ₹{o['total']} — {', '.join(o['items'])}")
