"""
Filter and Sort Service.
Handles filtering and sorting for products and transactions.
"""

from database.db_connection import execute_query


# ============================================================
# FILTERING
# ============================================================

def filter_products_by_category_supplier():
    """Filter products by category and/or supplier."""
    print("\n--- Filter Products by Category & Supplier ---")
    cat_id = input("Category ID (blank to skip): ").strip()
    sup_id = input("Supplier ID (blank to skip): ").strip()

    query = """SELECT p.product_id, p.product_name, c.category_name, s.supplier_name,
                      p.purchase_price, p.selling_price, p.quantity
               FROM products p
               LEFT JOIN categories c ON p.category_id = c.category_id
               LEFT JOIN suppliers s ON p.supplier_id = s.supplier_id
               WHERE 1=1"""
    params = []

    if cat_id.isdigit():
        query += " AND p.category_id = ?"
        params.append(int(cat_id))
    if sup_id.isdigit():
        query += " AND p.supplier_id = ?"
        params.append(int(sup_id))

    query += " ORDER BY p.product_id"
    rows = execute_query(query, tuple(params), fetch_all=True)

    if not rows:
        print("[INFO] No products match the filter.")
        return

    print(f"{'ID':<5} {'Product':<20} {'Category':<15} {'Supplier':<18} {'Pur.Price':<10} {'Sel.Price':<10} {'Qty':<6}")
    print("-" * 90)
    for r in rows:
        print(
            f"{r['product_id']:<5} {(r['product_name'] or ''):<20} "
            f"{(r['category_name'] or ''):<15} {(r['supplier_name'] or ''):<18} "
            f"{r['purchase_price']:<10.2f} {r['selling_price']:<10.2f} {r['quantity']:<6}"
        )


def filter_products_by_price():
    """Filter products by min and max selling price."""
    print("\n--- Filter Products by Price Range ---")
    try:
        min_p = float(input("Min Selling Price: ").strip())
        max_p = float(input("Max Selling Price: ").strip())
    except ValueError:
        print("[ERROR] Prices must be numbers.")
        return

    if min_p > max_p:
        print("[ERROR] Min price cannot be greater than max price.")
        return

    rows = execute_query(
        """SELECT p.product_id, p.product_name, p.selling_price, p.quantity
           FROM products p
           WHERE p.selling_price BETWEEN ? AND ?
           ORDER BY p.selling_price DESC""",
        (min_p, max_p),
        fetch_all=True,
    )
    if not rows:
        print("[INFO] No products in this price range.")
        return

    print(f"{'ID':<5} {'Product':<20} {'Selling Price':<14} {'Qty':<6}")
    print("-" * 50)
    for r in rows:
        print(f"{r['product_id']:<5} {(r['product_name'] or ''):<20} {r['selling_price']:<14.2f} {r['quantity']:<6}")


def filter_products_by_stock():
    """Filter products by stock status: available / low / out."""
    print("\n--- Filter Products by Stock Status ---")
    print("1. Available (quantity > 0)")
    print("2. Low Stock (quantity <= reorder_level and > 0)")
    print("3. Out of Stock (quantity = 0)")
    choice = input("Enter choice (1-3): ").strip()

    if choice == "1":
        rows = execute_query(
            """SELECT p.product_id, p.product_name, p.quantity, p.reorder_level
               FROM products p WHERE p.quantity > 0 ORDER BY p.product_id""",
            fetch_all=True,
        )
    elif choice == "2":
        rows = execute_query(
            """SELECT p.product_id, p.product_name, p.quantity, p.reorder_level
               FROM products p WHERE p.quantity <= p.reorder_level AND p.quantity > 0
               ORDER BY p.quantity ASC""",
            fetch_all=True,
        )
    elif choice == "3":
        rows = execute_query(
            """SELECT p.product_id, p.product_name, p.quantity, p.reorder_level
               FROM products p WHERE p.quantity = 0 ORDER BY p.product_id""",
            fetch_all=True,
        )
    else:
        print("[ERROR] Invalid choice.")
        return

    if not rows:
        print("[INFO] No products match.")
        return

    print(f"{'ID':<5} {'Product':<20} {'Qty':<6} {'Reorder':<8}")
    print("-" * 45)
    for r in rows:
        print(f"{r['product_id']:<5} {(r['product_name'] or ''):<20} {r['quantity']:<6} {r['reorder_level']:<8}")


def filter_transactions():
    """Filter transactions (stock movements) by type, product, date."""
    print("\n--- Filter Transactions ---")
    print("1. By Movement Type (IN/OUT/ADJUSTMENT)")
    print("2. By Product")
    print("3. By Date Range")
    choice = input("Enter choice (1-3): ").strip()

    if choice == "1":
        mtype = input("Movement Type (IN/OUT/ADJUSTMENT): ").strip().upper()
        rows = execute_query(
            """SELECT sm.movement_id, p.product_name, sm.movement_type, sm.quantity,
                      sm.reference_id, sm.movement_date, sm.reason
               FROM stock_movements sm
               LEFT JOIN products p ON sm.product_id = p.product_id
               WHERE sm.movement_type = ?
               ORDER BY sm.movement_id DESC""",
            (mtype,),
            fetch_all=True,
        )
    elif choice == "2":
        pid = input("Product ID: ").strip()
        if not pid.isdigit():
            print("[ERROR] Invalid ID.")
            return
        rows = execute_query(
            """SELECT sm.movement_id, p.product_name, sm.movement_type, sm.quantity,
                      sm.reference_id, sm.movement_date, sm.reason
               FROM stock_movements sm
               LEFT JOIN products p ON sm.product_id = p.product_id
               WHERE sm.product_id = ?
               ORDER BY sm.movement_id DESC""",
            (int(pid),),
            fetch_all=True,
        )
    elif choice == "3":
        start = input("Start Date (YYYY-MM-DD): ").strip()
        end = input("End Date (YYYY-MM-DD): ").strip()
        rows = execute_query(
            """SELECT sm.movement_id, p.product_name, sm.movement_type, sm.quantity,
                      sm.reference_id, sm.movement_date, sm.reason
               FROM stock_movements sm
               LEFT JOIN products p ON sm.product_id = p.product_id
               WHERE DATE(sm.movement_date) BETWEEN ? AND ?
               ORDER BY sm.movement_id DESC""",
            (start, end),
            fetch_all=True,
        )
    else:
        print("[ERROR] Invalid choice.")
        return

    if not rows:
        print("[INFO] No transactions match.")
        return

    print(f"{'ID':<5} {'Product':<18} {'Type':<12} {'Qty':<6} {'Ref':<12} {'Date':<20} {'Reason':<25}")
    print("-" * 100)
    for r in rows:
        print(
            f"{r['movement_id']:<5} {(r['product_name'] or ''):<18} {r['movement_type']:<12} "
            f"{r['quantity']:<6} {(r['reference_id'] or ''):<12} {r['movement_date']:<20} "
            f"{(r['reason'] or ''):<25}"
        )


# ============================================================
# SORTING
# ============================================================

def sort_products():
    """Sort products by name, price, quantity."""
    print("\n--- Sort Products ---")
    print("1. Product Name (A-Z)")
    print("2. Product Name (Z-A)")
    print("3. Selling Price (Low to High)")
    print("4. Selling Price (High to Low)")
    print("5. Quantity (Ascending)")
    print("6. Quantity (Descending)")
    print("7. Purchase Price (Low to High)")
    print("8. Purchase Price (High to Low)")
    choice = input("Enter choice (1-8): ").strip()

    order_map = {
        "1": "p.product_name ASC",
        "2": "p.product_name DESC",
        "3": "p.selling_price ASC",
        "4": "p.selling_price DESC",
        "5": "p.quantity ASC",
        "6": "p.quantity DESC",
        "7": "p.purchase_price ASC",
        "8": "p.purchase_price DESC",
    }

    if choice not in order_map:
        print("[ERROR] Invalid choice.")
        return

    rows = execute_query(
        f"""SELECT p.product_id, p.product_name, p.purchase_price, p.selling_price, p.quantity
            FROM products p
            ORDER BY {order_map[choice]}""",
        fetch_all=True,
    )
    if not rows:
        print("[INFO] No products found.")
        return

    print(f"{'ID':<5} {'Product':<20} {'Purchase':<12} {'Selling':<12} {'Qty':<6}")
    print("-" * 60)
    for r in rows:
        print(
            f"{r['product_id']:<5} {(r['product_name'] or ''):<20} "
            f"{r['purchase_price']:<12.2f} {r['selling_price']:<12.2f} {r['quantity']:<6}"
        )


def sort_purchases():
    """Sort purchases by date or total."""
    print("\n--- Sort Purchases ---")
    print("1. Purchase Date (Newest First)")
    print("2. Purchase Date (Oldest First)")
    print("3. Total Amount (Low to High)")
    print("4. Total Amount (High to Low)")
    choice = input("Enter choice (1-4): ").strip()

    order_map = {
        "1": "p.purchase_date DESC",
        "2": "p.purchase_date ASC",
        "3": "p.total_amount ASC",
        "4": "p.total_amount DESC",
    }
    if choice not in order_map:
        print("[ERROR] Invalid choice.")
        return

    rows = execute_query(
        f"""SELECT p.purchase_id, s.supplier_name, p.purchase_date, p.total_amount
            FROM purchases p
            LEFT JOIN suppliers s ON p.supplier_id = s.supplier_id
            ORDER BY {order_map[choice]}""",
        fetch_all=True,
    )
    if not rows:
        print("[INFO] No purchases found.")
        return

    print(f"{'ID':<5} {'Supplier':<18} {'Date':<20} {'Total':<12}")
    print("-" * 60)
    for r in rows:
        print(
            f"{r['purchase_id']:<5} {(r['supplier_name'] or ''):<18} "
            f"{r['purchase_date']:<20} {r['total_amount']:<12.2f}"
        )


def sort_sales():
    """Sort sales by date or total."""
    print("\n--- Sort Sales ---")
    print("1. Sale Date (Newest First)")
    print("2. Sale Date (Oldest First)")
    print("3. Total Amount (Low to High)")
    print("4. Total Amount (High to Low)")
    choice = input("Enter choice (1-4): ").strip()

    order_map = {
        "1": "s.sale_date DESC",
        "2": "s.sale_date ASC",
        "3": "s.total_amount ASC",
        "4": "s.total_amount DESC",
    }
    if choice not in order_map:
        print("[ERROR] Invalid choice.")
        return

    rows = execute_query(
        f"""SELECT s.sale_id, s.customer_name, s.sale_date, s.total_amount
            FROM sales s
            ORDER BY {order_map[choice]}""",
        fetch_all=True,
    )
    if not rows:
        print("[INFO] No sales found.")
        return

    print(f"{'ID':<5} {'Customer':<18} {'Date':<20} {'Total':<12}")
    print("-" * 60)
    for r in rows:
        print(
            f"{r['sale_id']:<5} {(r['customer_name'] or ''):<18} "
            f"{r['sale_date']:<20} {r['total_amount']:<12.2f}"
        )


def filter_sort_menu():
    """Display filter and sort submenu."""
    while True:
        print("\n" + "=" * 45)
        print("FILTERING AND SORTING")
        print("=" * 45)
        print("1. Filter Products by Category & Supplier")
        print("2. Filter Products by Price Range")
        print("3. Filter Products by Stock Status")
        print("4. Filter Transactions")
        print("5. Sort Products")
        print("6. Sort Purchases")
        print("7. Sort Sales")
        print("8. Back to Main Menu")
        print("=" * 45)

        choice = input("Enter choice (1-8): ").strip()

        if choice == "1":
            filter_products_by_category_supplier()
        elif choice == "2":
            filter_products_by_price()
        elif choice == "3":
            filter_products_by_stock()
        elif choice == "4":
            filter_transactions()
        elif choice == "5":
            sort_products()
        elif choice == "6":
            sort_purchases()
        elif choice == "7":
            sort_sales()
        elif choice == "8":
            break
        else:
            print("[ERROR] Invalid choice. Please try again.")