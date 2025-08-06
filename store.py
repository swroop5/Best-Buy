from typing import List, Tuple
from products import Product


class Store:
    """
    A class representing a store of products.
    """
    def __init__(self, products: List[Product]):
        """
        Initialize the store with a list of Product instances.
        """
        self.products = list(products)

    def add_product(self, product: Product) -> None:
        """
        Add a new product to the store.

        Args:
            product (Product): The product to add.
        """
        self.products.append(product)

    def remove_product(self, product: Product) -> None:
        """
        Remove a product from the store.

        Args:
            product (Product): The product to remove.

        Raises:
            ValueError: If the product is not in the store.
        """
        self.products.remove(product)

    def get_total_quantity(self) -> int:
        """
        Get the total quantity of all products in the store.

        Returns:
            int: Sum of quantities of all products.
        """
        return sum(p.get_quantity() for p in self.products)

    def get_all_products(self) -> List[Product]:
        """
        Get all active products in the store.

        Returns:
            List[Product]: List of products where is_active() is True.
        """
        return [p for p in self.products if p.is_active()]

    def order(self, shopping_list: List[Tuple[Product, int]]) -> float:
        """
        Buy a list of products in given quantities.

        Args:
            shopping_list (List[Tuple[Product, int]]):
                A list of (Product, quantity) tuples.

        Returns:
            float: Total price of the order.

        Raises:
            Exception: Propagates exceptions from Product.buy.
        """
        total = 0.0
        for product, qty in shopping_list:
            total += product.buy(qty)
        return total
