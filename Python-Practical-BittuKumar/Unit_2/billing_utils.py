# Name: Bittu Kumar
# ERP: Ru=25-10411
# Unit: 2
# Question Number: 2.1 - Helper module

def calculate_bill(cart, inventory):
    subtotal = 0
    for code, quantity in cart:
        subtotal += inventory[code]["price"] * quantity

    if subtotal >= 5000:
        discount_rate = 0.15
    elif subtotal >= 2000:
        discount_rate = 0.10
    elif subtotal >= 1000:
        discount_rate = 0.05
    else:
        discount_rate = 0

    discount = subtotal * discount_rate
    taxable_amount = subtotal - discount
    gst = taxable_amount * 0.05
    return subtotal, discount, gst, taxable_amount + gst
