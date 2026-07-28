import os

# ==========================================
# Optimized Linked List Implementation for Shopping Cart
# ==========================================

class Node:
    """
    Represents an individual item node in the shopping cart Linked List.
    """
    def __init__(self, product_id, product_name, price, quantity):
        self.product_id = product_id
        self.product_name = product_name
        self.price = price
        self.quantity = quantity
        self.next = None  # Pointer to the next node in the linked list


class LinkedList:
    """
    Optimized Singly Linked List to manage shopping cart items dynamically.
    Features head & tail pointers + node hash index for O(1) lookups and additions.
    """
    def __init__(self):
        self.head = None  # Points to the first node
        self.tail = None  # Points to the last node (enables O(1) appends)
        self.node_map = {}  # Hash map index (product_id -> Node) for O(1) lookups

    def add_item(self, product_id, product_name, price, quantity, max_stock=None):
        """
        Adds a product to cart or updates quantity in O(1) time.
        Includes optional stock limit verification.
        """
        if quantity <= 0:
            print("Error: Quantity must be greater than 0.")
            return False

        # O(1) Lookup using node hash map
        if product_id in self.node_map:
            node = self.node_map[product_id]
            new_total = node.quantity + quantity
            if max_stock is not None and new_total > max_stock:
                print(f"Error: Cannot add {quantity} more. Stock limit for '{product_name}' is {max_stock} (Cart has {node.quantity}).")
                return False

            node.quantity = new_total
            print(f"Updated '{product_name}' quantity in cart to {node.quantity}.")
            return True

        # Check stock for new item addition
        if max_stock is not None and quantity > max_stock:
            print(f"Error: Requested quantity ({quantity}) exceeds available stock ({max_stock}) for '{product_name}'.")
            return False

        # Create new node
        new_node = Node(product_id, product_name, price, quantity)

        # O(1) Append to Linked List using tail pointer
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

        # Store in hash map index for O(1) future lookups
        self.node_map[product_id] = new_node

        print(f"Added '{product_name}' (Qty: {quantity}) to cart successfully!")
        return True

    def update_quantity(self, product_id, new_quantity, max_stock=None):
        """
        Updates product quantity in O(1) time complexity.
        Removes item if new_quantity <= 0.
        """
        if product_id not in self.node_map:
            print(f"Error: Product ID {product_id} is not in your cart.")
            return False

        if new_quantity <= 0:
            print("Quantity set to 0 or less. Removing item from cart...")
            return self.remove_item(product_id)

        if max_stock is not None and new_quantity > max_stock:
            print(f"Error: Cannot set quantity to {new_quantity}. Available stock is {max_stock}.")
            return False

        # O(1) Direct update via node map
        node = self.node_map[product_id]
        node.quantity = new_quantity
        print(f"Updated '{node.product_name}' quantity to {new_quantity}.")
        return True

    def remove_item(self, product_id):
        """
        Deletes a product node from the linked list by Product ID.
        """
        if product_id not in self.node_map:
            print(f"Error: Product ID {product_id} is not in your cart.")
            return False

        current = self.head
        previous = None

        # Traverse linked list to unlink node
        while current is not None:
            if current.product_id == product_id:
                # If head node is being deleted
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next

                # If tail node is being deleted, update tail pointer
                if current == self.tail:
                    self.tail = previous

                # Remove from hash index map
                del self.node_map[product_id]

                print(f"Removed '{current.product_name}' from cart successfully!")
                return True
            previous = current
            current = current.next

        return False

    def display_cart(self):
        """
        Displays all products currently in the shopping cart along with subtotals.
        Time Complexity: O(K) where K is number of unique items in cart.
        """
        if self.head is None:
            print("\n---------------- Shopping Cart ----------------")
            print("Your cart is currently empty.")
            print("----------------------------------------------")
            return

        print("\n================ Shopping Cart ================")
        current = self.head
        total_items = 0

        while current is not None:
            subtotal = current.price * current.quantity
            print(f"ID: {current.product_id:<4} | Product: {current.product_name:<18}")
            print(f"Price: Rs. {current.price:<10.2f} | Qty: {current.quantity:<5} | Subtotal: Rs. {subtotal:.2f}")
            print("-" * 52)
            total_items += current.quantity
            current = current.next

        print(f"Total unique products: {len(self.node_map)} | Total items: {total_items}")
        print("==============================================")

    def calculate_total(self):
        """
        Calculates subtotal, discount, tax, and final total bill.
        
        Formula:
        Subtotal = Sum(price * quantity)
        If Subtotal > 5000: Discount = 10%, Else: 0%
        Tax = 5% of (Subtotal - Discount)
        Final Total = (Subtotal - Discount) + Tax
        """
        if self.head is None:
            print("\nCart is empty. Nothing to calculate.")
            return 0.0

        subtotal = 0.0
        current = self.head
        while current is not None:
            subtotal += current.price * current.quantity
            current = current.next

        # Discount calculation
        if subtotal > 5000:
            discount_percentage = 10
            discount = subtotal * 0.10
        else:
            discount_percentage = 0
            discount = 0.0

        subtotal_after_discount = subtotal - discount

        # Tax calculation (5% GST/Tax)
        tax = subtotal_after_discount * 0.05
        final_total = subtotal_after_discount + tax

        # Print detailed bill summary
        print("\n================ BILL RECEIPT ================")
        print(f"Subtotal:                  Rs. {subtotal:>10.2f}")
        print(f"Discount ({discount_percentage}%):             -Rs. {discount:>10.2f}")
        print(f"Amount after Discount:     Rs. {subtotal_after_discount:>10.2f}")
        print(f"Tax (5%):                 +Rs. {tax:>10.2f}")
        print("----------------------------------------------")
        print(f"Final Total:               Rs. {final_total:>10.2f}")
        print("==============================================")

        return final_total

    def save_cart(self, filename="cart.txt"):
        """
        Saves cart contents to file in CSV format: product_id,product_name,price,quantity
        """
        filepath = os.path.abspath(filename)
        try:
            with open(filepath, "w", encoding="utf-8") as file:
                current = self.head
                while current is not None:
                    line = f"{current.product_id},{current.product_name},{current.price},{current.quantity}\n"
                    file.write(line)
                    current = current.next
            print(f"Cart saved successfully to '{filepath}'!")
            return True
        except Exception as e:
            print(f"Error saving cart to file: {e}")
            return False

    def load_cart(self, filename="cart.txt"):
        """
        Loads cart contents from file and recreates the Linked List & index map.
        Handles corrupted or invalid lines safely.
        """
        filepath = os.path.abspath(filename)
        if not os.path.exists(filepath):
            print(f"No existing cart file found at '{filepath}'. Starting with an empty cart.")
            return False

        try:
            # Reset cart state
            self.head = None
            self.tail = None
            self.node_map.clear()
            loaded_count = 0

            with open(filepath, "r", encoding="utf-8") as file:
                for line_num, line in enumerate(file, 1):
                    line = line.strip()
                    if not line:
                        continue
                    parts = line.split(",")
                    if len(parts) == 4:
                        try:
                            product_id = int(parts[0])
                            product_name = parts[1]
                            price = float(parts[2])
                            quantity = int(parts[3])

                            if quantity <= 0:
                                continue

                            # Recreate node & update linked list + node map
                            new_node = Node(product_id, product_name, price, quantity)
                            if self.head is None:
                                self.head = new_node
                                self.tail = new_node
                            else:
                                self.tail.next = new_node
                                self.tail = new_node
                            self.node_map[product_id] = new_node
                            loaded_count += 1
                        except ValueError:
                            print(f"Warning: Skipped malformed line {line_num} in '{filepath}'.")

            if loaded_count > 0:
                print(f"Successfully loaded {loaded_count} item(s) from '{filepath}'.")
            else:
                print(f"Cart file '{filepath}' contained no valid items.")
            return True
        except Exception as e:
            print(f"Error loading cart from file: {e}")
            return False
