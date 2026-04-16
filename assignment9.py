"""Develop a program that asks the user to enter a series of integers and store them ina Tuple.
Develop a program that asks the user to enter a series of integers and store them in a Tuple. Perform the following:
a) Print the total number of items in the Tuple.
b) Print the last item in the Tuple.
c) Print the Tuple elements in reverse order.
d) Print Yes if the Tuple contains an integer 5 and No otherwise.
e) Remove the first and last items from the Tuple, sort the remaining items, and print the result."""

# Tuple Operations Program

# Input integers and store in tuple
t = tuple(map(int, input("Enter integers (space separated): ").split()))

# a) Total number of items
print("Total items:", len(t))

# b) Last item
if t:
    print("Last item:", t[-1])

# c) Reverse order
print("Reversed tuple:", t[::-1])

# d) Check for 5
print("Yes" if 5 in t else "No")

# e) Remove first and last, sort remaining
if len(t) > 2:
    new_t = t[1:-1]
    sorted_t = tuple(sorted(new_t))
    print("Updated tuple:", sorted_t)
else:
    print("Not enough elements to perform operation")