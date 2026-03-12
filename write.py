'''
    Writes the updated list of products to the 'products.txt' file.

    Args:
        product_list (list of list): A list containing product records,
            where each product is a list with the following string elements:
            [product_name, brand, quantity, cost_price, country]
    
    Returns:
        None
    '''


def write_File(product_list):
    with open('products.txt', 'w') as file:# open the file in write mode
        for p in product_list:
            line = ', '.join(p)
            file.write(line + '\n')
'''
    Generates a sales invoice for the customer and writes it to a uniquely named text file.

    Args:
        customer_name (str): The name of the customer.
        bought_items (list of dict): A list where each dictionary represents a purchased item.
            Each dictionary may contain:
                - 'product_name': str
                - 'brand': str
                - 'quantity_bought': int
                - 'free_items': int (optional, default 0)
                - 'total_price': float
        total_amount (float): The total price payable by the customer (excluding free items).

    Returns:
        None
    '''

def generate_invoice(customer_name, bought_items, total_amount):
    import datetime
    date = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"invoice_{customer_name.replace(' ', '_')}_{date}.txt"
    
    with open(filename, "w") as file:
        file.write("****************** Wellcome WeCare Beauty Shop **********************\n\n")
        file.write(f"Customer Name:{customer_name}")# 
        file.write(f"                    Date: {datetime.datetime.now().strftime('%d-%m-%Y %H:%M:%S')}  \n\n")
        file.write("=====================================================================\n")
        
        file.write(f"| {'Product':<19}  | {'Brand':<15} | {'Qty+Free':<10} | {'Price':<10} |\n")
        file.write("=====================================================================\n")

        for item in bought_items:
            product_name = item.get('product_name', 'N/A')
            brand = item.get('brand', 'N/A')
            quantity = item.get('quantity_bought') or item.get('quantity_added', 0)
            free = item.get('free_items', 0)
            total_quantity = int(quantity) + int(free)
            price = item.get('total_price', 0.0)
            file.write(f"| {product_name:<20} | {brand:<15} | {total_quantity:<10} | {price:<10.2f} | \n")

        file.write("---------------------------------------------------------------------\n")
        file.write(f"                               Total Amount Payable: Rs.{total_amount:.2f}\n")
        file.write(f"                               Your vat amount: Rs.{(total_amount*13)/100:.2f}\n")
        
        file.write("---------------------------------------------------------------------\n\n")
        file.write("         Thank you for shopping with us!\n\n")

        file.write("NOTE: If you buy every 3 product then you got 1 free\n")
        

    print(f"Invoice generated: {filename}")# 
