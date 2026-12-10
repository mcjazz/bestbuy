import products


class Store:
    def __init__(self, product_list: list[products.Product]):
        self.products = product_list

    def add_product(self, product: products.Product):
        self.products.append(product)

    def remove_product(self, product: products.Product):
        if product in self.products:
            self.products.remove(product)

    def get_total_quantity(self) -> int:
        return sum(product.get_quantity() for product in self.products)

    def get_all_products(self) -> list[products.Product]:
        return [product for product in self.products if product.is_active()]

    def order(self, shopping_list: list[tuple[products.Product, int]]) -> float:
        total_price = 0.0
        for product, quantity in shopping_list:
            if product not in self.products:
                raise ValueError("This product is not available in this store.")
            total_price += product.buy(quantity)
        return total_price
