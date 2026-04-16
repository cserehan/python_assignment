"""LA 1: Import sales data of a Cosmetic Company. Analyze it through following ways with visualization using
Matplotlib:
a) Read the total profit of all the months and visualize it using a Line Plot.
b) Read all product sales data and show it using a Multiline Plot.
c) Read face cream and face wash product sales data and show it
using the Bar chart.
d) Calculate total sale data for last year for each product and show it using a Pie chart."""

# Cosmetic Company Sales Analysis using Matplotlib

import pandas as pd
import matplotlib.pyplot as plt

# Read dataset
df = pd.read_csv("sales_data.csv")

# a) Total profit line plot
plt.figure()
plt.plot(df['month_number'], df['total_profit'], marker='o')
plt.title("Total Profit per Month")
plt.xlabel("Month")
plt.ylabel("Total Profit")
plt.show()

# b) Multiline plot for all product sales
plt.figure()
for col in df.columns[1:-1]:  # assuming first is month_number and last is total_profit
    if col != 'total_profit':
        plt.plot(df['month_number'], df[col], marker='o', label=col)

plt.title("Product Sales per Month")
plt.xlabel("Month")
plt.ylabel("Units Sold")
plt.legend()
plt.show()

# c) Bar chart for face cream and face wash
plt.figure()
x = df['month_number']
plt.bar(x - 0.2, df['facecream'], width=0.4, label='Face Cream')
plt.bar(x + 0.2, df['facewash'], width=0.4, label='Face Wash')

plt.title("Face Cream vs Face Wash Sales")
plt.xlabel("Month")
plt.ylabel("Units Sold")
plt.legend()
plt.show()

# d) Pie chart for total yearly sales per product
sales_cols = [col for col in df.columns if col not in ['month_number', 'total_profit']]
total_sales = df[sales_cols].sum()

plt.figure()
plt.pie(total_sales, labels=sales_cols, autopct='%1.1f%%')
plt.title("Total Sales Distribution (Yearly)")
plt.show()