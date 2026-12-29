"""
Analytics Service.
Handles inventory, supplier, sales, and purchase reports.
"""

from database.db_connection import execute_query


# ============================================================
# INVENTORY REPORT
# ============================================================

def inventory_report():
    """Inventory report: totals, values, low/out stock, highest/lowest priced."""
    print("\n" + "=" * 55)
    print("INVENTORY REPORT")
    print("=" * 55)

    # Total products and categories
    total_products = execute_query("SELECT COUNT(*) AS cnt FROM products", fetch_one=True)["cnt"]
    total_categories = execute_query("SELECT COUNT(*) AS cnt FROM categories", fetch_one=True)["cnt"]
    print(f"Total Products: {total_products}")
    print(f"Total Categories: {total_categories}")

    # Total stock quantity
    stock = execute_query("SELECT COALESCE(SUM(quantity), 0) AS total FROM products", fetch_one=True)["total"]
    print(f"Total Available Stock Quantity: {stock}")

    # Purchase value and selling value
    pv = execute_query("SELECT COALESCE(SUM(purchase_price * quantity), 0) AS total FROM products", fetch_one=True)["total"]
    sv = execute_query("SELECT COALESCE(SUM(selling_price * quantity), 0) AS total FROM products", fetch_one=True)["total"]
    print(f"Total Inventory Purchase Value: {pv:.2f}")
    print(f"Total Inventory Selling Value: {sv:.2f}")

    # Low stock and out of stock
    low = execute_query(
        "SELECT COUNT(*) AS cnt FROM products WHERE quantity <= reorder_level AND quantity > 0",
        fetch_one=True,
    )["cnt"]
    out = execute_query("SELECT COUNT(*) AS cnt FROM products WHERE quantity = 0", fetch_one=True)["cnt"]
    print(f"Low Stock Products: {low}")
    print(f"Out of Stock Products: {out}")

    # Highest and lowest priced
    highest = execute_query(
        "SELECT product_name, selling_price FROM products ORDER BY selling_price DESC LIMIT 1",
        fetch_one=True,
    )
    lowest = execute_query(
        "SELECT product_name, selling_price FROM products ORDER BY selling_price ASC LIMIT 1",
        fetch_one=True,
    )
    if highest:
        print(f"Highest Priced Product: {highest['product_name']} ({highest['selling_price']:.2f})")
    if lowest:
        print(f"Lowest Priced Product: {lowest['product_name']} ({lowest['selling_price']:.2f})")


# ============================================================
# SUPPLIER REPORT
# ============================================================

def supplier_report():
    """Supplier report: totals, products per supplier, purchases per supplier."""
    print("\n" + "=" * 55)
    print("SUPPLIER REPORT")
    print("=" * 55)

    total_suppliers = execute_query("SELECT COUNT(*) AS cnt FROM suppliers", fetch_one=True)["cnt"]
    print(f"Total Suppliers: {total_suppliers}")

    print("\n--- Products Supplied by Each Supplier ---")
    rows = execute_query(
        """SELECT s.supplier_name, COUNT(p.product_id) AS product_count
           FROM suppliers s
           LEFT JOIN products p ON p.supplier_id = s.supplier_id
           GROUP BY s.supplier_id
           ORDER BY s.supplier_name""",
        fetch_all=True,
    )
    for r in rows:
        print(f"  {r['supplier_name']}: {r['product_count']} product(s)")

    print("\n--- Total Purchases from Each Supplier ---")
    rows = execute_query(
        """SELECT s.supplier_name, COUNT(pu.purchase_id) AS purchase_count,
                  COALESCE(SUM(pu.total_amount), 0) AS total_value
           FROM suppliers s
           LEFT JOIN purchases pu ON pu.supplier_id = s.supplier_id
           GROUP BY s.supplier_id
           ORDER BY total_value DESC""",
        fetch_all=True,
    )
    for r in rows:
        print(f"  {r['supplier_name']}: {r['purchase_count']} purchase(s), total {r['total_value']:.2f}")

    highest = execute_query(
        """SELECT s.supplier_name, COALESCE(SUM(pu.total_amount), 0) AS total_value
           FROM suppliers s
           LEFT JOIN purchases pu ON pu.supplier_id = s.supplier_id
           GROUP BY s.supplier_id
           ORDER BY total_value DESC
           LIMIT 1""",
        fetch_one=True,
    )
    if highest:
        print(f"\nSupplier with Highest Purchase Value: {highest['supplier_name']} ({highest['total_value']:.2f})")


# ============================================================
# SALES REPORT
# ============================================================

def sales_report():
    """Sales report: totals, revenue, best-selling, highest sale, by date."""
    print("\n" + "=" * 55)
    print("SALES REPORT")
    print("=" * 55)

    total_sales = execute_query("SELECT COUNT(*) AS cnt FROM sales", fetch_one=True)["cnt"]
    total_revenue = execute_query("SELECT COALESCE(SUM(total_amount), 0) AS total FROM sales", fetch_one=True)["total"]
    print(f"Total Sales Transactions: {total_sales}")
    print(f"Total Sales Revenue: {total_revenue:.2f}")

    total_sold = execute_query("SELECT COALESCE(SUM(quantity), 0) AS total FROM sale_items", fetch_one=True)["total"]
    print(f"Total Products Sold: {total_sold}")

    best = execute_query(
        """SELECT p.product_name, SUM(si.quantity) AS total_qty
           FROM sale_items si
           LEFT JOIN products p ON si.product_id = p.product_id
           GROUP BY si.product_id
           ORDER BY total_qty DESC
           LIMIT 1""",
        fetch_one=True,
    )
    if best:
        print(f"Best-Selling Product: {best['product_name']} ({best['total_qty']} sold)")

    highest_sale = execute_query(
        "SELECT sale_id, customer_name, total_amount FROM sales ORDER BY total_amount DESC LIMIT 1",
        fetch_one=True,
    )
    if highest_sale:
        print(f"Highest-Value Sale: Sale #{highest_sale['sale_id']} by {highest_sale['customer_name']} ({highest_sale['total_amount']:.2f})")

    print("\n--- Sales Grouped by Date ---")
    rows = execute_query(
        """SELECT DATE(sale_date) AS sale_day, COUNT(*) AS count, SUM(total_amount) AS revenue
           FROM sales
           GROUP BY DATE(sale_date)
           ORDER BY sale_day DESC""",
        fetch_all=True,
    )
    for r in rows:
        print(f"  {r['sale_day']}: {r['count']} sale(s), revenue {r['revenue']:.2f}")


# ============================================================
# PURCHASE REPORT
# ============================================================

def purchase_report():
    """Purchase report: totals, expenditure, most purchased, by supplier."""
    print("\n" + "=" * 55)
    print("PURCHASE REPORT")
    print("=" * 55)

    total_purchases = execute_query("SELECT COUNT(*) AS cnt FROM purchases", fetch_one=True)["cnt"]
    total_expenditure = execute_query("SELECT COALESCE(SUM(total_amount), 0) AS total FROM purchases", fetch_one=True)["total"]
    print(f"Total Purchase Transactions: {total_purchases}")
    print(f"Total Purchase Expenditure: {total_expenditure:.2f}")

    most = execute_query(
        """SELECT p.product_name, SUM(pi.quantity) AS total_qty
           FROM purchase_items pi
           LEFT JOIN products p ON pi.product_id = p.product_id
           GROUP BY pi.product_id
           ORDER BY total_qty DESC
           LIMIT 1""",
        fetch_one=True,
    )
    if most:
        print(f"Most Frequently Purchased Product: {most['product_name']} ({most['total_qty']} units)")

    print("\n--- Purchases Grouped by Supplier ---")
    rows = execute_query(
        """SELECT s.supplier_name, COUNT(pu.purchase_id) AS count, COALESCE(SUM(pu.total_amount), 0) AS total
           FROM purchases pu
           LEFT JOIN suppliers s ON pu.supplier_id = s.supplier_id
           GROUP BY pu.supplier_id
           ORDER BY total DESC""",
        fetch_all=True,
    )
    for r in rows:
        print(f"  {r['supplier_name']}: {r['count']} purchase(s), total {r['total']:.2f}")


def analytics_menu():
    """Display analytics submenu."""
    while True:
        print("\n" + "=" * 45)
        print("INVENTORY REPORTS AND ANALYTICS")
        print("=" * 45)
        print("1. Inventory Report")
        print("2. Supplier Report")
        print("3. Sales Report")
        print("4. Purchase Report")
        print("5. Back to Main Menu")
        print("=" * 45)

        choice = input("Enter choice (1-5): ").strip()

        if choice == "1":
            inventory_report()
        elif choice == "2":
            supplier_report()
        elif choice == "3":
            sales_report()
        elif choice == "4":
            purchase_report()
        elif choice == "5":
            break
        else:
            print("[ERROR] Invalid choice. Please try again.")