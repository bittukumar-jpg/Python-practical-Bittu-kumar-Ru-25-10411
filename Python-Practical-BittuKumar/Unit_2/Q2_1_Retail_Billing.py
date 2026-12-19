# Name: Bittu Kumar
# ERP: Ru=25-10411
# Unit: 2
# Question Number: 2.1
# Modular Retail Inventory & Billing System

from datetime import datetime
import math
from billing_utils import calculate_bill

inventory = {
    "P101": {"name": "Notebook", "price": 60.0, "stock": 30, "category": "Stationery"},
    "P102": {"name": "Pen Pack", "price": 40.0, "stock": 40, "category": "Stationery"},
    "P103": {"name": "USB Drive", "price": 450.0, "stock": 15, "category": "Electronics"},
    "P104": {"name": "Headphones", "price": 1200.0, "stock": 10, "category": "Electronics"},
    "P105": {"name": "Water Bottle", "price": 250.0, "stock": 20, "category": "Lifestyle"}
}
promotional_categories = {"Electronics", "Lifestyle"}

print("--- STORE INVENTORY ---")
for code, item in inventory.items():
    print(code, item["name"], f"₹{item['price']:.2f}", "Stock:", item["stock"])

cart = []
while True:
    code = input("\nEnter product code (or DONE to finish): ").upper()
    if code == "DONE":
        break
    if code not in inventory:
        print("Invalid product code.")
        continue

    quantity = int(input("Enter quantity: "))
    if quantity <= 0:
        print("Quantity must be positive.")
        continue
    if quantity > inventory[code]["stock"]:
        print("Not enough stock.")
        continue

    cart.append((code, quantity))
    inventory[code]["stock"] -= quantity

if not cart:
    print("Cart is empty.")
else:
    categories = {inventory[code]["category"] for code, qty in cart}
    promo_categories = categories.intersection(promotional_categories)
    subtotal, discount, gst, total = calculate_bill(cart, inventory)

    print("\n========== INVOICE ==========")
    print("Date:", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
    for code, quantity in cart:
        item = inventory[code]
        print(f"{item['name']} x {quantity} = ₹{item['price'] * quantity:.2f}")
    print("Unique categories:", categories)
    print("Promotional categories matched:", promo_categories)
    print(f"Subtotal: ₹{subtotal:.2f}")
    print(f"Discount: -₹{discount:.2f}")
    print(f"GST (5%): ₹{gst:.2f}")
    print(f"Grand total: ₹{total:.2f}")
    print("Rounded payable amount:", math.ceil(total))
