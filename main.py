
import products
import store


def start(store_obj: store.Store):
    while True:
        print("\n   Shop Menu")
        print("   ----------")
        print("1. List all products in store")
        print("2. Show total amount in store")
        print("3. Make an order")
        print("4. Quit")

        choice = input("Please choose a number: ").strip()

        if choice == "1":
            print("------")
            active_products = store_obj.get_all_products()
            for index, product in enumerate(active_products, start=1):
                print(f"{index}. ", end="")
                product.show()
            print("------")

        elif choice == "2":
            total = store_obj.get_total_quantity()
            print(f"Total of {total} items in store")

        elif choice == "3":
            active_products = store_obj.get_all_products()
            if not active_products:
                print("No active products available in store.")
                continue

            print("------")
            for index, product in enumerate(active_products, start=1):
                print(f"{index}. ", end="")
                product.show()
            print("------")
            print("When you want to finish order, enter empty text.")

            shopping_list = []
            while True:
                prod_choice = input("Which product # do you want? ").strip()
                if prod_choice == "":
                    break

                amount_choice = input("What amount do you want? ").strip()
                if amount_choice == "":
                    break

                try:
                    prod_index = int(prod_choice) - 1
                    amount = int(amount_choice)

                    if prod_index < 0 or prod_index >= len(active_products):
                        print("Error adding product! Invalid product number.")
                        continue

                    selected_product = active_products[prod_index]
                    shopping_list.append((selected_product, amount))
                    print("Product added to list!")

                except ValueError:
                    print("Error adding product! Please enter valid numbers.")

            if shopping_list:
                try:
                    total_cost = store_obj.order(shopping_list)
                    print("********")
                    print(f"Order made! Total payment: ${total_cost}")
                except Exception as error:
                    print(f"Error while making order! {error}")

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Error with your choice! Try again.")


def main():
    # setup initial stock of inventory
    product_list = [
        products.Product("MacBook Air M2", price=1450, quantity=100),
        products.Product("Bose QuietComfort Earbuds", price=250, quantity=500),
        products.Product("Google Pixel 7", price=500, quantity=250),
    ]
    best_buy = store.Store(product_list)
    start(best_buy)


if __name__ == "__main__":
    main()
