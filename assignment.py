print("GROCERY BILLING SYSTEM\n")

customers = []
total_customers = int(input("Enter number of customers: "))

for i in range(1, total_customers + 1):
    print("\nCustomer", i)

    name = input("What is the customer's name? ")
    items = []
    customer_total = 0
    total_items = int(input("How many items do they have? "))

    for j in range(1, total_items + 1):
        print("\nItem", j)
        item_name = input("What is the item? ")

        if item_name == "":
            print("Invalid item.")
            continue

        item_price = float(input("How much does it cost? "))
        item_quantity = int(input("How many of these are there? "))

        if item_price <= 0:
            print("Invalid price.")
            continue
        elif item_quantity <= 0:
            print("Invalid quantity.")
            continue

        item_subtotal = item_price * item_quantity
        customer_total += item_subtotal

        items.append({
            "name": item_name,
            "price": item_price,
            "quantity": item_quantity,
            "subtotal": item_subtotal
        })

    customers.append({
        "name": name,
        "items": items,
        "total": customer_total
    })

print("==========================")
print("      BILLING REPORT")
print("==========================\n")

grand_total = 0

for customer in customers:
    print("\nCustomer", customer["name" ])
    print("--------------------------")

    for item in customer["items"]:
        print("Item:", item["name"])
        print("Price:", end=" $")
        print(item["price"])
        print("Quantity:", item ["quantity"])
        print("Subtotal:", end=" $")
        print(item["subtotal"])
        print("Customer total:", end=" $")
        print(customer["total"])
        print()

        grand_total += customer["total"]

    print("----------------------")