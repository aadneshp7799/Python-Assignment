products = {
    "1": ["Laptop", 50000],
    "2": ["Phone", 30000],
    "3": ["Headphones", 2000],
    "4": ["Keyboard", 1500],
    "5": ["Mouse", 800],
}
cart = {}

def show_products():
    print("\nAvailable Products:")
    for product_id in products:
        name = products[product_id][0]
        price = products[product_id][1]
        print(f"{product_id}. {name} - Rs. {price}")

def get_quantity(message):
    text = input(message).strip()
    if not text.isdigit():
        print("Please enter a valid quantity.")
        return 0

    quantity = int(text)   

    if quantity <= 0:
        print("Quantity must be greater than zero.")
        return 0

    return quantity


def add_item():
    show_products()
    product_id = input("Enter product number: ").strip()

    if product_id not in products:
        print("Invalid product number.")
        return

    quantity = get_quantity("Enter quantity: ")
    if quantity == 0:
        return

    if product_id in cart:
        cart[product_id] = cart[product_id] + quantity
    else:
        cart[product_id] = quantity

    print("Item added to cart.")


def remove_item():

    show_cart()
    if len(cart) == 0:
        return

    product_id = input("Enter product number to remove: ").strip()

    if product_id not in cart:
        print("Item not found in cart.")
        return

    del cart[product_id]
    print("Item removed from cart.")


def update_item():
    show_cart()
    if len(cart) == 0:
        return

    product_id = input("Enter product number to update: ").strip()

    if product_id not in cart:
        print("Item not found in cart.")
        return

    quantity = get_quantity("Enter new quantity: ")
    if quantity == 0:
        return

    cart[product_id] = quantity  
    print("Quantity updated.")


def calculate_total():
    total = 0
    for product_id in cart:
        price = products[product_id][1]
        quantity = cart[product_id]
        total = total + price * quantity
    return total


def show_cart():
    if len(cart) == 0:
        print("Your cart is empty.")
        return

    print("\nYour Cart:")
    for product_id in cart:
        name = products[product_id][0]
        price = products[product_id][1]
        quantity = cart[product_id]
        print(f"{product_id}. {name} x {quantity} - Rs. {price * quantity}")
    print(f"Cart total: Rs. {calculate_total()}")


def final_bill():
    if len(cart) == 0:
        print("Your cart is empty.")
        return

    print("\n===== Final Bill =====")
    for product_id in cart:
        name = products[product_id][0]
        price = products[product_id][1]
        quantity = cart[product_id]
        print(f"{name} x {quantity}: Rs. {price * quantity}")
    print("----------------------")
    print(f"Total amount: Rs. {calculate_total()}")


def main():
    print("===== Online Shopping Cart Simulator =====")

    while True:
        print("\n1. View products")
        print("2. Add item to cart")
        print("3. Remove item")
        print("4. Update quantity")
        print("5. View cart")
        print("6. Final bill")
        print("7. Exit")

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            show_products()
        elif choice == "2":
            add_item()
        elif choice == "3":
            remove_item()
        elif choice == "4":
            update_item()
        elif choice == "5":
            show_cart()
        elif choice == "6":
            final_bill()
        elif choice == "7":
            print("Thank you for shopping!")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()