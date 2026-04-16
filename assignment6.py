"""LA 2:- Develop an application that asks the user to enter a list of item numbers of an Inventory Shop. Perform the
following operations:
a) Print the total number of items in the list.
b) Print the item number of last item in the list.
c) Print the list of items in sorted order.
d) Print Yes if the list contains an item number 515 and No otherwise.
e) Add two item numbers 121, 321 to the list and sort and print the updated list."""

# Inventory Shop Program

items = list(map(int, input("Enter item numbers (space separated): ").split()))

# a) Total number of items
print("Total items:", len(items))

# b) Last item
if items:
    print("Last item:", items[-1])

# c) Sorted list
print("Sorted list:", sorted(items))

# d) Check for 515
if 515 in items:
    print("Yes")
else:
    print("No")

# e) Add 121 and 321, then sort
items.extend([121, 321])
items.sort()
print("Updated list:", items)