<div align="center">
 
# 📦 Inventory Management System
 
**A complete menu-driven retail inventory management application built with Python, SQLite, and JSON.**
 
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![SQLite](https://img.shields.io/badge/SQLite-3-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![JSON](https://img.shields.io/badge/JSON-Data-000000?style=for-the-badge&logo=json&logoColor=white)](https://www.json.org/)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)
 
<br>
 
### 🚀 [**Live Preview**](https://syedaaroojfatimarizvi.github.io/python-project-studio-inventory/) · [**Source Code**](https://github.com/syedaaroojfatimarizvi/python-project-studio-inventory)
 
<br>
 
<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=12,20,24&height=200&section=header&text=Inventory%20Management%20System&fontSize=50&fontColor=ffffff&animation=fadeIn&fontAlignY=35" width="100%"/>
 
</div>
 
---
 
## 📸 Preview
 
<div align="center">
 
<img src="screenshots/1.png" alt="Main Menu" width="80%"/>
 
<br><br>
 
<a href="https://syedaaroojfatimarizvi.github.io/python-project-studio-inventory/">
  <img src="https://img.shields.io/badge/🚀_Live_Preview-Click_Here-8b5cf6?style=for-the-badge&logoColor=white" alt="Live Preview"/>
</a>
 
</div>
 
---
 
## 🎯 Quick Links
 
| Link | Description |
|------|-------------|
| 🚀 [**Live Preview**](https://syedaaroojfatimarizvi.github.io/python-project-studio-inventory/) | View the glassmorphism UI |
| 📂 [**Source Code**](https://github.com/syedaaroojfatimarizvi/python-project-studio-inventory) | GitHub repository |
| 🗄️ [**ER Diagram**](database_design/inventory_erd.png) | Database design |
| 📸 [**Screenshots**](screenshots/) | All 43 screenshots |
 
---
 
## 1. Project Title
**Inventory Management System** – A complete menu-driven retail inventory management application built with Python, SQLite, and JSON.
 
## 2. Project Overview
This application manages categories, suppliers, products, purchases, sales, and stock movements for a retail store. It demonstrates relational database concepts (primary keys, foreign keys, one-to-many and many-to-many relationships, referential integrity) using SQLite with JSON export for persistence.
 
## 3. System Features
 
### 📁 Category Management
<img src="https://img.shields.io/badge/-Add/View/Search/Update/Delete-8b5cf6?style=flat-square" alt="CRUD"/>
<img src="https://img.shields.io/badge/-FK_Validation-ef4444?style=flat-square" alt="FK"/>
 
- Add, view, search, update, and delete categories
- Delete only if no products are associated (FK validation)
 
### 🏭 Supplier Management
<img src="https://img.shields.io/badge/-Add/View/Search/Update/Delete-8b5cf6?style=flat-square" alt="CRUD"/>
<img src="https://img.shields.io/badge/-FK_Validation-ef4444?style=flat-square" alt="FK"/>
 
- Add, view, search, update, and delete suppliers
- Delete only if not referenced by products or purchases
 
### 📦 Product Management
<img src="https://img.shields.io/badge/-Add/View/Search/Update/Delete-8b5cf6?style=flat-square" alt="CRUD"/>
<img src="https://img.shields.io/badge/-Price_Validation-f59e0b?style=flat-square" alt="Price"/>
<img src="https://img.shields.io/badge/-Stock_Validation-10b981?style=flat-square" alt="Stock"/>
 
- Add, view, search, update, and delete products
- Assign to existing category and supplier (FK validation)
- Price and quantity validation
- Prevent deletion if transaction history exists
 
### 🛒 Purchase Management
<img src="https://img.shields.io/badge/-Multi_Item-8b5cf6?style=flat-square" alt="Multi"/>
<img src="https://img.shields.io/badge/-Stock_IN-10b981?style=flat-square" alt="Stock IN"/>
<img src="https://img.shields.io/badge/-Movement_Record-f59e0b?style=flat-square" alt="Movement"/>
 
- Create purchase with multiple items
- Auto-calculate subtotals and total
- Increase stock on confirmation
- Create IN stock movement records
- View purchase history and details
 
### 💰 Sales Management
<img src="https://img.shields.io/badge/-Stock_Check-ef4444?style=flat-square" alt="Stock Check"/>
<img src="https://img.shields.io/badge/-Receipt-8b5cf6?style=flat-square" alt="Receipt"/>
<img src="https://img.shields.io/badge/-Stock_OUT-10b981?style=flat-square" alt="Stock OUT"/>
 
- Create sale with customer name
- Stock check before processing
- Prevent sale if stock insufficient
- Deduct stock on confirmation
- Create OUT stock movement records
- Display sale receipt
 
### 📊 Stock Management
<img src="https://img.shields.io/badge/-Low_Stock-f59e0b?style=flat-square" alt="Low Stock"/>
<img src="https://img.shields.io/badge/-Out_of_Stock-ef4444?style=flat-square" alt="Out"/>
<img src="https://img.shields.io/badge/-Movement_History-8b5cf6?style=flat-square" alt="History"/>
 
- View current stock
- Manual adjustment with reason
- Low-stock detection (quantity <= reorder_level)
- Out-of-stock detection (quantity = 0)
- Movement history per product
 
### 🔗 Reports
<img src="https://img.shields.io/badge/-SQL_JOINs-8b5cf6?style=flat-square" alt="JOIN"/>
<img src="https://img.shields.io/badge/-Combined_Data-10b981?style=flat-square" alt="Combined"/>
 
- Product + Category + Supplier join
- Purchase + Supplier + Items + Products join
- Sale + Sale Items + Products join
- Product + Stock Movements join
- Relationship queries (products by category/supplier, purchases by supplier, items in sale, transactions by product)
 
### ⚡ Filtering and Sorting
<img src="https://img.shields.io/badge/-Filter_by_Category-8b5cf6?style=flat-square" alt="Filter"/>
<img src="https://img.shields.io/badge/-Filter_by_Price-f59e0b?style=flat-square" alt="Price"/>
<img src="https://img.shields.io/badge/-Sort_by_Name-10b981?style=flat-square" alt="Sort"/>
 
- Filter products by category, supplier, price range, stock status
- Filter transactions by type, product, date
- Sort products by name, price, quantity
- Sort purchases and sales by date or total
 
### 📈 Analytics
<img src="https://img.shields.io/badge/-Inventory_Report-8b5cf6?style=flat-square" alt="Inventory"/>
<img src="https://img.shields.io/badge/-Supplier_Report-10b981?style=flat-square" alt="Supplier"/>
<img src="https://img.shields.io/badge/-Sales_Report-f59e0b?style=flat-square" alt="Sales"/>
 
- Inventory report (totals, values, low/out stock, highest/lowest priced)
- Supplier report (products per supplier, purchases per supplier, highest value)
- Sales report (revenue, best-selling, highest sale, by date)
- Purchase report (expenditure, most purchased, by supplier)
 
## 4. Database Design
 
### Entities and Fields
 
| Entity | Primary Key | Foreign Keys | Other Fields |
|--------|-------------|--------------|--------------|
| Categories | category_id | – | category_name, description |
| Suppliers | supplier_id | – | supplier_name, contact_person, phone, email, address |
| Products | product_id | category_id, supplier_id | product_name, purchase_price, selling_price, quantity, reorder_level, created_date |
| Purchases | purchase_id | supplier_id | purchase_date, total_amount, status |
| Purchase Items | purchase_item_id | purchase_id, product_id | quantity, unit_cost, subtotal |
| Sales | sale_id | – | customer_name, sale_date, total_amount |
| Sale Items | sale_item_id | sale_id, product_id | quantity, unit_price, subtotal |
| Stock Movements | movement_id | product_id | movement_type, quantity, reference_id, movement_date, reason |
 
### Relationships
 
| Relationship | Type | Explanation |
|--------------|------|-------------|
| Category → Products | One-to-Many | One category contains multiple products |
| Supplier → Products | One-to-Many | One supplier supplies multiple products |
| Supplier → Purchases | One-to-Many | One supplier has multiple purchases |
| Purchase → Purchase Items | One-to-Many | One purchase contains multiple items |
| Product → Purchase Items | One-to-Many | A product appears in multiple purchases |
| Sale → Sale Items | One-to-Many | One sale contains multiple items |
| Product → Sale Items | One-to-Many | A product appears in multiple sales |
| Product → Stock Movements | One-to-Many | A product has multiple movement records |
 
**Many-to-Many:** Sales ↔ Products through Sale Items; Purchases ↔ Products through Purchase Items.
 
### SQL Implementation
 
This project uses **SQLite** (built-in Python SQL database) as the primary storage engine. All relational database concepts are implemented using SQL:
 
| SQL Concept | Implementation |
|-------------|----------------|
| Tables | 8 tables via `database/schema.sql` |
| Primary Keys | `INTEGER PRIMARY KEY AUTOINCREMENT` |
| Foreign Keys | `FOREIGN KEY (...) REFERENCES ...` |
| Constraints | `NOT NULL`, `UNIQUE`, `CHECK` |
| JOINs | `LEFT JOIN` for combined reports |
| Filtering | `WHERE` clauses |
| Sorting | `ORDER BY` |
| Aggregation | `COUNT()`, `SUM()`, `GROUP BY` |
| Transactions | `COMMIT` / `ROLLBACK` |
| FK Enforcement | `PRAGMA foreign_keys = ON` |
 
**Example JOIN query:**
```sql
SELECT p.product_name, c.category_name, s.supplier_name
FROM products p
LEFT JOIN categories c ON p.category_id = c.category_id
LEFT JOIN suppliers s ON p.supplier_id = s.supplier_id;
```
 
### ER Diagram
 
![ER Diagram](database_design/inventory_erd.png)
 
## 5. Join Operations
 
Related records are combined using SQL JOINs. Examples:
 
```sql
-- Product + Category + Supplier
SELECT p.product_id, p.product_name, c.category_name, s.supplier_name,
       p.purchase_price, p.selling_price, p.quantity
FROM products p
LEFT JOIN categories c ON p.category_id = c.category_id
LEFT JOIN suppliers s ON p.supplier_id = s.supplier_id;
 
-- Purchase + Supplier + Items + Products
SELECT pu.purchase_id, s.supplier_name, pu.purchase_date,
       p.product_name, pi.quantity, pi.unit_cost, pi.subtotal, pu.total_amount
FROM purchases pu
LEFT JOIN suppliers s ON pu.supplier_id = s.supplier_id
LEFT JOIN purchase_items pi ON pi.purchase_id = pu.purchase_id
LEFT JOIN products p ON pi.product_id = p.product_id;
```
 
## 6. Filtering and Sorting
 
### Filtering
- Products by category and supplier
- Products by min/max selling price
- Products by stock status (available, low, out)
- Transactions by type (IN/OUT/ADJUSTMENT), product, date range
 
### Sorting
- Product name (A–Z / Z–A)
- Selling price (low-to-high / high-to-low)
- Quantity (ascending / descending)
- Purchase date, sale date, total amount
## 7. Python Concepts Used
- Variables, data types, conditions, loops
- Functions and modular structure
- String handling and input validation
- Exception handling (try/except)
- Lists, dictionaries, nested structures
- File handling (JSON)
- SQLite database operations (CRUD, JOINs, transactions)
- Referential integrity (foreign keys)
## 8. Project Structure
 
```text
python-project-studio-inventory/
├── main.py # Entry point
├── database/
│ ├── __init__.py
│ ├── db_connection.py # SQLite connection + helpers
│ ├── schema.sql # CREATE TABLE statements
│ └── inventory.db # SQLite database
├── models/ # Entity classes (optional)
├── services/
│ ├── __init__.py
│ ├── json_export_service.py
│ ├── category_service.py
│ ├── supplier_service.py
│ ├── product_service.py
│ ├── purchase_service.py
│ ├── sales_service.py
│ ├── stock_service.py
│ ├── report_service.py
│ ├── filter_service.py
│ └── analytics_service.py
├── data/ # JSON export files
├── database_design/
│ └── inventory_erd.png
├── screenshots/
├── README.md
└── .gitignore
```
 
## 9. Installation and Execution
 
### Requirements
- Python 3.10+ (SQLite is built-in)
 
### Run
```bash
cd python-project-studio-inventory
python main.py
```
 
## 10. Sample Input and Output
 
### Add Category
 
```text
Enter choice (1-10): 1
Enter choice (1-6): 1
Category Name: Electronics
Description: Electronic Items
[OK] Category added successfully (ID: 1).
```
 
### Create Purchase
 
```text
Enter choice (1-10): 4
Enter choice (1-4): 1
Supplier ID: 1
Product ID: 1
Quantity: 5
Unit Cost: 80000
Confirm purchase? (y/n): y
[OK] Purchase created successfully (ID: 1). Stock updated.
```
 
### Create Sale (with receipt)
 
```text
Enter choice (1-10): 5
Enter choice (1-4): 1
Customer Name: Ahmed Ali
Product ID: 1
Quantity: 2
Confirm sale? (y/n): y
[OK] Sale created successfully (ID: 1). Stock updated.
```
 
## 11. Screenshots
 
| # | Description |
|---|-------------|
| ![1](screenshots/1.png) | Main application menu |
| ![2](screenshots/2.png) | Category management |
| ![3](screenshots/3.png) | Category view |
| ![4](screenshots/4.png) | Supplier management |
| ![5](screenshots/5.png) | Supplier view |
| ![6](screenshots/6.png) | Product management |
| ![7](screenshots/7.png) | Product view with category and supplier |
| ![8](screenshots/8.png) | Product search |
| ![9](screenshots/9.png) | Purchase creation |
| ![10](screenshots/10.png) | Purchase history |
| ![11](screenshots/11.png) | Purchase details |
| ![12](screenshots/12.png) | Sale creation |
| ![13](screenshots/13.png) | Sale receipt |
| ![14](screenshots/14.png) | Sales history |
| ![15](screenshots/15.png) | Sale details |
| ![16](screenshots/16.png) | Stock management |
| ![17](screenshots/17.png) | Stock adjustment |
| ![18](screenshots/18.png) | Low stock products |
| ![19](screenshots/19.png) | Out of stock products |
| ![20](screenshots/20.png) | Movement history |
| ![21](screenshots/21.png) | Product + Category + Supplier join |
| ![22](screenshots/22.png) | Purchase + Supplier + Items join |
| ![23](screenshots/23.png) | Sale + Sale Items + Products join |
| ![24](screenshots/24.png) | Product + Stock Movements join |
| ![25](screenshots/25.png) | Products by category |
| ![26](screenshots/26.png) | Products by supplier |
| ![27](screenshots/27.png) | Purchases by supplier |
| ![28](screenshots/28.png) | Items in sale |
| ![29](screenshots/29.png) | Transactions by product |
| ![30](screenshots/30.png) | Filter products by category/supplier |
| ![31](screenshots/31.png) | Filter products by price |
| ![32](screenshots/32.png) | Filter products by stock status |
| ![33](screenshots/33.png) | Filter transactions |
| ![34](screenshots/34.png) | Sort products |
| ![35](screenshots/35.png) | Sort purchases |
| ![36](screenshots/36.png) | Sort sales |
| ![37](screenshots/37.png) | Inventory report |
| ![38](screenshots/38.png) | Supplier report |
| ![39](screenshots/39.png) | Sales report |
| ![40](screenshots/40.png) | Purchase report |
| ![41](screenshots/41.png) | JSON categories |
| ![42](screenshots/42.png) | JSON products |
| ![43](screenshots/43.png) | JSON stock movements |
 
## 12. Testing and Test Results
 
| Test Case | Expected | Actual | Status |
|-----------|----------|--------|--------|
| Add category | Category saved | Category saved | PASS |
| Duplicate category | Error | Error | PASS |
| Delete category with products | Error (FK) | Error (FK) | PASS |
| Add product with invalid category | Error | Error | PASS |
| Purchase increases stock | Stock +qty | Stock +qty | PASS |
| Sale with insufficient stock | Error | Error | PASS |
| Sale deducts stock | Stock -qty | Stock -qty | PASS |
| Stock movement recorded | IN/OUT/ADJUSTMENT | Recorded | PASS |
| Join reports | Combined data | Combined data | PASS |
| Filter by price | Filtered list | Filtered list | PASS |
| Sort by price | Sorted list | Sorted list | PASS |
| JSON export | Files updated | Files updated | PASS |
 
## 13. Limitations and Future Improvements
 
### Limitations
- Single-user desktop application
- No authentication/login
- No graphical user interface (console-based)
- No concurrent access handling
 
### Future Improvements
- Add user authentication and roles
- Build a GUI (Tkinter/PyQt) or web interface (Flask/Django)
- Add barcode scanning
- Add export to PDF/Excel
- Add backup/restore functionality
- Add multi-warehouse support
 
## 14. Author Details
 
- **Full Name:** Syeda Arooj Fatima Rizvi
- **GitHub Username:** syedaaroojfatimarizvi
- **Email:** aroojrizvidev@gmail.com
- **GitHub Profile:** https://github.com/syedaaroojfatimarizvi
