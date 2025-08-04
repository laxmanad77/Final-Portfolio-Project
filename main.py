class ItemToPurchase:
    def __init__(self, name="none", description="none", price=0, quantity=0):
        self.name = name
        self.description = description
        self.price = price
        self.quantity = quantity

    def print_item_details(self):
        print(f"Name: {self.name}")
        print(f"Description: {self.description}")
        print(f"Price: ${self.price}")
        print(f"Quantity: {self.quantity}")
        print(f"Total Cost: ${self.price * self.quantity}")
        print("-" * 30)


class ShoppingCart:
    def __init__(self, customer_name="none", current_date="January 1, 2020"):
        self.customer_name = customer_name
        self.current_date = current_date
        self.cart_items = []

    def add_item(self, item):
        self.cart_items.append(item)

    def remove_item(self, item_name):
        found = False
        for i in range(len(self.cart_items)):
            if self.cart_items[i].name == item_name:
                del self.cart_items[i]
                found = True
                break
        if not found:
            print("Item not found in cart. Nothing removed.")

    def modify_item(self, item_to_modify):
        found = False
        for item in self.cart_items:
            if item.name == item_to_modify.name:
                found = True
                if item_to_modify.description != "none":
                    item.description = item_to_modify.description
                if item_to_modify.price != 0:
                    item.price = item_to_modify.price
                if item_to_modify.quantity != 0:
                    item.quantity = item_to_modify.quantity
                break
        if not found:
            print("Item not found in cart. Nothing modified.")

    def get_num_items_in_cart(self):
        return sum(item.quantity for item in self.cart_items)

    def get_cost_of_cart(self):
        return sum(item.price * item.quantity for item in self.cart_items)

    def print_total(self):
        print("OUTPUT SHOPPING CART")
        print(f"{self.customer_name}'s Shopping Cart - {self.current_date}")
        total_items = self.get_num_items_in_cart()
        print(f"Number of Items: {total_items}")
        if total_items == 0:
            print("SHOPPING CART IS EMPTY")
        else:
            for item in self.cart_items:
                item_total = item.price * item.quantity
                print(f"{item.name} {item.quantity} @ ${item.price} = ${item_total}")
            print(f"Total: ${self.get_cost_of_cart()}")

    def print_descriptions(self):
        print("OUTPUT ITEMS' DESCRIPTIONS")
        print(f"{self.customer_name}'s Shopping Cart - {self.current_date}")
        print("Item Descriptions")
        for item in self.cart_items:
            print(f"{item.name}: {item.description}")

    def print_all_items_detailed(self):
        print("DETAILED VIEW OF CART ITEMS")
        print(f"{self.customer_name}'s Shopping Cart - {self.current_date}")
        if not self.cart_items:
            print("No items in the cart.")
        else:
            for item in self.cart_items:
                item.print_item_details()


def print_menu(cart):
    option = ''
    while option != 'q':
        print(
            "\nMENU\n"
            "a - Add item to cart\n"
            "r - Remove item from cart\n"
            "c - Change item quantity\n"
            "i - Output items' descriptions\n"
            "o - Output shopping cart\n"
            "v - View all item information\n"
            "q - Quit"
        )

        option = input("Choose an option: ").strip().lower()

        if option == 'a':
            print("\nADD ITEM TO CART")
            name = input("Enter the item name: ")
            description = input("Enter the item description: ")
            price = int(input("Enter the item price: "))
            quantity = int(input("Enter the item quantity: "))
            item = ItemToPurchase(name, description, price, quantity)
            cart.add_item(item)

        elif option == 'r':
            print("\nREMOVE ITEM FROM CART")
            name = input("Enter name of item to remove: ")
            cart.remove_item(name)

        elif option == 'c':
            print("\nCHANGE ITEM QUANTITY")
            name = input("Enter the item name: ")
            quantity = int(input("Enter the new quantity: "))
            item = ItemToPurchase(name=name, quantity=quantity)
            cart.modify_item(item)

        elif option == 'i':
            print()
            cart.print_descriptions()

        elif option == 'o':
            print()
            cart.print_total()

        elif option == 'v':
            print()
            cart.print_all_items_detailed()

        elif option == 'q':
            print("Exiting program.")
            break

        else:
            print("Invalid option. Please choose again.")


def main():
    print("Enter customer's name:")
    name = input()
    print("Enter today's date:")
    date = input()
    print()
    print(f"Customer name: {name}")
    print(f"Today's date: {date}")
    cart = ShoppingCart(name, date)
    print_menu(cart)


if __name__ == "__main__":
    main()
