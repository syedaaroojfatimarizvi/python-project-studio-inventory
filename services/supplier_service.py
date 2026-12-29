"""
Supplier Service.
Handles all CRUD operations for suppliers.
"""

from database.db_connection import execute_query, execute_commit
from services.json_export_service import export_table_to_json


def add_supplier():
    """Add a new supplier."""
    print("\n--- Add Supplier ---")
    name = input("Supplier Name: ").strip()
    if not name:
        print("[ERROR] Supplier name cannot be empty.")
        return

    contact = input("Contact Person: ").strip()
    phone = input("Phone: ").strip()
    email = input("Email: ").strip()
    address = input("Address: ").strip()

    success, result = execute_commit(
        "INSERT INTO suppliers (supplier_name, contact_person, phone, email, address) VALUES (?, ?, ?, ?, ?)",
        (name, contact, phone, email, address),
    )
    if success:
        print(f"[OK] Supplier added successfully (ID: {result}).")
        export_table_to_json("suppliers")
    else:
        print(f"[ERROR] {result}")


def view_suppliers():
    """View all suppliers."""
    print("\n--- All Suppliers ---")
    rows = execute_query(
        "SELECT * FROM suppliers ORDER BY supplier_id",
        fetch_all=True,
    )
    if not rows:
        print("[INFO] No suppliers found.")
        return

    print(f"{'ID':<5} {'Name':<20} {'Contact':<15} {'Phone':<15} {'Email':<25} {'Address':<25}")
    print("-" * 110)
    for row in rows:
        print(
            f"{row['supplier_id']:<5} "
            f"{(row['supplier_name'] or ''):<20} "
            f"{(row['contact_person'] or ''):<15} "
            f"{(row['phone'] or ''):<15} "
            f"{(row['email'] or ''):<25} "
            f"{(row['address'] or ''):<25}"
        )


def search_supplier():
    """Search supplier by ID or name."""
    print("\n--- Search Supplier ---")
    term = input("Enter Supplier ID or Name: ").strip()
    if not term:
        print("[ERROR] Search term cannot be empty.")
        return

    rows = []
    if term.isdigit():
        rows = execute_query(
            "SELECT * FROM suppliers WHERE supplier_id = ?",
            (int(term),),
            fetch_all=True,
        )
    if not rows:
        rows = execute_query(
            "SELECT * FROM suppliers WHERE supplier_name LIKE ?",
            (f"%{term}%",),
            fetch_all=True,
        )

    if not rows:
        print(f"[INFO] No supplier found matching '{term}'.")
        return

    print(f"{'ID':<5} {'Name':<20} {'Contact':<15} {'Phone':<15} {'Email':<25} {'Address':<25}")
    print("-" * 110)
    for row in rows:
        print(
            f"{row['supplier_id']:<5} "
            f"{(row['supplier_name'] or ''):<20} "
            f"{(row['contact_person'] or ''):<15} "
            f"{(row['phone'] or ''):<15} "
            f"{(row['email'] or ''):<25} "
            f"{(row['address'] or ''):<25}"
        )


def update_supplier():
    """Update an existing supplier."""
    print("\n--- Update Supplier ---")
    sup_id = input("Enter Supplier ID to update: ").strip()
    if not sup_id.isdigit():
        print("[ERROR] Invalid ID.")
        return

    existing = execute_query(
        "SELECT * FROM suppliers WHERE supplier_id = ?",
        (int(sup_id),),
        fetch_one=True,
    )
    if not existing:
        print(f"[ERROR] Supplier ID {sup_id} not found.")
        return

    print(f"Current Name: {existing['supplier_name']}")
    new_name = input("New Name (leave blank to keep): ").strip() or existing["supplier_name"]
    new_contact = input(f"New Contact (current: {existing['contact_person'] or ''}): ").strip() or existing["contact_person"]
    new_phone = input(f"New Phone (current: {existing['phone'] or ''}): ").strip() or existing["phone"]
    new_email = input(f"New Email (current: {existing['email'] or ''}): ").strip() or existing["email"]
    new_address = input(f"New Address (current: {existing['address'] or ''}): ").strip() or existing["address"]

    success, result = execute_commit(
        """UPDATE suppliers 
           SET supplier_name = ?, contact_person = ?, phone = ?, email = ?, address = ?
           WHERE supplier_id = ?""",
        (new_name, new_contact, new_phone, new_email, new_address, int(sup_id)),
    )
    if success:
        print("[OK] Supplier updated successfully.")
        export_table_to_json("suppliers")
    else:
        print(f"[ERROR] {result}")


def delete_supplier():
    """Delete a supplier only if not referenced by products or purchases."""
    print("\n--- Delete Supplier ---")
    sup_id = input("Enter Supplier ID to delete: ").strip()
    if not sup_id.isdigit():
        print("[ERROR] Invalid ID.")
        return

    existing = execute_query(
        "SELECT * FROM suppliers WHERE supplier_id = ?",
        (int(sup_id),),
        fetch_one=True,
    )
    if not existing:
        print(f"[ERROR] Supplier ID {sup_id} not found.")
        return

    # FK check 1: products
    products = execute_query(
        "SELECT COUNT(*) AS cnt FROM products WHERE supplier_id = ?",
        (int(sup_id),),
        fetch_one=True,
    )
    if products and products["cnt"] > 0:
        print(f"[ERROR] Cannot delete. {products['cnt']} product(s) reference this supplier.")
        return

    # FK check 2: purchases
    purchases = execute_query(
        "SELECT COUNT(*) AS cnt FROM purchases WHERE supplier_id = ?",
        (int(sup_id),),
        fetch_one=True,
    )
    if purchases and purchases["cnt"] > 0:
        print(f"[ERROR] Cannot delete. {purchases['cnt']} purchase(s) reference this supplier.")
        return

    success, result = execute_commit(
        "DELETE FROM suppliers WHERE supplier_id = ?",
        (int(sup_id),),
    )
    if success:
        print("[OK] Supplier deleted successfully.")
        export_table_to_json("suppliers")
    else:
        print(f"[ERROR] {result}")


def supplier_menu():
    """Display supplier management submenu."""
    while True:
        print("\n" + "=" * 40)
        print("SUPPLIER MANAGEMENT")
        print("=" * 40)
        print("1. Add Supplier")
        print("2. View All Suppliers")
        print("3. Search Supplier")
        print("4. Update Supplier")
        print("5. Delete Supplier")
        print("6. Back to Main Menu")
        print("=" * 40)

        choice = input("Enter choice (1-6): ").strip()

        if choice == "1":
            add_supplier()
        elif choice == "2":
            view_suppliers()
        elif choice == "3":
            search_supplier()
        elif choice == "4":
            update_supplier()
        elif choice == "5":
            delete_supplier()
        elif choice == "6":
            break
        else:
            print("[ERROR] Invalid choice. Please try again.")