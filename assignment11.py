"""Develop an application which asks the user to enter a string and prints its statistics as:
a) Number of Vowels
b) Number of Consonants
c) Number of Spaces
d) Number of Lowercase Letters
"""

# Prices Tuple Program

# Input prices
prices = tuple(map(int, input("Enter prices (space separated): ").split()))

# a) Total number of items
print("Total items sold:", len(prices))

# b) Cheapest item
print("Cheapest item price:", min(prices))

# c) Costliest item
max_price = max(prices)
print("Costliest item price:", max_price)

# d) Ascending order
print("Prices in ascending order:", tuple(sorted(prices)))

# e) Number of costliest items
count_max = prices.count(max_price)
print("Number of costliest items sold:", count_max)