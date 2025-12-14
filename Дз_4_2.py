class Product:
    def __init__(self, name, price, available):
        self.name, self.price, self.available = name, price, available

class Cart:
    def __init__(self):
        self.items = []

    def add(self, p):
        if p.available > 0:
            self.items.append(p)
            p.available -= 1
            print(f"{p.name} added.")
        else:
            print(f"{p.name} not available.")

    def total(self):
        return sum(p.price for p in self.items)

    def show(self):
        if not self.items:
            print("Cart is empty.")
        else:
            for p in self.items:
                print(f"{p.name} - {p.price} UAH")

products = {
    "Cucumber": Product("Cucumber",12,5),
    "Onion": Product("Onion",7,8),
    "Potato": Product("Potato",6,0)
}

cart = Cart()

while True:
    choice = input("Add product (Cucumber, Onion, Potato) or 'quit': ")
    if choice == 'quit':
        break
    if choice in products:
        cart.add(products[choice])
    else:
        print("Invalid product.")

cart.show()
print("Total:", cart.total(), "UAH")
