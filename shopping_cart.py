
class Product:

    def __init__(self, product_id, name, price, stock):

        if price < 0 or stock < 0:
            raise ValueError("Price and stock cannot be negative.")

        self.product_id = product_id
        self.name = name
        self.price = price
        self.stock = stock

    def display_product(self):
        print(
            f"{self.product_id} | {self.name} | "
            f"₹{self.price} | Stock: {self.stock}"
        )

    def update_stock(self, quantity):

        if self.stock + quantity < 0:
            print("Insufficient stock!")
            return False

        self.stock += quantity
        return True


class ShoppingCart:

    def __init__(self):
        self.cart_items = {}

    def add_product(self, product, quantity):

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            return

        current_quantity = self.cart_items.get(
            product.product_id, [product, 0]
        )[1]

        if current_quantity + quantity > product.stock:
            print("Not enough stock available!")
            return

        self.cart_items[product.product_id] = [
            product,
            current_quantity + quantity
        ]

        print(product.name, "added to cart!")

    def remove_product(self, product_id):

        if product_id in self.cart_items:
            del self.cart_items[product_id]
            print("Product removed successfully!")
        else:
            print("Product not found in cart.")

    def calculate_total(self):

        total = 0

        for product, quantity in self.cart_items.values():
            total += product.price * quantity

        return total

    def display_cart(self):

        if not self.cart_items:
            print("Your cart is empty.")
            return

        print("\n========== SHOPPING CART ==========")

        for product, quantity in self.cart_items.values():

            subtotal = product.price * quantity

            print(
                f"{product.name} x {quantity} = ₹{subtotal}"
            )

        print("Total Amount: ₹", self.calculate_total())

    def checkout(self):

        if not self.cart_items:
            print("Cannot checkout an empty cart.")
            return

        # Check stock before completing checkout
        for product, quantity in self.cart_items.values():

            if product.stock < quantity:
                print("Checkout failed: Insufficient stock.")
                return

        # Reduce stock
        for product, quantity in self.cart_items.values():
            product.update_stock(-quantity)

        print("\nCheckout Successful!")
        print("Amount Paid: ₹", self.calculate_total())

        self.cart_items.clear()


# MAIN PROGRAM

laptop = Product("P101", "Laptop", 50000, 5)
mouse = Product("P102", "Mouse", 1000, 10)

cart = ShoppingCart()

cart.add_product(laptop, 1)
cart.add_product(mouse, 2)

cart.display_cart()

cart.checkout()

print("\n========== REMAINING STOCK ==========")

laptop.display_product()
mouse.display_product()