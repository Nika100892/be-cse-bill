#My first bill program
item_one = input("Item 1: ")
quantity_item1 = int(input("Quantity: "))
price_item1 = float(input("Price: "))

item_two = input("Item 2: ")
quantity_item2 = int(input("Quantity: "))
price_item2 = float(input("Price: "))

total_item1 = quantity_item1 * price_item1
total_item2 = quantity_item2 * price_item2

grand_total = total_item1 + total_item2

print("------ BILL ------")
print(f"Item 1 : {item_one}")
print(f"Item 1 Total: Rs. {total_item1}")

print(f"Item 2 : {item_two}")
print(f"Item 2 Total: Rs. {total_item2}")

print(f"Grand Total: Rs. {grand_total}")


