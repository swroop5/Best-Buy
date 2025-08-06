class Product:
    """
    A class representing a product with a name, price, quantity, and active status.
    """
    def __init__(self, name, price, quantity):
        # Validate inputs
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Name must be a non-empty string.")
        if price < 0:
            raise ValueError("Price cannot be negative.")
        if quantity < 0:
            raise ValueError("Quantity cannot be negative.")

        self.name = name
        self.price = price
        self.quantity = quantity
        self.active = True

    def get_quantity(self):
        """Return the current quantity of the product."""
        return self.quantity

    def set_quantity(self, quantity):
        """
        Set the product quantity. If quantity drops to 0, deactivate the product.
        Raises ValueError for negative quantities.
        """
        if quantity < 0:
            raise ValueError("Quantity cannot be negative.")
        self.quantity = quantity
        if self.quantity == 0:
            self.deactivate()

    def is_active(self):
        """Return True if the product is active, False otherwise."""
        return self.active

    def activate(self):
        """Activate the product."""
        self.active = True

    def deactivate(self):
        """Deactivate the product."""
        self.active = False

    def show(self):
        """Print a string representation of the product."""
        print(f"{self.name}, Price: {self.price}, Quantity: {self.quantity}")

    def buy(self, quantity):
        """
        Purchase a given quantity of the product.
        Returns the total price. Updates the product's quantity.
        Raises ValueError if product is inactive, quantity is invalid, or insufficient stock.
        """

        if not self.active:
            raise ValueError("Cannot buy: product is inactive.")
        if quantity <= 0:
            raise ValueError("Purchase quantity must be positive.")
        if quantity > self.quantity:
            raise ValueError("Insufficient quantity in stock.")

        total_price = self.price * quantity
        # Update quantity and potentially deactivate
        self.set_quantity(self.quantity - quantity)
        return total_price
