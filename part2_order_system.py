# PART 2 - Data Structures
# Theme: Restaurant Menu & Order Management System


import copy  
# PROVIDED DATA 
menu = {
    "Paneer Tikka":   {"category": "Starters",  "price": 180.0, "available": True},
    "Chicken Wings":  {"category": "Starters",  "price": 220.0, "available": False},
    "Veg Soup":       {"category": "Starters",  "price": 120.0, "available": True},
    "Butter Chicken": {"category": "Mains",     "price": 320.0, "available": True},
    "Dal Tadka":      {"category": "Mains",     "price": 180.0, "available": True},
    "Veg Biryani":    {"category": "Mains",     "price": 250.0, "available": True},
    "Garlic Naan":    {"category": "Mains",     "price": 40.0,  "available": True},
    "Gulab Jamun":    {"category": "Desserts",  "price": 90.0,  "available": True},
    "Rasgulla":       {"category": "Desserts",  "price": 80.0,  "available": True},
    "Ice Cream":      {"category": "Desserts",  "price": 110.0, "available": False},
}

inventory = {
    "Paneer Tikka":   {"stock": 10, "reorder_level": 3},
    "Chicken Wings":  {"stock": 8,  "reorder_level": 3},
    "Veg Soup":       {"stock": 15, "reorder_level": 5},
    "Butter Chicken": {"stock": 12, "reorder_level": 4},
    "Dal Tadka":      {"stock": 20, "reorder_level": 5},
    "Veg Biryani":    {"stock": 6,  "reorder_level": 3},
    "Garlic Naan":    {"stock": 30, "reorder_level": 10},
    "Gulab Jamun":    {"stock": 5,  "reorder_level": 2},
    "Rasgulla":       {"stock": 4,  "reorder_level": 3},
    "Ice Cream":      {"stock": 7,  "reorder_level": 4},
}

sales_log = {
    "2025-01-01": [
        {"order_id": 1, "items": ["Paneer Tikka", "Garlic Naan"],        "total": 220.0},
        {"order_id": 2, "items": ["Gulab Jamun", "Veg Soup"],            "total": 210.0},
        {"order_id": 3, "items": ["Butter Chicken", "Garlic Naan"],      "total": 360.0},
    ],
    "2025-01-02": [
        {"order_id": 4, "items": ["Dal Tadka", "Garlic Naan"],           "total": 220.0},
        {"order_id": 5, "items": ["Veg Biryani", "Veg Biryani"],         "total": 340.0},
    ],
    "2025-01-03": [
        {"order_id": 6, "items": ["Paneer Tikka", "Rasgulla"],           "total": 260.0},
        {"order_id": 7, "items": ["Butter Chicken", "Veg Biryani"],      "total": 570.0},
        {"order_id": 8, "items": ["Garlic Naan", "Gulab Jamun"],         "total": 130.0},
    ],
    "2025-01-04": [
        {"order_id": 9,  "items": ["Dal Tadka", "Garlic Naan", "Rasgulla"], "total": 300.0},
        {"order_id": 10, "items": ["Paneer Tikka", "Gulab Jamun"],          "total": 270.0},
    ],
}


# TASK 1 - Explore the Menu (5 marks)

print("=" * 50)
print("          TASK 1 - Explore the Menu")
print("=" * 50)

# --- Part 1: Print full menu grouped by category ---

# First collect all unique categories from the menu
# We use a set to avoid duplicates, then sort it for consistent order
categories = sorted(set(item["category"] for item in menu.values()))

for category in categories:
    print(f"\n===== {category} =====")

    # Loop through every item in menu and print only those in this category
    for item_name, details in menu.items():
        if details["category"] == category:
            # Show availability as a readable label
            availability = "Available" if details["available"] else "Unavailable"
            # :<15 = left-align name in 15 chars, :>8 = right-align price in 8 chars
            print(f"  {item_name:<16} ₹{details['price']:>7.2f}  [{availability}]")

# --- Part 2: Compute and print stats using dictionary methods ---

total_items     = len(menu)                              # total number of menu items
available_items = sum(1 for v in menu.values() if v["available"])  # count available ones

# Find most expensive item - max() compares by price value
most_expensive_name  = max(menu, key=lambda x: menu[x]["price"])
most_expensive_price = menu[most_expensive_name]["price"]

# Find all items priced under ₹150
cheap_items = [(name, details["price"]) for name, details in menu.items()
               if details["price"] < 150]

print(f"\n--- Menu Stats ---")
print(f"  Total items on menu    : {total_items}")
print(f"  Available items        : {available_items}")
print(f"  Most expensive item    : {most_expensive_name} (₹{most_expensive_price:.2f})")
print(f"  Items priced under ₹150:")
for name, price in cheap_items:
    print(f"    - {name}: ₹{price:.2f}")


# TASK 2 - Cart Operations (8 marks)

print("\n" + "=" * 50)
print("        TASK 2 - Cart Operations")
print("=" * 50)

# Cart starts as an empty list of dictionaries
cart = []

# --- Function to ADD an item to the cart ---
def add_to_cart(item_name, quantity):
    # Check 1: Does the item exist in the menu?
    if item_name not in menu:
        print(f"  ❌ '{item_name}' does not exist in the menu.")
        return

    # Check 2: Is the item available?
    if not menu[item_name]["available"]:
        print(f"  ❌ '{item_name}' is currently unavailable.")
        return

    # Check 3: Is the item already in the cart?
    # Loop through cart to find if it's already there
    for cart_item in cart:
        if cart_item["item"] == item_name:
            # If found, just increase quantity instead of adding duplicate
            cart_item["quantity"] += quantity
            print(f"  ✅ '{item_name}' quantity updated to {cart_item['quantity']}.")
            return

    # If not found in cart, add it as a new entry
    cart.append({
        "item":     item_name,
        "quantity": quantity,
        "price":    menu[item_name]["price"]
    })
    print(f"  ✅ '{item_name}' x{quantity} added to cart.")

# --- Function to REMOVE an item from the cart ---
def remove_from_cart(item_name):
    for cart_item in cart:
        if cart_item["item"] == item_name:
            cart.remove(cart_item)   # remove the matching dictionary
            print(f"  🗑️  '{item_name}' removed from cart.")
            return
    # If we reach here, item wasn't found in cart
    print(f"  ⚠️  '{item_name}' is not in the cart.")

# --- Function to UPDATE quantity of an item in the cart ---
def update_quantity(item_name, new_quantity):
    for cart_item in cart:
        if cart_item["item"] == item_name:
            cart_item["quantity"] = new_quantity
            print(f"  🔄 '{item_name}' quantity updated to {new_quantity}.")
            return
    print(f"  ⚠️  '{item_name}' is not in the cart.")

# --- Function to PRINT current cart state ---
def print_cart(label="Current Cart"):
    print(f"\n  [{label}]")
    if not cart:
        print("    Cart is empty.")
    else:
        for c in cart:
            print(f"    - {c['item']} x{c['quantity']} @ ₹{c['price']:.2f}")

# --- Simulate the sequence as given in the assignment ---

print("\n--- Simulating Order Sequence ---\n")

add_to_cart("Paneer Tikka", 2)          # Add Paneer Tikka x2
print_cart("After adding Paneer Tikka x2")

add_to_cart("Gulab Jamun", 1)           # Add Gulab Jamun x1
print_cart("After adding Gulab Jamun x1")

add_to_cart("Paneer Tikka", 1)          # Add Paneer Tikka x1 again → qty becomes 3
print_cart("After adding Paneer Tikka x1 again")

add_to_cart("Mystery Burger", 1)        # Does not exist in menu
print_cart("After trying Mystery Burger")

add_to_cart("Chicken Wings", 1)         # Exists but unavailable
print_cart("After trying Chicken Wings")

remove_from_cart("Gulab Jamun")         # Remove Gulab Jamun
print_cart("After removing Gulab Jamun")

# --- Print Final Order Summary ---
print("\n  ========== Order Summary ==========")
subtotal = 0
for c in cart:
    line_total = c["quantity"] * c["price"]   # price for this item line
    subtotal += line_total
    print(f"  {c['item']:<20} x{c['quantity']}   ₹{line_total:.2f}")

gst          = round(subtotal * 0.05, 2)       # 5% GST
total_payable = round(subtotal + gst, 2)

print("  " + "-" * 36)
print(f"  {'Subtotal:':<28} ₹{subtotal:.2f}")
print(f"  {'GST (5%):':<28} ₹{gst:.2f}")
print(f"  {'Total Payable:':<28} ₹{total_payable:.2f}")
print("  " + "=" * 36)


# TASK 3 - Inventory Tracker with Deep Copy (6 marks)
print("\n" + "=" * 50)
print("     TASK 3 - Inventory Tracker")
print("=" * 50)

# --- Step 1: Deep copy inventory before making any changes ---
# Deep copy means a completely independent copy - changes to one
# will NOT affect the other (unlike a shallow/normal copy)
inventory_backup = copy.deepcopy(inventory)

# Demonstrate deep copy works: manually change one value in inventory
inventory["Paneer Tikka"]["stock"] = 999
print(f"\n  After manually setting Paneer Tikka stock to 999:")
print(f"    inventory['Paneer Tikka']['stock']        = {inventory['Paneer Tikka']['stock']}")
print(f"    inventory_backup['Paneer Tikka']['stock'] = {inventory_backup['Paneer Tikka']['stock']}")
print("  ✅ Backup is unaffected — deep copy works!")

# Restore inventory to its original state using the backup
inventory["Paneer Tikka"]["stock"] = inventory_backup["Paneer Tikka"]["stock"]
print(f"  ✅ Inventory restored. Stock back to: {inventory['Paneer Tikka']['stock']}")

# --- Step 2: Deduct cart quantities from inventory ---
print("\n  --- Deducting Cart Items from Inventory ---")

for cart_item in cart:
    item_name = cart_item["item"]
    qty_needed = cart_item["quantity"]

    if item_name in inventory:
        available_stock = inventory[item_name]["stock"]

        if available_stock >= qty_needed:
            # Enough stock - deduct normally
            inventory[item_name]["stock"] -= qty_needed
            print(f"  ✅ {item_name}: deducted {qty_needed}, remaining = {inventory[item_name]['stock']}")
        else:
            # Not enough stock - deduct only what's available, don't go below 0
            print(f"  ⚠️  {item_name}: only {available_stock} in stock (needed {qty_needed}). Deducting {available_stock}.")
            inventory[item_name]["stock"] = 0

# --- Step 3: Print Reorder Alerts ---
print("\n  --- Reorder Alerts ---")
for item_name, details in inventory.items():
    if details["stock"] <= details["reorder_level"]:
        print(f"  ⚠️  Reorder Alert: {item_name} — Only {details['stock']} unit(s) left (reorder level: {details['reorder_level']})")

# --- Step 4: Print both inventory and backup to confirm they differ ---
print("\n  --- Inventory vs Backup (Paneer Tikka) ---")
print(f"  inventory['Paneer Tikka']['stock']        = {inventory['Paneer Tikka']['stock']}")
print(f"  inventory_backup['Paneer Tikka']['stock'] = {inventory_backup['Paneer Tikka']['stock']}")
print("  ✅ They differ — deep copy protected the original!")


# TASK 4 - Daily Sales Log Analysis (6 marks)

print("\n" + "=" * 50)
print("    TASK 4 - Daily Sales Log Analysis")
print("=" * 50)

# --- Step 1: Print total revenue per day ---
print("\n  --- Revenue Per Day ---")
revenue_per_day = {}   # store date → total revenue

for date, orders in sales_log.items():
    daily_total = sum(order["total"] for order in orders)   # sum all order totals for the day
    revenue_per_day[date] = daily_total
    print(f"  {date} : ₹{daily_total:.2f}")

# --- Step 2: Best-selling day ---
best_day = max(revenue_per_day, key=lambda d: revenue_per_day[d])
print(f"\n  Best-selling day: {best_day} (₹{revenue_per_day[best_day]:.2f})")

# --- Step 3: Most ordered item ---
# Count how many individual orders each item appears in
item_order_count = {}

for date, orders in sales_log.items():
    for order in orders:
        for item in order["items"]:
            # If item already in dict, add 1; otherwise start at 1
            item_order_count[item] = item_order_count.get(item, 0) + 1

most_ordered = max(item_order_count, key=lambda x: item_order_count[x])
print(f"  Most ordered item: {most_ordered} (appears in {item_order_count[most_ordered]} orders)")

# --- Step 4: Add new day to sales_log and reprint stats ---
sales_log["2025-01-05"] = [
    {"order_id": 11, "items": ["Butter Chicken", "Gulab Jamun", "Garlic Naan"], "total": 450.0},
    {"order_id": 12, "items": ["Paneer Tikka", "Rasgulla"],                     "total": 260.0},
]

print("\n  --- Updated Revenue Per Day (after adding 2025-01-05) ---")
revenue_per_day = {}   # recalculate with new data

for date, orders in sales_log.items():
    daily_total = sum(order["total"] for order in orders)
    revenue_per_day[date] = daily_total
    print(f"  {date} : ₹{daily_total:.2f}")

best_day = max(revenue_per_day, key=lambda d: revenue_per_day[d])
print(f"\n  Updated Best-selling day: {best_day} (₹{revenue_per_day[best_day]:.2f})")

# --- Step 5: Print numbered list of ALL orders using enumerate ---
print("\n  --- All Orders (Numbered) ---")
order_number = 1   # manual counter since we loop over nested structure

for date, orders in sales_log.items():
    for order in orders:
        items_str = ", ".join(order["items"])   # join list into readable string
        print(f"  {order_number}. [{date}] Order #{order['order_id']} — ₹{order['total']:.2f} — Items: {items_str}")
        order_number += 1

print("\n" + "=" * 50)
print("   ✅ All 4 Tasks of Part 2 Completed!")
print("=" * 50)