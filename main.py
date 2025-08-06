from products import Product
from store import Store


def start(store: Store) -> None:
    """
    Interactive menu for store operations:
    1. List all products in store
    2. Show total amount in store
    3. Make an order
    4. Quit
    """
    while True:
        print("\nStore Menu:")
        print("1. List all products in store")
        print("2. Show total amount in store")
        print("3. Make an order")
        print("4. Quit")
        choice = input("Please choose a number(1-4): ").strip()
        if choice == '1':
            products = store.get_all_products()
            if not products:
                print("No active products available.")
            else:
                print("\nProducts:")
                for idx, prod in enumerate(products, start=1):
                    print(f"{idx}. {prod.name} - Price: {prod.price}, \
                    Quantity: {prod.get_quantity()}")
        elif choice == '2':
            total_qty = store.get_total_quantity()
            print(f"\nTotal quantity in store: {total_qty}")
        elif choice == '3':
            products = store.get_all_products()
            if not products:
                print("No active products to order.")
                continue
            print("\nSelect products to order (format: index:quantity, e.g. 1:2,3:5)")
            for idx, prod in enumerate(products, start=1):
                print(f"{idx}. {prod.name} (Available: {prod.get_quantity()})")
            print("When you want to finish order, enter empty text.")

            try:
                items = []
                idx = int(input("Which product # do you want?"))
                qty = int(input("What amount do you want?"))
                if idx < 1 or idx > len(products):
                    raise IndexError("Product index out of range.")
                if qty < 0:
                    raise Exception("Enter a positive value for quantity")
                items.append((products[idx-1], qty))
                cost = store.order(items)
                print(f"Order cost:$ {cost}")
            except Exception as e:
                print(f"Error processing order: {e}")
        elif choice == '4':
            print("Exiting store. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":

    # Initialize store with example products
    product_list = [
        Product("MacBook Air M2", price=1450, quantity=100),
        Product("Bose QuietComfort Earbuds", price=250, quantity=500),
        Product("Google Pixel 7", price=500, quantity=250),
    ]
    best_buy = Store(product_list)
    start(best_buy)
