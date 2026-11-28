item_one = input("Item 1: ")
quantity_item1 = int(input("Quantity: "))
price_item1 = float(input("Price: "))

item_two = input("Item 2: ")
quantity_item2 = int(input("Quantity: "))
price_item2 = float(input("Price: "))

item_three = input("Item 3: ")
quantity_item3 = int(input("Quantity: "))
price_item3 = float(input("Price: "))

total_item1 = quantity_item1 * price_item1
total_item2 = quantity_item2 * price_item2
total_item3 = quantity_item3 * price_item3

grand_total = total_item1 + total_item2 + total_item3

if grand_total >= 1000:
    discount = grand_total * 10 / 100
    print("Discount applied 10%")
else:
    discount = 0
    print("No discount - Bill is below Rs.1000")

amount_after_discount = grand_total - discount
gst = amount_after_discount * 18 /100
final_total = amount_after_discount + gst

print("------ BILL ------")
print(f"Item 1: {item_one} - Rs. {total_item1}")
print(f"Item 2: {item_two} - Rs. {total_item2}")
print(f"Item 3: {item_three} - Rs. {total_item3}")
print(f"Grand Total: Rs. {grand_total}")
print(f"Discount: Rs. {round(discount,2)}")
print(f"GST: Rs. {round(gst,2)}")
print(f"Final Total: Rs. {round(final_total,2)}")

if final_total >= 2000:
    print("Big bill - thank you for shopping with us.")
else:
    print("Thank you for shopping with us.")

