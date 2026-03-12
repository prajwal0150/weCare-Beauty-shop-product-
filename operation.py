from write import write_File, generate_invoice
from read import read_File




def add_Stock():
    product = read_File()
    restock_items = []  
    choose = "y"

    while choose == "y":
        name = input("Enter the product name: ").lower().strip()
        qty = input("Quantity: ").strip()
        found = False  

        for i in range(len(product)):
            if name.lower() == product[i][0].lower():
                print("Product Found:", product[i])
                product[i][2] = str(int(product[i][2]) + int(qty))
                print("Updated Quantity:", product[i][2])
                
                # Update the product in restock_items list
                restock_items.append({
                    "product_name": product[i][0],
                    "brand": product[i][1],
                    "quantity_added": qty,
                    "price_each": float(product[i][3]),
                    "total_price": float(product[i][3]) * int(qty)
                })
                found = True
                break

        if not found:
            wish = input("Product not found. Do you want to add new stock? (y/n): ").strip().lower()
            if wish == "y":
                name = input("Enter product name: ").strip()
                qty = input("Enter quantity: ").strip()
                brand = input("Enter brand name: ").strip()
                cost_price = input("Enter cost price: ").strip()
                country = input("Enter country of origin: ").strip()
                
                new_product = [name, brand, qty, cost_price, country]
                # Append the new product to the product list
                product.append(new_product)
                print("After adding product: ")
                print(new_product)
                
                restock_items.append({
                    "product_name": name,
                    "brand": brand,
                    "quantity_added": qty,
                    "price_each": float(cost_price),
                    "total_price": float(cost_price) * int(qty)
                })
                # 
                generate_invoice("ADMIN (Restock)", restock_items, sum(item["total_price"] for item in restock_items))
            else:
                print("No new product added.")
                break
        
        #
        choose = input("Do you want to add another product? (y/n): ").strip().lower()

    write_File(product)

   
    if not found and not restock_items:
        print("Nothing was added or updated, so no invoice will be generated.")




def sales():
    products = read_File()  
    product_data = [] 
    for p in products: 
        product_data.append({ 
            "product_name": p[0],
            "brand": p[1],
            "quantity": int(p[2]),
            "cost_price": float(p[3]),
            "country": p[4]
        })

    customer_name = input("Enter customer name: ")
    bought_items = [] 
    total_amt = 0

    while True:
        print("Available Products:\n")
        print("=" * 90)
        print(f"{'SN.'} | {'Product':<22} | {'Brand':<18} | {'Selling price':<13}  | {'Qty':<6} | {'Country':<7}")
        print("=" * 90)
        for i, product in enumerate(product_data):
            selling_price = product['cost_price'] * 2
            print(f"{i + 1}.  | {product['product_name']:<22} | {product['brand']:<18} |  Rs.{selling_price:10.2f} | {product['quantity']:<6} | {product['country']:<7}")
        print("=" * 90)

        choice = input("Enter product number to buy (or 'q' for quit): ").strip()
        if choice.lower() == 'q':
            break

        try:
            index = int(choice) - 1
            if index < 0 or index >= len(product_data):
                print("Invalid product number.")
                continue

            selected = product_data[index]
            qnty = int(input(f"How many '{selected['product_name']}' to buy? "))
            free_items = qnty // 3
            total_items = qnty + free_items

            if total_items > selected['quantity']:
                print("Not enough stock!")
                continue

            selected['quantity'] -= total_items# update the quantity in product_data
            price_each = selected['cost_price'] * 2
            cost = price_each * qnty
            total_amt += cost

            bought_items.append({
                "product_name": selected['product_name'],
                "brand": selected['brand'],
                "quantity_bought": qnty,
                "free_items": free_items,
                "price_each": price_each,
                "total_price": cost
            })
            print(f"Added {qnty} + {free_items} free '{selected['product_name']}' to cart.")
        except (ValueError, IndexError):
            print("Invalid input. Please try again.")

    updated_list = []
    for prod in product_data:
        updated_list.append([prod['product_name'], prod['brand'], str(prod['quantity']), str(prod['cost_price']), prod['country']])
    write_File(updated_list)

    if bought_items:
        generate_invoice(customer_name, bought_items, total_amt)
        print("Invoice generated successfully.")
    else:
        print("No items were purchased. Invoice not generated.")
