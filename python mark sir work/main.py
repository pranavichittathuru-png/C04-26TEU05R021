"""Product Inventory - command-line application."""
from inventory import (
    load_products, add_product, update_stock,
    get_low_stock, sort_by_price, save_products
)

DATA_FILE = "products.txt"
LOW_STOCK_LIMIT = 5

def display_products(products, heading="PRODUCT LIST"):
    print(f"\n=== {heading} ===")
    if not products:
        print("No products found.")
        return
    print(f"{'ID':<10}{'Product':<24}{'Stock':>8}{'Price (Rs.)':>14}")
    print("-" * 56)
    for p in products:
        print(f"{p['product_id']:<10}{p['name']:<24}{p['quantity']:>8}{p['price']:>14.2f}")
    print("-" * 56)
    print(f"Products shown: {len(products)}")

def read_nonempty(prompt):
    value = input(prompt).strip()
    if not value:
        raise ValueError("This field cannot be empty.")
    return value

def main():
    try:
        products = load_products(DATA_FILE)
    except (FileNotFoundError, ValueError) as error:
        print(f"Could not load inventory: {error}")
        return

    while True:
        print("\n===== PRODUCT INVENTORY =====")
        print("1. Add product")
        print("2. Update stock")
        print("3. Show low-stock products (below 5)")
        print("4. Sort products by price (low to high)")
        print("5. Show all products")
        print("0. Exit")
        choice = input("Enter choice: ").strip()

        try:
            if choice == "1":
                product_id = read_nonempty("Product ID: ")
                name = read_nonempty("Product name: ")
                quantity = int(input("Opening stock (0 or more): ").strip())
                price = float(input("Price in rupees: ").strip())
                add_product(products, product_id, name, quantity, price)
                save_products(DATA_FILE, products)
                print("Product added successfully.")
                if quantity < LOW_STOCK_LIMIT:
                    print(f"LOW STOCK ALERT: {name} has only {quantity} unit(s).")
            elif choice == "2":
                product_id = read_nonempty("Product ID to update: ")
                quantity = int(input("New stock quantity (0 or more): ").strip())
                updated = update_stock(products, product_id, quantity)
                save_products(DATA_FILE, products)
                print(f"Stock updated: {updated['name']} = {updated['quantity']}")
                if updated["quantity"] < LOW_STOCK_LIMIT:
                    print(f"LOW STOCK ALERT: {updated['name']} has only {updated['quantity']} unit(s).")
            elif choice == "3":
                display_products(get_low_stock(products, LOW_STOCK_LIMIT), "LOW STOCK (BELOW 5)")
            elif choice == "4":
                display_products(sort_by_price(products), "PRODUCTS SORTED BY PRICE")
            elif choice == "5":
                display_products(products, "ALL PRODUCTS")
            elif choice == "0":
                print("Thank you. Inventory program closed.")
                break
            else:
                print("Invalid menu choice. Enter a number from 0 to 5.")
        except ValueError as error:
            print(f"Invalid input: {error}")
        except FileNotFoundError as error:
            print(f"File error: {error}")

if __name__ == "__main__":
    main()