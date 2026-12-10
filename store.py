import products


class Store:
    """A store that holds a list of products and processes orders."""

    def __init__(self, product_list: list[products.Product]):
        self.products = product_list

    def add_product(self, product: products.Product):
        """Add a product to the store."""
        self.products.append(product)

    def remove_product(self, product: products.Product):
        """Remove a product from the store, if present."""
        if product in self.products:
            self.products.remove(product)

    def get_total_quantity(self) -> int:
        """Return the total quantity of all products in the store."""
        return sum(product.get_quantity() for product in self.products)

    def get_all_products(self) -> list[products.Product]:
        """Return all active products in the store."""
        return [product for product in self.products if product.is_active()]

    def order(self, shopping_list: list[tuple[products.Product, int]]) -> float:
        """Buy all (product, quantity) pairs and return the total price.

        The order is all-or-nothing: if any position is invalid, nothing is
        bought. Raises ValueError if a product is not part of this store or
        a quantity is invalid, and InactiveProductError if a product is
        not active.
        """
        requested = {}
        for product, quantity in shopping_list:
            if product not in self.products:
                raise ValueError("This product is not available in this store.")
            product.check_purchase(quantity)
            requested[product] = requested.get(product, 0) + quantity

        for product, quantity in requested.items():
            product.check_purchase(quantity)

        return sum(product.buy(quantity) for product, quantity in requested.items())
