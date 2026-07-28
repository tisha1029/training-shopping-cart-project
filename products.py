# ==========================================
# Products Module (Array / List + O(1) Search Index)
# ==========================================

# Expanded Product Catalog stored as a 2D Python List (Array)
# Format: [Product ID, Product Name, Price (INR), Stock Quantity]
products = [
    [1, "Laptop", 50000, 10],
    [2, "Mouse", 700, 20],
    [3, "Keyboard", 1500, 15],
    [4, "Monitor", 12000, 5],
    [5, "Headphones", 2500, 25],
    [6, "USB Drive 64GB", 450, 30],
    [7, "HD Webcam", 3200, 12],
    [8, "External SSD 1TB", 6500, 8],
    [9, "Gaming Chair", 15000, 4],
    [10, "Smartphone", 25000, 7]
]

# Fast O(1) Lookup Index mapping Product ID -> Product Data
# Reduces search time complexity from O(N) linear search to O(1) hash lookup
_product_lookup = {prod[0]: prod for prod in products}


def show_products():
    """
    Display all available products in the catalog.
    Time Complexity: O(N) where N is number of products in catalog.
    """
    print("\n------------------------- Available Products -------------------------")
    print(f"{'ID':<6} {'Product Name':<22} {'Price (Rs.)':<15} {'Stock':<10}")
    print("-" * 65)
    for prod in products:
        product_id, name, price, stock = prod
        print(f"{product_id:<6} {name:<22} {price:<15.2f} {stock:<10}")
    print("-" * 65)


def search_product(product_id):
    """
    Search for a product by its ID in O(1) time using dictionary lookup index.
    Returns product list [ID, Name, Price, Stock] if found, else None.
    Time Complexity: O(1)
    """
    return _product_lookup.get(product_id, None)
