class InactiveProductError(Exception):
    """The product is not active and cannot be purchased."""


class Product:
    """A product in the store with a name, price and stock quantity."""

    def __init__(self, name: str, price: float, quantity: int):
        if not name or not name.strip():
            raise ValueError("The name cannot be left blank.")
        if price < 0:
            raise ValueError("The price cannot be negative.")
        if quantity < 0:
            raise ValueError("The quantity must not be negative.")

        self.name = name
        self.price = price
        self.quantity = quantity
        self.active = quantity > 0

    def get_quantity(self) -> int:
        """Return the current stock quantity."""
        return self.quantity

    def set_quantity(self, quantity: int):
        """Set the stock quantity and deactivate the product if it reaches 0."""
        if quantity < 0:
            raise ValueError("The quantity must not be negative.")
        self.quantity = quantity
        if self.quantity == 0:
            self.deactivate()

    def is_active(self) -> bool:
        """Return True if the product can be purchased."""
        return self.active

    def activate(self):
        """Mark the product as active."""
        self.active = True

    def deactivate(self):
        """Mark the product as inactive."""
        self.active = False

    def show(self):
        """Print name, price and quantity of the product."""
        print(f"{self.name}, Price: {self.price}, Quantity: {self.quantity}")

    def check_purchase(self, quantity: int) -> None:
        """Raise an error if the quantity cannot be bought right now.

        Raises InactiveProductError if the product is inactive and
        ValueError if the quantity is invalid or exceeds the stock.
        """
        if not self.active:
            raise InactiveProductError(
                "The product is not active and cannot be purchased."
            )
        if quantity <= 0:
            raise ValueError("The purchase quantity must be greater than 0.")
        if quantity > self.quantity:
            raise ValueError("There isn't enough stock on hand.")

    def buy(self, quantity: int) -> float:
        """Buy the given quantity and return the total price."""
        self.check_purchase(quantity)
        total_price = float(quantity * self.price)
        self.set_quantity(self.quantity - quantity)
        return total_price
