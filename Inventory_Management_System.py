class Product:
    def __init__(self, product_id, name, price, quantity):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.quantity = quantity
    def display(self):
        print(self.product_id, self.name,
              self.price, self.quantity)
class Inventory:
    def __init__(self):
        self.products = {}
    def add_product(self, product):
        if product.product_id in self.products:
            print("Product already exists!")
            return
            return
        self.products[product_id].quantity += quantity
        product = self.products.get(product_id)
            product.display()
        for product in self.products.values():
            product.display()
    def total_value(self):
        total = sum(
            p.price * p.quantity
            for p in self.products.values()
        )
        print("Total Inventory Value:", total)
inventory = Inventory()
while True:
    print("5. Total Inventory Value")
    if choice == "1":
        quantity = int(input("Quantity: "))
        if price < 0 or quantity < 0:
            print("Invalid values!")
        else:
            inventory.add_product(
            )
    elif choice == "2":
        pid = input("Product ID: ")
        quantity = int(input("Stock change (+/-): "))
        inventory.update_stock(pid, quantity)
    elif choice == "3":
        inventory.search_product(input("Product ID: "))
    elif choice == "4":
        inventory.display_inventory()
    elif choice == "5":
        inventory.total_value()
    elif choice == "6":
        break
