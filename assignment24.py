# Inventory and Supplier Tables using Pandas

import pandas as pd

# Item Table
items_data = {
    "ITEM_ID": ["C101", "C102", "C103", "C104", "C105"],
    "ITEM_NAME": ["Denim Jeans", "Cotton Shirt", "Silk Saree", "Woolen Sweater", "Sports T-Shirt"],
    "CATEGORY": ["Bottomwear", "Topwear", "Ethnicwear", "Winterwear", "Active Wear"],
    "PRICE": [1500, 1200, 5000, 2000, 800],
    "STOCK": [30, 50, 20, 15, 60],
    "SUPPLIER": ["Levi's", "Raymond", "Fabindia", "Spark", "Nike"]
}

df_items = pd.DataFrame(items_data)

# Supplier Table
supplier_data = {
    "SUPPLIER_ID": ["S201", "S202", "S203", "S204", "S205"],
    "SUPPLIER_NAME": ["Levi's", "Raymond", "Fabindia", "Monte Carlo", "Nike"],
    "CONTACT": ["9876543210", "9123456789", "9988776655", "9345678123", "9234567890"],
    "LOCATION": ["Mumbai", "Delhi", "Bangalore", "Chandigarh", "Pune"]
}

df_suppliers = pd.DataFrame(supplier_data)

# Display all items
print("\n--- Inventory Items ---")
print(df_items)

# Display supplier details
print("\n--- Supplier Details ---")
print(df_suppliers)

# Merge items with suppliers
merged_df = pd.merge(df_items, df_suppliers, left_on="SUPPLIER", right_on="SUPPLIER_NAME", how="left")

print("\n--- Merged Inventory with Supplier Details ---")
print(merged_df)