"""1. Momo bill (variables and if) 
A customer orders 4 plates of momo at Rs 180 each. If the subtotal
is Rs 700 or more, give a 10% discount, then add 13% VAT. Print
the final bill with 2 decimals. """

orders = int(input())
price = float(180)
subtotal = orders * price
if subtotal >= 700:
    discount = round(subtotal * 0.10,2)
else:
    discount = 0
print("Subtotal: ", subtotal)
print("Discount :", discount)
print("Total Bill: ", subtotal - discount)
