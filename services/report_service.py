"""
Report Service.
Handles join-like operations, combined reports, filtering, sorting, and analytics.
"""

from database.db_connection import execute_query


# ============================================================
# JOIN-LIKE COMBINED REPORTS
# ============================================================

def report_product_category_supplier():
    """Product + Category + Supplier combined report."""
    print("\n--- Product + Category + Supplier ---")
    rows = execute_query(
        """SELECT p.product_id, p.product_name, c.category_name, s.supplier_name,
                  p.purchase_price, p.selling_price, p.quantity
           FROM products p
           LEFT JOIN categories c ON p.category_id = c.category_id
           LEFT JOIN suppliers s ON p.supplier_id = s.supplier_id
           ORDER BY p.product_id""",
        fetch_all=True,
    )
    if not rows:
        print("[INFO] No products found.")
        return
    print(f"{'ID':<5} {'Product':<20} {'Category':<15} {'Supplier':<18} {'Pur.Price':<10} {'Sel.Price':<10} {'Qty':<6}")
    print("-" * 90)
    for r in rows:
        print(
            f"{r['product_id']:<5} {(r['product_name'] or ''):<20} "
            f"{(r['category_name'] or ''):<15} {(r['supplier_name'] or ''):<18} "
            f"{r['purchase_price']:<10.2f} {r['selling_price']:<10.2f} {r['quantity']:<6}"
        )


def report_purchase_supplier_items():
    """Purchase + Supplier + Purchase Items + Products combined report."""
    print("\n--- Purchase + Supplier + Items + Products ---")
    rows = execute_query(
        """SELECT pu.purchase_id, s.supplier_name, pu.purchase_date,
                  p.product_name, pi.quantity, pi.unit_cost, pi.subtotal, pu.total_amount
           FROM purchases pu
           LEFT JOIN suppliers s ON pu.supplier_id = s.supplier_id
           LEFT JOIN purchase_items pi ON pi.purchase_id = pu.purchase_id
           LEFT JOIN products p ON pi.product_id = p.product_id
           ORDER BY pu.purchase_id, pi.purchase_item_id""",
        fetch_all=True,
    )
    if not rows:
        print("[INFO] No purchases found.")
        return
    print(f"{'Pur.ID':<7} {'Supplier':<15} {'Date':<20} {'Product':<18} {'Qty':<5} {'UnitCost':<10} {'Subtotal':<10} {'Total':<10}")
    print("-" * 105)
    for r in rows:
        print(
            f"{r['purchase_id']:<7} {(r['supplier_name'] or ''):<15} "
            f"{r['purchase_date']:<20} {(r['product_name'] or ''):<18} "
            f"{r['quantity']:<5} {r['unit_cost']:<10.2f} {r['subtotal']:<10.2f} {r['total_amount']:<10.2f}"
        )


def report_sale_items_products():
    """Sale + Sale Items + Products combined report."""
    print("\n--- Sale + Sale Items + Products ---")
    rows = execute_query(
        """SELECT sa.sale_id, sa.customer_name, sa.sale_date,
                  p.product_name, si.quantity, si.unit_price, si.subtotal, sa.total_amount
           FROM sales sa
           LEFT JOIN sale_items si ON si.sale_id = sa.sale_id
           LEFT JOIN products p ON si.product_id = p.product_id
           ORDER BY sa.sale_id, si.sale_item_id""",
        fetch_all=True,
    )
    if not rows:
        print("[INFO] No sales found.")
        return
    print(f"{'SaleID':<7} {'Customer':<15} {'Date':<20} {'Product':<18} {'Qty':<5} {'UnitPrice':<10} {'Subtotal':<10} {'Total':<10}")
    print("-" * 105)
    for r in rows:
        print(
            f"{r['sale_id']:<7} {(r['customer_name'] or ''):<15} "
            f"{r['sale_date']:<20} {(r['product_name'] or ''):<18} "
            f"{r['quantity']:<5} {r['unit_price']:<10.2f} {r['subtotal']:<10.2f} {r['total_amount']:<10.2f}"
        )


def report_product_movements():
    """Product + Stock Movements combined report."""
    print("\n--- Product + Stock Movements ---")
    rows = execute_query(
        """SELECT p.product_name, sm.movement_type, sm.quantity, sm.movement_date,
                  sm.reference_id, sm.reason
           FROM stock_movements sm
           LEFT JOIN products p ON sm.product_id = p.product_id
           ORDER BY sm.movement_id DESC""",
        fetch_all=True,
    )
    if not rows:
        print("[INFO] No stock movements found.")
        return
    print(f"{'Product':<18} {'Type':<12} {'Qty':<6} {'Date':<20} {'Ref':<12} {'Reason':<30}")
    print("-" * 100)
    for r in rows:
        print(
            f"{(r['product_name'] or ''):<18} {r['movement_type']:<12} "
            f"{r['quantity']:<6} {r['movement_date']:<20} "
            f"{(r['reference_id'] or ''):<12} {(r['reason'] or ''):<30}"
        )


# ============================================================
# RELATIONSHIP QUERIES
# ============================================================

def query_products_by_category():
    """Retrieve all products in a selected category."""
    print("\n--- Products by Category ---")
    cat_id = input("Category ID: ").strip()
    if not cat_id.isdigit():
        print("[ERROR] Invalid ID.")
        return
    rows = execute_query(
        """SELECT p.product_id, p.product_name, p.quantity, p.selling_price
           FROM products p
           WHERE p.category_id = ?
           ORDER BY p.product_id""",
        (int(cat_id),),
        fetch_all=True,
    )
    if not rows:
        print("[INFO] No products in this category.")
        return
    print(f"{'ID':<5} {'Product':<20} {'Qty':<6} {'Selling Price':<12}")
    print("-" * 45)
    for r in rows:
        print(f"{r['product_id']:<5} {(r['product_name'] or ''):<20} {r['quantity']:<6} {r['selling_price']:<12.2f}")


def query_products_by_supplier():
    """Retrieve all products supplied by a selected supplier."""
    print("\n--- Products by Supplier ---")
    sup_id = input("Supplier ID: ").strip()
    if not sup_id.isdigit():
        print("[ERROR] Invalid ID.")
        return
    rows = execute_query(
        """SELECT p.product_id, p.product_name, p.quantity, p.purchase_price
           FROM products p
           WHERE p.supplier_id = ?
           ORDER BY p.product_id""",
        (int(sup_id),),
        fetch_all=True,
    )
    if not rows:
        print("[INFO] No products for this supplier.")
        return
    print(f"{'ID':<5} {'Product':<20} {'Qty':<6} {'Purchase Price':<14}")
    print("-" * 47)
    for r in rows:
        print(f"{r['product_id']:<5} {(r['product_name'] or ''):<20} {r['quantity']:<6} {r['purchase_price']:<14.2f}")


def query_purchases_by_supplier():
    """Retrieve all purchase records for a supplier."""
    print("\n--- Purchases by Supplier ---")
    sup_id = input("Supplier ID: ").strip()
    if not sup_id.isdigit():
        print("[ERROR] Invalid ID.")
        return
    rows = execute_query(
        """SELECT purchase_id, purchase_date, total_amount, status
           FROM purchases
           WHERE supplier_id = ?
           ORDER BY purchase_id""",
        (int(sup_id),),
        fetch_all=True,
    )
    if not rows:
        print("[INFO] No purchases for this supplier.")
        return
    print(f"{'ID':<5} {'Date':<20} {'Total':<12} {'Status':<10}")
    print("-" * 50)
    for r in rows:
        print(f"{r['purchase_id']:<5} {r['purchase_date']:<20} {r['total_amount']:<12.2f} {r['status']:<10}")


def query_items_in_sale():
    """Retrieve all items in a specific sale."""
    print("\n--- Items in Sale ---")
    sid = input("Sale ID: ").strip()
    if not sid.isdigit():
        print("[ERROR] Invalid ID.")
        return
    rows = execute_query(
        """SELECT si.sale_item_id, p.product_name, si.quantity, si.unit_price, si.subtotal
           FROM sale_items si
           LEFT JOIN products p ON si.product_id = p.product_id
           WHERE si.sale_id = ?
           ORDER BY si.sale_item_id""",
        (int(sid),),
        fetch_all=True,
    )
    if not rows:
        print("[INFO] No items for this sale.")
        return
    print(f"{'ItemID':<7} {'Product':<20} {'Qty':<6} {'Unit Price':<12} {'Subtotal':<12}")
    print("-" * 60)
    for r in rows:
        print(
            f"{r['sale_item_id']:<7} {(r['product_name'] or ''):<20} "
            f"{r['quantity']:<6} {r['unit_price']:<12.2f} {r['subtotal']:<12.2f}"
        )


def query_transactions_by_product():
    """Retrieve all transactions (movements) associated with a product."""
    print("\n--- Transactions by Product ---")
    pid = input("Product ID: ").strip()
    if not pid.isdigit():
        print("[ERROR] Invalid ID.")
        return
    rows = execute_query(
        """SELECT movement_id, movement_type, quantity, reference_id, movement_date, reason
           FROM stock_movements
           WHERE product_id = ?
           ORDER BY movement_id DESC""",
        (int(pid),),
        fetch_all=True,
    )
    if not rows:
        print("[INFO] No transactions for this product.")
        return
    print(f"{'ID':<5} {'Type':<12} {'Qty':<6} {'Ref':<12} {'Date':<20} {'Reason':<30}")
    print("-" * 90)
    for r in rows:
        print(
            f"{r['movement_id']:<5} {r['movement_type']:<12} {r['quantity']:<6} "
            f"{(r['reference_id'] or ''):<12} {r['movement_date']:<20} {(r['reason'] or ''):<30}"
        )


def report_menu():
    """Display report submenu."""
    while True:
        print("\n" + "=" * 45)
        print("PRODUCT RELATIONSHIP REPORTS")
        print("=" * 45)
        print("1. Product + Category + Supplier")
        print("2. Purchase + Supplier + Items + Products")
        print("3. Sale + Sale Items + Products")
        print("4. Product + Stock Movements")
        print("5. Products by Category")
        print("6. Products by Supplier")
        print("7. Purchases by Supplier")
        print("8. Items in Sale")
        print("9. Transactions by Product")
        print("10. Back to Main Menu")
        print("=" * 45)

        choice = input("Enter choice (1-10): ").strip()

        if choice == "1":
            report_product_category_supplier()
        elif choice == "2":
            report_purchase_supplier_items()
        elif choice == "3":
            report_sale_items_products()
        elif choice == "4":
            report_product_movements()
        elif choice == "5":
            query_products_by_category()
        elif choice == "6":
            query_products_by_supplier()
        elif choice == "7":
            query_purchases_by_supplier()
        elif choice == "8":
            query_items_in_sale()
        elif choice == "9":
            query_transactions_by_product()
        elif choice == "10":
            break
        else:
            print("[ERROR] Invalid choice. Please try again.")