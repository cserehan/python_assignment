# Employee Tables using Pandas

import pandas as pd

# First Table
data1 = {
    "EMPNO": ["E101", "E102", "E103", "E105", "E106"],
    "EMP_NAME": ["Vivek", "Vishal", "Priyal", "Shrushti", "Pranay"],
    "DEPT_NAME": ["R&D", "Marketing", "Product Development", "Product Development", "Product Development"],
    "SALARY": [145000, 90000, 120000, 80000, 100000],
    "DOJ": ["11-JUNE-2019", "15-MAR-2012", "20-JULY-2018", "19-SEPT-2019", "22-OCT-2018"],
    "BRANCH": ["Nagpur", "Pune", "Bangalore", "Nagpur", "Mumbai"]
}

df1 = pd.DataFrame(data1)

# Second Table
data2 = {
    "EMPNO": ["E101", "E102", "E103", "E105", "E106"],
    "EMP_NAME": ["Vivek", "Vishal", "Priyal", "Shrushti", "Pranay"],
    "DESIGNATION": ["Project Manager", "Sales Manager", "Design Architect", "Software Developer", "Project Lead"]
}

df2 = pd.DataFrame(data2)

# Merge Tables
merged_df = pd.merge(df1, df2, on=["EMPNO", "EMP_NAME"])

# Display Tables
print("\n--- Employee Table 1 ---")
print(df1)

print("\n--- Employee Table 2 ---")
print(df2)

print("\n--- Merged Employee Table ---")
print(merged_df)