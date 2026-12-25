
import Pyro5.api


def main():
    try:
        ns = Pyro5.api.locate_ns()

        # Test all four registered products
        product_names = ["laptop", "ram", "bag", "charger"]

        for name in product_names:
            product_uri = ns.lookup(name)
            product = Pyro5.api.Proxy(product_uri)

            print("\nProduct Registry:", name)
            print("Name:", product.getName())
            print("Description:", product.getDescription())
            print("Price:", product.getPrice())

            product._pyroRelease()

        ns._pyroRelease()

    except Exception as e:
        print("Exception in client side:", e)


if __name__ == "__main__":
    main()
