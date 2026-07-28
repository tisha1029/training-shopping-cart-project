import os
import sys

from products import show_products, search_product
from linked_list import LinkedList


def print_menu():
    """
    Prints the main interactive menu for the Shopping Cart System.
    """
    print("\n===== Shopping Cart System =====")
    print("1. Show Products Catalog")
    print("2. Add Product to Cart")
    print("3. Update Item Quantity")
    print("4. Remove Product from Cart")
    print("5. Display Cart Contents")
    print("6. Calculate Total Bill")
    print("7. Save Cart to File")
    print("8. Load Cart from File")
    print("9. Exit Program")
    print("================================")


def main():
    # Initialize the Shopping Cart (Linked List with O(1) hash map index)
    cart = LinkedList()

    # Determine absolute path for cart.txt in current script directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    cart_filename = os.path.join(script_dir, "cart.txt")

    print("Welcome to the Shopping Cart System!")
    # Auto-load existing cart on startup
    cart.load_cart(cart_filename)

    while True:
        print_menu()
        choice = input("Enter Choice (1-9): ").strip()

        if choice == '1':
            # Display catalog items
            show_products()

        elif choice == '2':
            # Add item to cart
            show_products()
            try:
                prod_id_input = input("\nEnter Product ID to add: ").strip()
                if not prod_id_input:
                    continue
                prod_id = int(prod_id_input)

                # O(1) Product lookup
                product = search_product(prod_id)
                if product is None:
                    print(f"Error: Product with ID {prod_id} does not exist in catalog!")
                    continue

                product_id, name, price, stock = product
                print(f"Selected: {name} | Price: Rs. {price:.2f} | Available Stock: {stock}")

                qty_input = input("Enter Quantity: ").strip()
                if not qty_input:
                    continue
                qty = int(qty_input)

                if qty <= 0:
                    print("Error: Quantity must be a positive integer greater than 0!")
                    continue

                # Add to cart with stock validation check
                cart.add_item(product_id, name, price, qty, max_stock=stock)

            except ValueError:
                print("Error: Invalid input! Please enter a valid number.")

        elif choice == '3':
            # Update product quantity
            if cart.head is None:
                print("\nYour cart is empty! Add products before updating quantity.")
                continue

            cart.display_cart()
            try:
                prod_id_input = input("\nEnter Product ID to update: ").strip()
                if not prod_id_input:
                    continue
                prod_id = int(prod_id_input)

                # Check catalog for stock verification
                product = search_product(prod_id)
                max_stock = product[3] if product else None

                new_qty_input = input("Enter New Quantity (0 to remove): ").strip()
                if not new_qty_input:
                    continue
                new_qty = int(new_qty_input)

                cart.update_quantity(prod_id, new_qty, max_stock=max_stock)

            except ValueError:
                print("Error: Invalid numerical input!")

        elif choice == '4':
            # Remove item from cart
            if cart.head is None:
                print("\nYour cart is empty! Nothing to remove.")
                continue

            cart.display_cart()
            try:
                prod_id_input = input("\nEnter Product ID to remove: ").strip()
                if not prod_id_input:
                    continue
                prod_id = int(prod_id_input)
                cart.remove_item(prod_id)

            except ValueError:
                print("Error: Invalid Product ID. Please enter a valid number.")

        elif choice == '5':
            # View cart contents
            cart.display_cart()

        elif choice == '6':
            # Calculate bill with receipt
            cart.calculate_total()

        elif choice == '7':
            # Manually save cart to file
            cart.save_cart(cart_filename)

        elif choice == '8':
            # Manually reload cart from file
            cart.load_cart(cart_filename)

        elif choice == '9':
            # Exit program with option to save
            save_choice = input("Do you want to save your cart before exiting? (y/n): ").strip().lower()
            if save_choice in ['y', 'yes']:
                cart.save_cart(cart_filename)
            print("\nThank you for shopping with us! Goodbye!")
            sys.exit(0)

        else:
            print("Invalid selection! Please enter a number between 1 and 9.")


if __name__ == "__main__":
    main()
