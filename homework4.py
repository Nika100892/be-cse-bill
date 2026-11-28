number_of_items = int(input("How many Items? "))

item_names = []
item_totals = []
grant_total = 0

for i in range(1,number_of_items+1):
    item = input(f"Item {i}: ")
    quantity = int(input("Quantity: "))
    price = int(input("Price: "))
    item_total = quantity * price
    grant_total = grant_total + item_total
    item_names.append(item)
    item_totals.append(item_total)
    print(f"{item} - Rs. {round(item_total,2)}")

if grant_total >= 1000:
    discount = grant_total * 10 / 100
    print(f"Discount applied 10%")
else:
    discount = 0
    print("No discount -  Bill is below Rs.1000")

amount_after_discount = grant_total - discount
gst = amount_after_discount * 18 / 100
final_total = amount_after_discount + gst

print("------ BILL ------")

for i in range(len(item_names)):
    print(f"{item_names[i]} - Rs. {round(item_totals[i],2)}")
    
print(f"Items on this bill: {len(item_names)}")
print(f"Grant_total: Rs. {round(grant_total,2)}")
print(f"Discount: Rs. {round(discount,2)}")
print(f"Gst: Rs. {round(gst,2)}")
print(f"Final Total: Rs. {round(final_total,2)}")

if final_total >= 2000:
    print("Big bill - thank you for shopping with us.")
else:
    print("Thank you for shopping with us.")

print(f"Most expensive item total: Rs. {max(item_totals)}")
