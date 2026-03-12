from read import read_File
from operation import add_Stock, sales



def display_products():
    products = read_File()
    print("=" * 90)
    print(f"{'Product':<22} | {'Brand':<15} | {'Qty':<6} | {'Cost Price':<13} | {'Country':<15}")
    print("=" * 90)
    for p in products:
        name, brand, qty, cost_price, country = p 
        print(f"{name:<22} | {brand:<15} | {qty:<6} | Rs.{float(cost_price):<10.2f} | {country:<15}")
    print("=" * 90)

def main():
    print("     Welcome to WeCare Beauty & Skincare Shop")
    print(" Choose any one option:")
    print(" 1.  Available Products")
    print(" 2.  Add Stock")
    print(" 3.  Sale")
    print(" 4.  Exit")

    while True:
        try:
            user_input = input("Enter any option: ").strip()
            if user_input == "1":
                display_products()
            elif user_input == "2":
                add_Stock()
            elif user_input == "3":
                sales()
            elif user_input == "4":
                print("Thank you for visiting!")
                exit()
            else:
                print("Please choose a valid option (1-4).")
        except ValueError:
            print("Invalid input. Please enter valid number.")

if __name__ == "__main__":
    main()
