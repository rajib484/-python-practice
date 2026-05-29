# Python Functions Practice
# Student: Rajib | Engineering Management, Slovenia
# Topic: Restaurant Billing System

def calculate_bill(price, quantity):
    return price * quantity

def add_vat(total):
    return total * 1.15

def apply_discount(total, discount=0):
    return total - (total * discount / 100)

def order_summary(item, price, quantity, discount=0):
    subtotal = calculate_bill(price, quantity)
    with_vat = add_vat(subtotal)
    final    = apply_discount(with_vat, discount)
    return subtotal, with_vat, final

# Test
sub, vat, final = order_summary("Biryani", 180, 2, discount=10)
print(f"Subtotal : {sub} BDT")
print(f"With VAT : {round(vat, 2)} BDT")
print(f"Final    : {round(final, 2)} BDT")
