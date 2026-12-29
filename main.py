"""
Main entry point for Inventory Management System.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from database.db_connection import initialize_database
from services.json_export_service import export_all
from services.category_service import category_menu
from services.supplier_service import supplier_menu
from services.product_service import product_menu
from services.purchase_service import purchase_menu
from services.sales_service import sales_menu
from services.stock_service import stock_menu
from services.report_service import report_menu
from services.filter_service import filter_sort_menu
from services.analytics_service import analytics_menu


def main_menu():
    while True:
        print("\n" + "=" * 50)
        print("INVENTORY MANAGEMENT SYSTEM")
        print("=" * 50)
        print("1. Category Management")
        print("2. Supplier Management")
        print("3. Product Management")
        print("4. Purchase Management")
        print("5. Sales Management")
        print("6. Stock Management")
        print("7. Product Relationship Reports")
        print("8. Filtering and Sorting")
        print("9. Inventory Reports and Analytics")
        print("10. Exit")
        print("=" * 50)

        choice = input("Enter choice (1-10): ").strip()

        if choice == "1":
            category_menu()
        elif choice == "2":
            supplier_menu()
        elif choice == "3":
            product_menu()
        elif choice == "4":
            purchase_menu()
        elif choice == "5":
            sales_menu()
        elif choice == "6":
            stock_menu()
        elif choice == "7":
            report_menu()
        elif choice == "8":
            filter_sort_menu()
        elif choice == "9":
            analytics_menu()
        elif choice == "10":
            print("\n[OK] Exiting. Data saved. Goodbye!")
            break
        else:
            print("[ERROR] Invalid choice. Please try again.")


def main():
    initialize_database()
    export_all()
    main_menu()


if __name__ == "__main__":
    main()