"""Create a program to store the Prices of sold items on a particular day of a shop in a Tuple.
Perform the following operations:
a) Print the total number of items sold
b) Print the price of cheapest item sold
c) Print the price of costliest item sold
d) Print the price list in ascending order
e) Print the number of costliest items sold on the day"""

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