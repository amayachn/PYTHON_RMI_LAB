
import Pyro5.api
from product import Product


@Pyro5.api.expose
class ProductImpl:
    def __init__(self, name, description, price):
        self.product = Product(name, description, price)

    def getName(self):
        return self.product.name

    def getDescription(self):
        return self.product.description

    def getPrice(self):
        return self.product.price


def main():
    print("Server is booting....")

    with Pyro5.api.locate_ns() as ns:

        # Create four product objects
        products = {
            "laptop": ProductImpl("Laptop", "Lenovo laptop", 800000.0),
            "ram": ProductImpl("Mobile", "MI 9 mobile", 24000.0),
            "bag": ProductImpl("Bag", "Branded bag", 800.0),
            "charger": ProductImpl("Charger", "MI Charger", 230.0)
        }

        # Start the Pyro5 server
        with Pyro5.api.Daemon() as daemon:

            # Register each product
            for name, product in products.items():
                uri = daemon.register(product)
                ns.register(name, uri, safe=False)

            print("Products successfully registered!")
            print("Registered: laptop, ram, bag, charger")
            print("Server is ready and waiting for clients...")

            # Keep server running
            daemon.requestLoop()


if __name__ == "__main__":
    main()
