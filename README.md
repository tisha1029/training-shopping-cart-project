# Shopping Cart System using Array + Linked List (Python)

An enhanced, beginner-friendly console-based **Shopping Cart System** implemented in Python. This project demonstrates core data structures, object-oriented concepts, algorithm optimization, and file persistence.

---

## 📁 Project Structure

```
shopping_cart/
│
├── main.py          # Interactive menu loop & program entry point
├── linked_list.py   # Node and LinkedList classes with O(1) optimizations
├── products.py      # Expanded product catalog array & O(1) lookup index
├── cart.txt         # CSV file storage for persisting cart items
└── README.md        # Complete project documentation and usage guide
```

---

## 🚀 Enhancements & Optimizations

1. **Expanded Product Catalog (10 Products)**:
   - Contains a diverse selection of products (Laptops, Accessories, Storage, Peripherals, Furniture, Smartphones).
   - Stock limits are enforced dynamically when adding/updating items.

2. **$O(1)$ Time Complexity Lookup & Appends**:
   - `search_product(id)` uses a hash index map (`_product_lookup`) for $O(1)$ time search complexity instead of $O(N)$ linear scans.
   - `LinkedList` maintains a `tail` pointer to enable $O(1)$ time appends.
   - `LinkedList` maintains a `node_map` index to perform $O(1)$ lookup for existing cart items.

3. **Stock Limit Protection**:
   - Prevents users from adding or updating item quantities beyond the available catalog stock.

4. **Path Safety & File Handling**:
   - Normalizes path locations dynamically using `os.path.abspath`.
   - Handles corrupted text file lines gracefully without crashing.

---

## 🛍️ Product Catalog Overview

| ID | Product Name | Price (Rs.) | Stock |
|---|---|---|---|
| 1 | Laptop | 50,000.00 | 10 |
| 2 | Mouse | 700.00 | 20 |
| 3 | Keyboard | 1,500.00 | 15 |
| 4 | Monitor | 12,000.00 | 5 |
| 5 | Headphones | 2,500.00 | 25 |
| 6 | USB Drive 64GB | 450.00 | 30 |
| 7 | HD Webcam | 3,200.00 | 12 |
| 8 | External SSD 1TB | 6,500.00 | 8 |
| 9 | Gaming Chair | 15,000.00 | 4 |
| 10 | Smartphone | 25,000.00 | 7 |

---

## 💰 Bill Calculation Formula

$$\text{Subtotal} = \sum (\text{Price} \times \text{Quantity})$$

- **Discount Rule**:
  - If $\text{Subtotal} > 5000$: $\text{Discount} = 10\%$ of Subtotal
  - Else: $\text{Discount} = 0\%$
- **Taxation Rule**:
  - $\text{Tax} = 5\%$ of $(\text{Subtotal} - \text{Discount})$
- **Final Total**:
  - $\text{Final Total} = (\text{Subtotal} - \text{Discount}) + \text{Tax}$

---

## 💻 How to Run

1. Open your terminal or command prompt.
2. Navigate to the `shopping_cart` directory:
   ```bash
   cd "shopping_cart"
   ```
3. Run `main.py`:
   ```bash
   python main.py
   ```
