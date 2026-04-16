"""Create a Panda Dataframe script by reading a file "books.csv". The "books.csv" contains information regarding
the books such as title, name of author, edition, publication year and publishing house, price. Create an
application to perform the following operations:
a) Print the complete report of books in a Tabular form.
b) Print the list of available books of a gievn author
c) Print the list of available books of a given publishing house
d) Print the Titles of cheapest & costliest book avaialble
e) Print the list by sorting based on the year of publication"""


# Pandas DataFrame Operations on books.csv

import pandas as pd

# Read CSV file
df = pd.read_csv("books.csv")

# a) Print complete report
print("\n--- Complete Book Report ---")
print(df)

# b) Books by given author
author = input("\nEnter author name: ")
print("\nBooks by author:")
print(df[df['author'] == author])

# c) Books by given publishing house
publisher = input("\nEnter publishing house: ")
print("\nBooks by publishing house:")
print(df[df['publishing_house'] == publisher])

# d) Cheapest & Costliest book titles
min_price = df['price'].min()
max_price = df['price'].max()

print("\nCheapest Book:")
print(df[df['price'] == min_price]['title'])

print("\nCostliest Book:")
print(df[df['price'] == max_price]['title'])

# e) Sort by publication year
print("\nBooks sorted by publication year:")
print(df.sort_values(by='publication_year'))