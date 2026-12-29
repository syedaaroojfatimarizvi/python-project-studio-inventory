"""
Category Service.
Handles all CRUD operations for categories.
"""

from database.db_connection import execute_query, execute_commit
from services.json_export_service import export_table_to_json


def add_category():
    """Add a new category."""
    print("\n--- Add Category ---")
    name = input("Category Name: ").strip()
    if not name:
        print("[ERROR] Category name cannot be empty.")
        return

    description = input("Description: ").strip()

    # Check duplicate name
    existing = execute_query(
        "SELECT category_id FROM categories WHERE category_name = ?",
        (name,),
        fetch_one=True,
    )
    if existing:
        print(f"[ERROR] Category '{name}' already exists (ID: {existing['category_id']}).")
        return

    success, result = execute_commit(
        "INSERT INTO categories (category_name, description) VALUES (?, ?)",
        (name, description),
    )
    if success:
        print(f"[OK] Category added successfully (ID: {result}).")
        export_table_to_json("categories")
    else:
        print(f"[ERROR] {result}")


def view_categories():
    """View all categories."""
    print("\n--- All Categories ---")
    rows = execute_query(
        "SELECT category_id, category_name, description FROM categories ORDER BY category_id",
        fetch_all=True,
    )
    if not rows:
        print("[INFO] No categories found.")
        return

    print(f"{'ID':<5} {'Name':<25} {'Description':<40}")
    print("-" * 75)
    for row in rows:
        desc = row["description"] or ""
        print(f"{row['category_id']:<5} {row['category_name']:<25} {desc:<40}")


def search_category():
    """Search category by ID or name."""
    print("\n--- Search Category ---")
    term = input("Enter Category ID or Name: ").strip()
    if not term:
        print("[ERROR] Search term cannot be empty.")
        return

    # Try by ID first if numeric
    rows = []
    if term.isdigit():
        rows = execute_query(
            "SELECT * FROM categories WHERE category_id = ?",
            (int(term),),
            fetch_all=True,
        )
    if not rows:
        rows = execute_query(
            "SELECT * FROM categories WHERE category_name LIKE ?",
            (f"%{term}%",),
            fetch_all=True,
        )

    if not rows:
        print(f"[INFO] No category found matching '{term}'.")
        return

    print(f"{'ID':<5} {'Name':<25} {'Description':<40}")
    print("-" * 75)
    for row in rows:
        print(f"{row['category_id']:<5} {row['category_name']:<25} {(row['description'] or ''):<40}")


def update_category():
    """Update an existing category."""
    print("\n--- Update Category ---")
    cat_id = input("Enter Category ID to update: ").strip()
    if not cat_id.isdigit():
        print("[ERROR] Invalid ID.")
        return

    existing = execute_query(
        "SELECT * FROM categories WHERE category_id = ?",
        (int(cat_id),),
        fetch_one=True,
    )
    if not existing:
        print(f"[ERROR] Category ID {cat_id} not found.")
        return

    print(f"Current Name: {existing['category_name']}")
    new_name = input("New Name (leave blank to keep): ").strip() or existing["category_name"]
    print(f"Current Description: {existing['description'] or ''}")
    new_desc = input("New Description (leave blank to keep): ").strip() or existing["description"]

    success, result = execute_commit(
        "UPDATE categories SET category_name = ?, description = ? WHERE category_id = ?",
        (new_name, new_desc, int(cat_id)),
    )
    if success:
        print("[OK] Category updated successfully.")
        export_table_to_json("categories")
    else:
        print(f"[ERROR] {result}")


def delete_category():
    """Delete a category only if no products are associated with it."""
    print("\n--- Delete Category ---")
    cat_id = input("Enter Category ID to delete: ").strip()
    if not cat_id.isdigit():
        print("[ERROR] Invalid ID.")
        return

    existing = execute_query(
        "SELECT * FROM categories WHERE category_id = ?",
        (int(cat_id),),
        fetch_one=True,
    )
    if not existing:
        print(f"[ERROR] Category ID {cat_id} not found.")
        return

    # FK check: any products using this category?
    products = execute_query(
        "SELECT COUNT(*) AS cnt FROM products WHERE category_id = ?",
        (int(cat_id),),
        fetch_one=True,
    )
    if products and products["cnt"] > 0:
        print(f"[ERROR] Cannot delete. {products['cnt']} product(s) are associated with this category.")
        return

    success, result = execute_commit(
        "DELETE FROM categories WHERE category_id = ?",
        (int(cat_id),),
    )
    if success:
        print("[OK] Category deleted successfully.")
        export_table_to_json("categories")
    else:
        print(f"[ERROR] {result}")


def category_menu():
    """Display category management submenu."""
    while True:
        print("\n" + "=" * 40)
        print("CATEGORY MANAGEMENT")
        print("=" * 40)
        print("1. Add Category")
        print("2. View All Categories")
        print("3. Search Category")
        print("4. Update Category")
        print("5. Delete Category")
        print("6. Back to Main Menu")
        print("=" * 40)

        choice = input("Enter choice (1-6): ").strip()

        if choice == "1":
            add_category()
        elif choice == "2":
            view_categories()
        elif choice == "3":
            search_category()
        elif choice == "4":
            update_category()
        elif choice == "5":
            delete_category()
        elif choice == "6":
            break
        else:
            print("[ERROR] Invalid choice. Please try again.")