"""
Product Service.
Handles CRUD operations for products with FK validation.
"""

from database.db_connection import execute_query, execute_commit
from services.json_export_service import export_table_to_json


def _get_category_name(cat_id):
    row = execute_query(
        "SELECT category_name FROM categories WHERE category_id = ?",
        (cat_id,),
        fetch_one=True,
    )
    return row["category_name"] if row else None


def _get_supplier_name(sup_id):
    row = execute_query(
        "SELECT supplier_name FROM suppliers WHERE supplier_id = ?",
        (sup_id,),
        fetch_one=True,
    )
    return row["supplier_name"] if row else None


def add_product():
    """Add a new product with FK validation."""
    print("\n--- Add Product ---")
    name = input("Product Name: ").strip()
    if not name:
        print("[ERROR] Product name cannot be empty.")
        return

    # Category validation
    cat_id = input("Category ID: ").strip()
    if not cat_id.isdigit():
        print("[ERROR] Invalid category ID.")
        return
    cat_name = _get_category_name(int(cat_id))
    if not cat_name:
        print(f"[ERROR] Category ID {cat_id} does not exist.")
        return
    print(f"  -> Category: {cat_name}")

    # Supplier validation
    sup_id = input("Supplier ID: ").strip()
    if not sup_id.isdigit():
        print("[ERROR] Invalid supplier ID.")
        return
    sup_name = _get_supplier_name(int(sup_id))
    if not sup_name:
        print(f"[ERROR] Supplier ID {sup_id} does not exist.")
        return
    print(f"  -> Supplier: {sup_name}")

    # Prices
    try:
        purchase_price = float(input("Purchase Price: ").strip())
        selling_price = float(input("Selling Price: ").strip())
    except ValueError:
        print("[ERROR] Prices must be numbers.")
        return

    if purchase_price < 0 or selling_price < 0:
        print("[ERROR] Prices cannot be negative.")
        return

    # Quantity & reorder level
    try:
        quantity = int(input("Initial Quantity: ").strip())
        reorder_level = int(input("Reorder Level: ").strip())
    except ValueError:
        print("[ERROR] Quantity and reorder level must be integers.")
        return

    if quantity < 0 or reorder_level < 0:
        print("[ERROR] Quantity/reorder level cannot be negative.")
        return

    from datetime import datetime
    created_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    success, result = execute_commit(
        """INSERT INTO products 
           (product_name, category_id, supplier_id, purchase_price, selling_price, quantity, reorder_level, created_date)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
        (name, int(cat_id), int(sup_id), purchase_price, selling_price, quantity, reorder_level, created_date),
    )
    if success:
        print(f"[OK] Product added successfully (ID: {result}).")
        export_table_to_json("products")
    else:
        print(f"[ERROR] {result}")


def view_products():
    """View all products with category and supplier names (JOIN-like)."""
    print("\n--- All Products ---")
    rows = execute_query(
        """SELECT p.product_id, p.product_name, c.category_name, s.supplier_name,
                  p.purchase_price, p.selling_price, p.quantity, p.reorder_level
           FROM products p
           LEFT JOIN categories c ON p.category_id = c.category_id
           LEFT JOIN suppliers s ON p.supplier_id = s.supplier_id
           ORDER BY p.product_id""",
        fetch_all=True,
    )
    if not rows:
        print("[INFO] No products found.")
        return

    print(f"{'ID':<5} {'Product':<20} {'Category':<15} {'Supplier':<18} {'Pur.Price':<10} {'Sel.Price':<10} {'Qty':<6} {'Reorder':<8}")
    print("-" * 100)
    for r in rows:
        print(
            f"{r['product_id']:<5} "
            f"{(r['product_name'] or ''):<20} "
            f"{(r['category_name'] or ''):<15} "
            f"{(r['supplier_name'] or ''):<18} "
            f"{r['purchase_price']:<10.2f} "
            f"{r['selling_price']:<10.2f} "
            f"{r['quantity']:<6} "
            f"{r['reorder_level']:<8}"
        )


def search_product():
    """Search product by ID or name."""
    print("\n--- Search Product ---")
    term = input("Enter Product ID or Name: ").strip()
    if not term:
        print("[ERROR] Search term cannot be empty.")
        return

    rows = []
    if term.isdigit():
        rows = execute_query(
            """SELECT p.*, c.category_name, s.supplier_name
               FROM products p
               LEFT JOIN categories c ON p.category_id = c.category_id
               LEFT JOIN suppliers s ON p.supplier_id = s.supplier_id
               WHERE p.product_id = ?""",
            (int(term),),
            fetch_all=True,
        )
    if not rows:
        rows = execute_query(
            """SELECT p.*, c.category_name, s.supplier_name
               FROM products p
               LEFT JOIN categories c ON p.category_id = c.category_id
               LEFT JOIN suppliers s ON p.supplier_id = s.supplier_id
               WHERE p.product_name LIKE ?""",
            (f"%{term}%",),
            fetch_all=True,
        )

    if not rows:
        print(f"[INFO] No product found matching '{term}'.")
        return

    for r in rows:
        print(f"\nProduct ID: {r['product_id']}")
        print(f"  Name: {r['product_name']}")
        print(f"  Category: {r['category_name']}")
        print(f"  Supplier: {r['supplier_name']}")
        print(f"  Purchase Price: {r['purchase_price']}")
        print(f"  Selling Price: {r['selling_price']}")
        print(f"  Quantity: {r['quantity']}")
        print(f"  Reorder Level: {r['reorder_level']}")
        print(f"  Created: {r['created_date']}")


def update_product():
    """Update an existing product."""
    print("\n--- Update Product ---")
    pid = input("Enter Product ID to update: ").strip()
    if not pid.isdigit():
        print("[ERROR] Invalid ID.")
        return

    existing = execute_query(
        "SELECT * FROM products WHERE product_id = ?",
        (int(pid),),
        fetch_one=True,
    )
    if not existing:
        print(f"[ERROR] Product ID {pid} not found.")
        return

    print(f"Current Name: {existing['product_name']}")
    new_name = input("New Name (leave blank to keep): ").strip() or existing["product_name"]

    new_cat = input(f"New Category ID (current: {existing['category_id']}): ").strip()
    if new_cat:
        if not new_cat.isdigit() or not _get_category_name(int(new_cat)):
            print("[ERROR] Invalid category ID.")
            return
        cat_id = int(new_cat)
    else:
        cat_id = existing["category_id"]

    new_sup = input(f"New Supplier ID (current: {existing['supplier_id']}): ").strip()
    if new_sup:
        if not new_sup.isdigit() or not _get_supplier_name(int(new_sup)):
            print("[ERROR] Invalid supplier ID.")
            return
        sup_id = int(new_sup)
    else:
        sup_id = existing["supplier_id"]

    try:
        pp = input(f"New Purchase Price (current: {existing['purchase_price']}): ").strip()
        sp = input(f"New Selling Price (current: {existing['selling_price']}): ").strip()
        qty = input(f"New Quantity (current: {existing['quantity']}): ").strip()
        rl = input(f"New Reorder Level (current: {existing['reorder_level']}): ").strip()
        purchase_price = float(pp) if pp else existing["purchase_price"]
        selling_price = float(sp) if sp else existing["selling_price"]
        quantity = int(qty) if qty else existing["quantity"]
        reorder_level = int(rl) if rl else existing["reorder_level"]
    except ValueError:
        print("[ERROR] Invalid number entered.")
        return

    success, result = execute_commit(
        """UPDATE products
           SET product_name = ?, category_id = ?, supplier_id = ?,
               purchase_price = ?, selling_price = ?, quantity = ?, reorder_level = ?
           WHERE product_id = ?""",
        (new_name, cat_id, sup_id, purchase_price, selling_price, quantity, reorder_level, int(pid)),
    )
    if success:
        print("[OK] Product updated successfully.")
        export_table_to_json("products")
    else:
        print(f"[ERROR] {result}")


def delete_product():
    """Delete product only if no transaction history (purchase/sale items, movements)."""
    print("\n--- Delete Product ---")
    pid = input("Enter Product ID to delete: ").strip()
    if not pid.isdigit():
        print("[ERROR] Invalid ID.")
        return

    existing = execute_query(
        "SELECT * FROM products WHERE product_id = ?",
        (int(pid),),
        fetch_one=True,
    )
    if not existing:
        print(f"[ERROR] Product ID {pid} not found.")
        return

    # FK checks
    checks = [
        ("purchase_items", "purchase items"),
        ("sale_items", "sale items"),
        ("stock_movements", "stock movements"),
    ]
    for table, label in checks:
        row = execute_query(
            f"SELECT COUNT(*) AS cnt FROM {table} WHERE product_id = ?",
            (int(pid),),
            fetch_one=True,
        )
        if row and row["cnt"] > 0:
            print(f"[ERROR] Cannot delete. {row['cnt']} {label} reference this product.")
            return

    success, result = execute_commit(
        "DELETE FROM products WHERE product_id = ?",
        (int(pid),),
    )
    if success:
        print("[OK] Product deleted successfully.")
        export_table_to_json("products")
    else:
        print(f"[ERROR] {result}")


def product_menu():
    """Display product management submenu."""
    while True:
        print("\n" + "=" * 40)
        print("PRODUCT MANAGEMENT")
        print("=" * 40)
        print("1. Add Product")
        print("2. View All Products")
        print("3. Search Product")
        print("4. Update Product")
        print("5. Delete Product")
        print("6. Back to Main Menu")
        print("=" * 40)

        choice = input("Enter choice (1-6): ").strip()

        if choice == "1":
            add_product()
        elif choice == "2":
            view_products()
        elif choice == "3":
            search_product()
        elif choice == "4":
            update_product()
        elif choice == "5":
            delete_product()
        elif choice == "6":
            break
        else:
            print("[ERROR] Invalid choice. Please try again.")