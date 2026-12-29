"""
Purchase Service.
Handles purchase creation, multi-item addition, stock IN, and movement records.
"""

from datetime import datetime
from database.db_connection import get_connection, execute_query
from services.json_export_service import export_table_to_json


def _get_supplier(sup_id):
    return execute_query(
        "SELECT * FROM suppliers WHERE supplier_id = ?",
        (sup_id,),
        fetch_one=True,
    )


def _get_product(pid):
    return execute_query(
        "SELECT * FROM products WHERE product_id = ?",
        (pid,),
        fetch_one=True,
    )


def create_purchase():
    """Create a purchase with multiple items. Updates stock on confirmation."""
    print("\n--- Create Purchase ---")

    sup_id = input("Supplier ID: ").strip()
    if not sup_id.isdigit():
        print("[ERROR] Invalid supplier ID.")
        return
    supplier = _get_supplier(int(sup_id))
    if not supplier:
        print(f"[ERROR] Supplier ID {sup_id} does not exist.")
        return
    print(f"  -> Supplier: {supplier['supplier_name']}")

    items = []
    while True:
        print("\n--- Add Item (leave Product ID blank to finish) ---")
        pid = input("Product ID: ").strip()
        if not pid:
            break
        if not pid.isdigit():
            print("[ERROR] Invalid product ID.")
            continue

        product = _get_product(int(pid))
        if not product:
            print(f"[ERROR] Product ID {pid} does not exist.")
            continue

        if any(i["product_id"] == int(pid) for i in items):
            print("[ERROR] This product is already added in this purchase.")
            continue

        print(f"  -> Product: {product['product_name']} (current stock: {product['quantity']})")

        try:
            qty = int(input("Quantity: ").strip())
            unit_cost = float(input("Unit Cost: ").strip())
        except ValueError:
            print("[ERROR] Quantity must be integer, unit cost must be number.")
            continue

        if qty <= 0:
            print("[ERROR] Quantity must be greater than 0.")
            continue
        if unit_cost < 0:
            print("[ERROR] Unit cost cannot be negative.")
            continue

        subtotal = round(qty * unit_cost, 2)
        items.append({
            "product_id": int(pid),
            "product_name": product["product_name"],
            "quantity": qty,
            "unit_cost": unit_cost,
            "subtotal": subtotal,
        })
        print(f"  -> Added: {product['product_name']} x {qty} @ {unit_cost} = {subtotal}")

    if not items:
        print("[ERROR] No items added. Purchase cancelled.")
        return

    total = round(sum(i["subtotal"] for i in items), 2)
    print("\n--- Purchase Summary ---")
    print(f"{'Product':<20} {'Qty':<6} {'Unit Cost':<12} {'Subtotal':<12}")
    print("-" * 55)
    for i in items:
        print(f"{i['product_name']:<20} {i['quantity']:<6} {i['unit_cost']:<12.2f} {i['subtotal']:<12.2f}")
    print("-" * 55)
    print(f"{'TOTAL':<20} {'':<6} {'':<12} {total:<12.2f}")

    confirm = input("\nConfirm purchase? (y/n): ").strip().lower()
    if confirm != "y":
        print("[INFO] Purchase cancelled.")
        return

    conn = get_connection()
    try:
        cursor = conn.cursor()
        purchase_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        cursor.execute(
            "INSERT INTO purchases (supplier_id, purchase_date, total_amount, status) VALUES (?, ?, ?, ?)",
            (int(sup_id), purchase_date, total, "COMPLETED"),
        )
        purchase_id = cursor.lastrowid

        for i in items:
            cursor.execute(
                """INSERT INTO purchase_items (purchase_id, product_id, quantity, unit_cost, subtotal)
                   VALUES (?, ?, ?, ?, ?)""",
                (purchase_id, i["product_id"], i["quantity"], i["unit_cost"], i["subtotal"]),
            )

            cursor.execute(
                "UPDATE products SET quantity = quantity + ? WHERE product_id = ?",
                (i["quantity"], i["product_id"]),
            )

            cursor.execute(
                """INSERT INTO stock_movements 
                   (product_id, movement_type, quantity, reference_id, movement_date, reason)
                   VALUES (?, 'IN', ?, ?, ?, ?)""",
                (i["product_id"], i["quantity"], f"PUR-{purchase_id}", purchase_date, f"Purchase from {supplier['supplier_name']}"),
            )

        conn.commit()
        print(f"\n[OK] Purchase created successfully (ID: {purchase_id}). Stock updated.")

        export_table_to_json("purchases")
        export_table_to_json("purchase_items")
        export_table_to_json("products")
        export_table_to_json("stock_movements")
    except Exception as e:
        conn.rollback()
        print(f"[ERROR] Purchase failed: {e}")
    finally:
        conn.close()


def view_purchases():
    """View purchase history with supplier name and item count."""
    print("\n--- Purchase History ---")
    rows = execute_query(
        """SELECT p.purchase_id, s.supplier_name, p.purchase_date, p.total_amount, p.status,
                  (SELECT COUNT(*) FROM purchase_items pi WHERE pi.purchase_id = p.purchase_id) AS item_count
           FROM purchases p
           LEFT JOIN suppliers s ON p.supplier_id = s.supplier_id
           ORDER BY p.purchase_id DESC""",
        fetch_all=True,
    )
    if not rows:
        print("[INFO] No purchases found.")
        return

    print(f"{'ID':<5} {'Supplier':<20} {'Date':<20} {'Items':<6} {'Total':<12} {'Status':<10}")
    print("-" * 75)
    for r in rows:
        print(
            f"{r['purchase_id']:<5} "
            f"{(r['supplier_name'] or ''):<20} "
            f"{r['purchase_date']:<20} "
            f"{r['item_count']:<6} "
            f"{r['total_amount']:<12.2f} "
            f"{r['status']:<10}"
        )


def view_purchase_details():
    """View details of a specific purchase (items + products)."""
    print("\n--- Purchase Details ---")
    pid = input("Enter Purchase ID: ").strip()
    if not pid.isdigit():
        print("[ERROR] Invalid ID.")
        return

    purchase = execute_query(
        """SELECT p.*, s.supplier_name
           FROM purchases p
           LEFT JOIN suppliers s ON p.supplier_id = s.supplier_id
           WHERE p.purchase_id = ?""",
        (int(pid),),
        fetch_one=True,
    )
    if not purchase:
        print(f"[ERROR] Purchase ID {pid} not found.")
        return

    print(f"\nPurchase ID: {purchase['purchase_id']}")
    print(f"Supplier: {purchase['supplier_name']}")
    print(f"Date: {purchase['purchase_date']}")
    print(f"Status: {purchase['status']}")
    print(f"Total: {purchase['total_amount']}")

    items = execute_query(
        """SELECT pi.*, p.product_name
           FROM purchase_items pi
           LEFT JOIN products p ON pi.product_id = p.product_id
           WHERE pi.purchase_id = ?
           ORDER BY pi.purchase_item_id""",
        (int(pid),),
        fetch_all=True,
    )

    print(f"\n{'Item ID':<8} {'Product':<20} {'Qty':<6} {'Unit Cost':<12} {'Subtotal':<12}")
    print("-" * 60)
    for i in items:
        print(
            f"{i['purchase_item_id']:<8} "
            f"{(i['product_name'] or ''):<20} "
            f"{i['quantity']:<6} "
            f"{i['unit_cost']:<12.2f} "
            f"{i['subtotal']:<12.2f}"
        )


def purchase_menu():
    """Display purchase management submenu."""
    while True:
        print("\n" + "=" * 40)
        print("PURCHASE MANAGEMENT")
        print("=" * 40)
        print("1. Create Purchase")
        print("2. View Purchase History")
        print("3. View Purchase Details")
        print("4. Back to Main Menu")
        print("=" * 40)

        choice = input("Enter choice (1-4): ").strip()

        if choice == "1":
            create_purchase()
        elif choice == "2":
            view_purchases()
        elif choice == "3":
            view_purchase_details()
        elif choice == "4":
            break
        else:
            print("[ERROR] Invalid choice. Please try again.")