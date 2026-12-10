import products
import store
from products import InactiveProductError


def print_menu() -> None:
    """Print the shop menu options."""
    print("\n   Shop Menu")
    print("   ----------")
    print("1. List all products in store")
    print("2. Show total amount in store")
    print("3. Make an order")
    print("4. Quit")


def print_products(product_list) -> None:
    """Print a numbered list of products."""
    print("------")
    for index, product in enumerate(product_list, start=1):
        print(f"{index}. ", end="")
        product.show()
    print("------")


def list_products(store_obj) -> None:
    """Print all active products of the store."""
    print_products(store_obj.get_all_products())


def show_total(store_obj) -> None:
    """Print the total quantity of all items in the store."""
    total = store_obj.get_total_quantity()
    print(f"Total of {total} items in store")


def ask_shopping_list(active_products) -> list:
    """Ask for (product, amount) pairs until the user enters empty text."""
    shopping_list = []
    while True:
        prod_choice = input("Which product # do you want? ").strip()
        if not prod_choice:
            break

        amount_choice = input("What amount do you want? ").strip()
        if not amount_choice:
            break

        try:
            prod_index = int(prod_choice) - 1
            amount = int(amount_choice)
        except ValueError:
            print("Error adding product! Please enter valid numbers.")
            continue

        if not 0 <= prod_index < len(active_products):
            print("Error adding product! Invalid product number.")
            continue

        shopping_list.append((active_products[prod_index], amount))
        print("Product added to list!")
    return shopping_list


def make_order(store_obj) -> None:
    """Collect a shopping list from the user and place the order.

    Prints the total price on success or the error message if the
    order fails.
    """
    active_products = store_obj.get_all_products()
    if not active_products:
        print("No active products available in store.")
        return

    print_products(active_products)
    print("When you want to finish order, enter empty text.")

    shopping_list = ask_shopping_list(active_products)
    if not shopping_list:
        return

    try:
        total_cost = store_obj.order(shopping_list)
    except (InactiveProductError, ValueError) as error:
        print(f"Error while making order! {error}")
        return

    print("********")
    print(f"Order made! Total payment: ${total_cost}")


def start(store_obj) -> None:
    """Run the shop menu until the user quits."""
    actions = {"1": list_products, "2": show_total, "3": make_order}
    while True:
        print_menu()
        choice = input("Please choose a number: ").strip()

        if choice == "4":
            print("Goodbye!")
            break

        action = actions.get(choice)
        if action:
            action(store_obj)
        else:
            print("Error with your choice! Try again.")


def main():
    """Set up the initial stock and start the shop menu."""
    product_list = [
        products.Product("MacBook Air M2", price=1450, quantity=100),
        products.Product("Bose QuietComfort Earbuds", price=250, quantity=500),
        products.Product("Google Pixel 7", price=500, quantity=250),
    ]
    best_buy = store.Store(product_list)
    start(best_buy)


if __name__ == "__main__":
    main()
