"""
Stock Service.
Handles stock viewing, manual adjustments, low/out-of-stock detection, movement history.
"""

from datetime import datetime
from database.db_connection import get_connection, execute_query
from services.json_export_service import export_table_to_json


def view_current_stock():
    """View current stock for all products."""
    print("\n--- Current Stock ---")
    rows = execute_query(
        """SELECT p.product_id, p.product_name, c.category_name, p.quantity, p.reorder_level
           FROM products p
           LEFT JOIN categories c ON p.category_id = c.category_id
           ORDER BY p.product_id""",
        fetch_all=True,
    )
    if not rows:
        print("[INFO] No products found.")
        return

    print(f"{'ID':<5} {'Product':<20} {'Category':<15} {'Quantity':<10} {'Reorder':<8} {'Status':<12}")
    print("-" * 75)
    for r in rows:
        qty = r["quantity"]
        rl = r["reorder_level"]
        if qty == 0:
            status = "OUT OF STOCK"
        elif qty <= rl:
            status = "LOW STOCK"
        else:
            status = "OK"
        print(
            f"{r['product_id']:<5} "
            f"{(r['product_name'] or ''):<20} "
            f"{(r['category_name'] or ''):<15} "
            f"{qty:<10} "
            f"{rl:<8} "
            f"{status:<12}"
        )


def adjust_stock():
    """Manually adjust stock quantity with a reason."""
    print("\n--- Adjust Stock ---")
    pid = input("Product ID: ").strip()
    if not pid.isdigit():
        print("[ERROR] Invalid product ID.")
        return

    product = execute_query(
        "SELECT * FROM products WHERE product_id = ?",
        (int(pid),),
        fetch_one=True,
    )
    if not product:
        print(f"[ERROR] Product ID {pid} does not exist.")
        return

    print(f"Product: {product['product_name']} (current stock: {product['quantity']})")

    try:
        change = int(input("Adjustment (positive to add, negative to remove): ").strip())
    except ValueError:
        print("[ERROR] Adjustment must be an integer.")
        return

    if change == 0:
        print("[ERROR] Adjustment cannot be zero.")
        return

    new_qty = product["quantity"] + change
    if new_qty < 0:
        print(f"[ERROR] Adjustment would result in negative stock ({new_qty}).")
        return

    reason = input("Reason: ").strip()
    if not reason:
        print("[ERROR] Reason cannot be empty.")
        return

    conn = get_connection()
    try:
        cursor = conn.cursor()
        movement_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        cursor.execute(
            "UPDATE products SET quantity = ? WHERE product_id = ?",
            (new_qty, int(pid)),
        )

        movement_type = "ADJUSTMENT"
        cursor.execute(
            """INSERT INTO stock_movements 
               (product_id, movement_type, quantity, reference_id, movement_date, reason)
               VALUES (?, ?, ?, ?, ?, ?)""",
            (int(pid), movement_type, abs(change), f"ADJ-{product['product_id']}", movement_date, reason),
        )

        conn.commit()
        print(f"[OK] Stock adjusted. New quantity: {new_qty}.")
        export_table_to_json("products")
        export_table_to_json("stock_movements")
    except Exception as e:
        conn.rollback()
        print(f"[ERROR] Adjustment failed: {e}")
    finally:
        conn.close()


def low_stock_products():
    """Show products with quantity <= reorder_level."""
    print("\n--- Low Stock Products ---")
    rows = execute_query(
        """SELECT p.product_id, p.product_name, p.quantity, p.reorder_level
           FROM products p
           WHERE p.quantity <= p.reorder_level AND p.quantity > 0
           ORDER BY p.quantity ASC""",
        fetch_all=True,
    )
    if not rows:
        print("[INFO] No low-stock products.")
        return

    print(f"{'ID':<5} {'Product':<20} {'Quantity':<10} {'Reorder Level':<15}")
    print("-" * 55)
    for r in rows:
        print(f"{r['product_id']:<5} {(r['product_name'] or ''):<20} {r['quantity']:<10} {r['reorder_level']:<15}")


def out_of_stock_products():
    """Show products with quantity = 0."""
    print("\n--- Out of Stock Products ---")
    rows = execute_query(
        """SELECT p.product_id, p.product_name, p.reorder_level
           FROM products p
           WHERE p.quantity = 0
           ORDER BY p.product_id""",
        fetch_all=True,
    )
    if not rows:
        print("[INFO] No out-of-stock products.")
        return

    print(f"{'ID':<5} {'Product':<20} {'Reorder Level':<15}")
    print("-" * 45)
    for r in rows:
        print(f"{r['product_id']:<5} {(r['product_name'] or ''):<20} {r['reorder_level']:<15}")


def movement_history():
    """View stock movement history for a selected product."""
    print("\n--- Stock Movement History ---")
    pid = input("Product ID: ").strip()
    if not pid.isdigit():
        print("[ERROR] Invalid product ID.")
        return

    product = execute_query(
        "SELECT * FROM products WHERE product_id = ?",
        (int(pid),),
        fetch_one=True,
    )
    if not product:
        print(f"[ERROR] Product ID {pid} does not exist.")
        return

    print(f"\nProduct: {product['product_name']}")
    rows = execute_query(
        """SELECT * FROM stock_movements
           WHERE product_id = ?
           ORDER BY movement_id DESC""",
        (int(pid),),
        fetch_all=True,
    )
    if not rows:
        print("[INFO] No movements found for this product.")
        return

    print(f"\n{'ID':<5} {'Type':<12} {'Qty':<6} {'Ref':<12} {'Date':<20} {'Reason':<30}")
    print("-" * 90)
    for r in rows:
        print(
            f"{r['movement_id']:<5} "
            f"{r['movement_type']:<12} "
            f"{r['quantity']:<6} "
            f"{(r['reference_id'] or ''):<12} "
            f"{r['movement_date']:<20} "
            f"{(r['reason'] or ''):<30}"
        )


def stock_menu():
    """Display stock management submenu."""
    while True:
        print("\n" + "=" * 40)
        print("STOCK MANAGEMENT")
        print("=" * 40)
        print("1. View Current Stock")
        print("2. Adjust Stock")
        print("3. Low Stock Products")
        print("4. Out of Stock Products")
        print("5. Movement History (by Product)")
        print("6. Back to Main Menu")
        print("=" * 40)

        choice = input("Enter choice (1-6): ").strip()

        if choice == "1":
            view_current_stock()
        elif choice == "2":
            adjust_stock()
        elif choice == "3":
            low_stock_products()
        elif choice == "4":
            out_of_stock_products()
        elif choice == "5":
            movement_history()
        elif choice == "6":
            break
        else:
            print("[ERROR] Invalid choice. Please try again.")