"""
Sales Service.
Handles sale creation, stock check, stock OUT, movement records, and receipt.
"""

from datetime import datetime
from database.db_connection import get_connection, execute_query
from services.json_export_service import export_table_to_json


def _get_product(pid):
    return execute_query(
        "SELECT * FROM products WHERE product_id = ?",
        (pid,),
        fetch_one=True,
    )


def create_sale():
    """Create a sale with multiple items. Checks stock before confirming."""
    print("\n--- Create Sale ---")

    customer = input("Customer Name: ").strip()
    if not customer:
        print("[ERROR] Customer name cannot be empty.")
        return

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
            print("[ERROR] This product is already added in this sale.")
            continue

        print(f"  -> Product: {product['product_name']} (available stock: {product['quantity']}, price: {product['selling_price']})")

        try:
            qty = int(input("Quantity: ").strip())
        except ValueError:
            print("[ERROR] Quantity must be an integer.")
            continue

        if qty <= 0:
            print("[ERROR] Quantity must be greater than 0.")
            continue

        # Stock check against already-added items
        already = sum(i["quantity"] for i in items if i["product_id"] == int(pid))
        if qty + already > product["quantity"]:
            print(f"[ERROR] Insufficient stock. Available: {product['quantity']}, requested: {qty + already}.")
            continue

        unit_price = product["selling_price"]
        subtotal = round(qty * unit_price, 2)
        items.append({
            "product_id": int(pid),
            "product_name": product["product_name"],
            "quantity": qty,
            "unit_price": unit_price,
            "subtotal": subtotal,
        })
        print(f"  -> Added: {product['product_name']} x {qty} @ {unit_price} = {subtotal}")

    if not items:
        print("[ERROR] No items added. Sale cancelled.")
        return

    total = round(sum(i["subtotal"] for i in items), 2)
    print("\n--- Sale Summary ---")
    print(f"{'Product':<20} {'Qty':<6} {'Unit Price':<12} {'Subtotal':<12}")
    print("-" * 55)
    for i in items:
        print(f"{i['product_name']:<20} {i['quantity']:<6} {i['unit_price']:<12.2f} {i['subtotal']:<12.2f}")
    print("-" * 55)
    print(f"{'TOTAL':<20} {'':<6} {'':<12} {total:<12.2f}")

    confirm = input("\nConfirm sale? (y/n): ").strip().lower()
    if confirm != "y":
        print("[INFO] Sale cancelled.")
        return

    conn = get_connection()
    try:
        cursor = conn.cursor()
        sale_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        cursor.execute(
            "INSERT INTO sales (customer_name, sale_date, total_amount) VALUES (?, ?, ?)",
            (customer, sale_date, total),
        )
        sale_id = cursor.lastrowid

        for i in items:
            cursor.execute(
                """INSERT INTO sale_items (sale_id, product_id, quantity, unit_price, subtotal)
                   VALUES (?, ?, ?, ?, ?)""",
                (sale_id, i["product_id"], i["quantity"], i["unit_price"], i["subtotal"]),
            )

            cursor.execute(
                "UPDATE products SET quantity = quantity - ? WHERE product_id = ?",
                (i["quantity"], i["product_id"]),
            )

            cursor.execute(
                """INSERT INTO stock_movements 
                   (product_id, movement_type, quantity, reference_id, movement_date, reason)
                   VALUES (?, 'OUT', ?, ?, ?, ?)""",
                (i["product_id"], i["quantity"], f"SALE-{sale_id}", sale_date, f"Sale to {customer}"),
            )

        conn.commit()
        print(f"\n[OK] Sale created successfully (ID: {sale_id}). Stock updated.")

        # Display receipt
        print("\n" + "=" * 50)
        print("SALE RECEIPT")
        print("=" * 50)
        print(f"Sale ID: {sale_id}")
        print(f"Customer: {customer}")
        print(f"Date: {sale_date}")
        print("-" * 50)
        print(f"{'Product':<20} {'Qty':<6} {'Price':<10} {'Subtotal':<10}")
        print("-" * 50)
        for i in items:
            print(f"{i['product_name']:<20} {i['quantity']:<6} {i['unit_price']:<10.2f} {i['subtotal']:<10.2f}")
        print("-" * 50)
        print(f"{'TOTAL':<20} {'':<6} {'':<10} {total:<10.2f}")
        print("=" * 50)

        export_table_to_json("sales")
        export_table_to_json("sale_items")
        export_table_to_json("products")
        export_table_to_json("stock_movements")
    except Exception as e:
        conn.rollback()
        print(f"[ERROR] Sale failed: {e}")
    finally:
        conn.close()


def view_sales():
    """View sales history."""
    print("\n--- Sales History ---")
    rows = execute_query(
        """SELECT s.sale_id, s.customer_name, s.sale_date, s.total_amount,
                  (SELECT COUNT(*) FROM sale_items si WHERE si.sale_id = s.sale_id) AS item_count
           FROM sales s
           ORDER BY s.sale_id DESC""",
        fetch_all=True,
    )
    if not rows:
        print("[INFO] No sales found.")
        return

    print(f"{'ID':<5} {'Customer':<20} {'Date':<20} {'Items':<6} {'Total':<12}")
    print("-" * 65)
    for r in rows:
        print(
            f"{r['sale_id']:<5} "
            f"{(r['customer_name'] or ''):<20} "
            f"{r['sale_date']:<20} "
            f"{r['item_count']:<6} "
            f"{r['total_amount']:<12.2f}"
        )


def view_sale_details():
    """View details of a specific sale (items + products)."""
    print("\n--- Sale Details ---")
    sid = input("Enter Sale ID: ").strip()
    if not sid.isdigit():
        print("[ERROR] Invalid ID.")
        return

    sale = execute_query(
        "SELECT * FROM sales WHERE sale_id = ?",
        (int(sid),),
        fetch_one=True,
    )
    if not sale:
        print(f"[ERROR] Sale ID {sid} not found.")
        return

    print(f"\nSale ID: {sale['sale_id']}")
    print(f"Customer: {sale['customer_name']}")
    print(f"Date: {sale['sale_date']}")
    print(f"Total: {sale['total_amount']}")

    items = execute_query(
        """SELECT si.*, p.product_name
           FROM sale_items si
           LEFT JOIN products p ON si.product_id = p.product_id
           WHERE si.sale_id = ?
           ORDER BY si.sale_item_id""",
        (int(sid),),
        fetch_all=True,
    )

    print(f"\n{'Item ID':<8} {'Product':<20} {'Qty':<6} {'Unit Price':<12} {'Subtotal':<12}")
    print("-" * 60)
    for i in items:
        print(
            f"{i['sale_item_id']:<8} "
            f"{(i['product_name'] or ''):<20} "
            f"{i['quantity']:<6} "
            f"{i['unit_price']:<12.2f} "
            f"{i['subtotal']:<12.2f}"
        )


def sales_menu():
    """Display sales management submenu."""
    while True:
        print("\n" + "=" * 40)
        print("SALES MANAGEMENT")
        print("=" * 40)
        print("1. Create Sale")
        print("2. View Sales History")
        print("3. View Sale Details")
        print("4. Back to Main Menu")
        print("=" * 40)

        choice = input("Enter choice (1-4): ").strip()

        if choice == "1":
            create_sale()
        elif choice == "2":
            view_sales()
        elif choice == "3":
            view_sale_details()
        elif choice == "4":
            break
        else:
            print("[ERROR] Invalid choice. Please try again.")