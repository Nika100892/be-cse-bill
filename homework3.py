number_of_items = int(input("How many items? "))
grand_total = 0
for i in range(1, number_of_items + 1):
 item = input(f"Item {i}: ")
 quantity = int(input("Quantity: "))
 price = float(input("Price: "))
 item_total = quantity * price
 grand_total = grand_total + item_total
 print(f"{item} - Rs. {round(item_total, 2)}")
if grand_total >= 1000:
 discount = grand_total * 10 / 100
 print("Discount applied 10%")
else:
 discount = 0
 print("No discount - Bill is below Rs.1000")
amount_after_discount = grand_total - discount
gst = amount_after_discount * 18 / 100
final_total = amount_after_discount + gst
print("------ BILL ------")
print(f"Items on this bill: {number_of_items}")
print(f"Grand Total: Rs. {round(grand_total, 2)}")
print(f"Discount: Rs. {round(discount, 2)}")
print(f"GST: Rs. {round(gst, 2)}")
print(f"Final Total: Rs. {round(final_total, 2)}")
if final_total >= 2000:
 print("Big bill - thank you for shopping with us.")