"""Create a console-based application to manage a list of students (add, view, update, delete students).Implement search
functionality to find students by name or ID.
LA 2:- Develop an application that asks the user to enter a list of item numbers of an Inventory Shop. Perform the
following operations:
a) Print the total number of items in the list.
b) Print the item number of last item in the list.
c) Print the list of items in sorted order.
d) Print Yes if the list contains an item number 515 and No otherwise.
e) Add two item numbers 121, 321 to the list and sort and print the updated list.
"""
# =========================
# Student Management System
# =========================

students = []

def add_student():
    sid = input("Enter ID: ")
    name = input("Enter Name: ")
    dept = input("Enter Department: ")
    students.append({"id": sid, "name": name, "dept": dept})
    print("Student added.")

def view_students():
    if not students:
        print("No students found.")
    else:
        for s in students:
            print(s["id"], s["name"], s["dept"])

def update_student():
    sid = input("Enter ID to update: ")
    for s in students:
        if s["id"] == sid:
            s["name"] = input("Enter new name: ")
            s["dept"] = input("Enter new department: ")
            print("Updated.")
            return
    print("Student not found.")

def delete_student():
    sid = input("Enter ID to delete: ")
    for s in students:
        if s["id"] == sid:
            students.remove(s)
            print("Deleted.")
            return
    print("Student not found.")

def search_student():
    ch = input("Search by (1-ID / 2-Name): ")
    if ch == "1":
        sid = input("Enter ID: ")
        for s in students:
            if s["id"] == sid:
                print(s)
                return
    elif ch == "2":
        name = input("Enter Name: ")
        for s in students:
            if s["name"].lower() == name.lower():
                print(s)
                return
    print("Not found.")

while True:
    print("\n1.Add 2.View 3.Update 4.Delete 5.Search 6.Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        update_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        search_student()
    elif choice == "6":
        break
    else:
        print("Invalid choice")


# =========================
# Inventory Shop Program
# =========================

items = list(map(int, input("\nEnter item numbers (space separated): ").split()))

# a)
print("Total items:", len(items))

# b)
if items:
    print("Last item:", items[-1])

# c)
print("Sorted list:", sorted(items))

# d)
print("Yes" if 515 in items else "No")

# e)
items.extend([121, 321])
items.sort()
print("Updated list:", items)