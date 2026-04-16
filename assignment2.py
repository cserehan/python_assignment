"""Construct a program to store the following details of a Vendor of a Shop.
a) Name of vendor
b) Year of association
c) Contact number
d) eMail ID
Read the details of monthly purchases from Vendor and generate a Annual Purchase/Billing report. """

# Vendor Details and Annual Billing Program

# Taking Vendor Details
name = input("Enter Vendor Name: ")
year = int(input("Enter Year of Association: "))
contact = input("Enter Contact Number: ")
email = input("Enter Email ID: ")

# List to store monthly purchases
monthly_purchases = []

print("\nEnter Monthly Purchases:")
for i in range(1, 13):
    amount = float(input(f"Month {i} Purchase Amount: "))
    monthly_purchases.append(amount)

# Calculations
total_purchase = sum(monthly_purchases)
average_purchase = total_purchase / 12

# Finding highest and lowest purchase
highest = max(monthly_purchases)
lowest = min(monthly_purchases)

# Displaying Report
print("\n========== Vendor Annual Report ==========")
print("Vendor Name:", name)
print("Year of Association:", year)
print("Contact Number:", contact)
print("Email ID:", email)

print("\nMonthly Purchases:")
for i in range(12):
    print(f"Month {i+1}: {monthly_purchases[i]}")

print("\nTotal Annual Purchase:", total_purchase)
print("Average Monthly Purchase:", average_purchase)
print("Highest Monthly Purchase:", highest)
print("Lowest Monthly Purchase:", lowest)
print("=========================================")