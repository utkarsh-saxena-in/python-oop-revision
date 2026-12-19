
class Product:
    def __init__(self, product_id, name, price, quantity):
        if not name.strip():
            raise ValueError("Product name cannot be empty.")

        if price < 0 or quantity < 0:
            raise ValueError("Price and quantity cannot be negative.")

        self.product_id = product_id
        self.name = name
        self.price = price
        self.quantity = quantity

    def display_product(self):
        print("\nID:", self.product_id)
        print("Name:", self.name)
        print("Price: ₹", self.price)
        print("Quantity:", self.quantity)
        print("Value: ₹", self.calculate_value())

    def calculate_value(self):
        return self.price * self.quantity

    def update_quantity(self, quantity):
        if quantity < 0:
            print("Quantity cannot be negative.")
            return False

        self.quantity = quantity
        return True


class Inventory:
    def __init__(self):
        self.products = {}

    def add_product(self, product):
        if product.product_id in self.products:
            print("Product ID already exists!")
            return

        self.products[product.product_id] = product
        print("Product added successfully!")

    def remove_product(self, product_id):
        if product_id in self.products:
            del self.products[product_id]
            print("Product removed successfully!")
        else:
            print("Product not found!")

    def search_product(self, product_id):
        product = self.products.get(product_id)

        if product:
            product.display_product()
            return product

        print("Product not found!")
        return None

    def update_quantity(self, product_id, quantity):
        product = self.products.get(product_id)

        if product is None:
            print("Product not found!")
            return

        if product.update_quantity(quantity):
            print("Quantity updated successfully!")

    def display_inventory(self):
        if not self.products:
            print("Inventory is empty.")
            return

        print("\n========== INVENTORY ==========")

        for product in self.products.values():
            product.display_product()

        print(
            "\nTotal Inventory Value: ₹",
            self.calculate_inventory_value()
        )

    def calculate_inventory_value(self):
        total = 0

        for product in self.products.values():
            total += product.calculate_value()

        return total


# Main program
inventory = Inventory()

p1 = Product("P101", "Laptop", 50000, 5)
p2 = Product("P102", "Mouse", 1000, 10)
p3 = Product("P103", "Keyboard", 2000, 8)

inventory.add_product(p1)
inventory.add_product(p2)
inventory.add_product(p3)

inventory.display_inventory()

print("\nSearching for P101:")
inventory.search_product("P101")

print("\nUpdating Mouse quantity:")
inventory.update_quantity("P102", 15)

print("\nRemoving Keyboard:")
inventory.remove_product("P103")

inventory.display_inventory()
