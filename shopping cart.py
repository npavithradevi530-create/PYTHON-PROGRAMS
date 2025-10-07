class ShoppingCart:
    def __init__(self):
        self.items = {}

    def add_item(self, item_name, price, quantity):
        if item_name in self.items:
            self.items[item_name]['quantity'] += quantity
        else:
            self.items[item_name] = {'price': price, 'quantity': quantity}
        print(f"Added {quantity} of {item_name} to the cart.")

    def remove_item(self, item_name, quantity):
        if item_name in self.items:
            if self.items[item_name]['quantity'] > quantity:
                self.items[item_name]['quantity'] -= quantity
                print(f"Removed {quantity} of {item_name} from the cart.")
            elif self.items[item_name]['quantity'] == quantity:
                del self.items[item_name]
                print(f"Removed all of {item_name} from the cart.")
            else:
                print(f"Cannot remove {quantity} of {item_name}. Only {self.items[item_name]['quantity']} in the cart.")
        else:
            print(f"{item_name} is not in the cart.")

    def print_bill(self):
        total = 0
        print("\nCart Details:")
        for item_name, details in self.items.items():
            item_total = details['price'] * details['quantity']
            total += item_total
            print(f"{item_name}: ${details['price']} x {details['quantity']} = ${item_total}")
        print(f"Total Bill: ${total}")

# Example usage
cart = ShoppingCart()
cart.add_item("Apple", 0.5, 10)
cart.add_item("Banana", 0.2, 5)
cart.add_item("Milk", 1.5, 2)
cart.print_bill()
cart.remove_item("Apple", 5)
cart.print_bill()
cart.remove_item("Banana", 5)
cart.print_bill()
