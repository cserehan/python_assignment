"""Construct a program to store the information of an employee such as name, employee ID, department and generate
the salary as per the following conditions:
(i) DA is 92% of Basic Salary
(ii) HRA is 58% of Basic Salary
(iii) TA is 30% of Basic Salary
(iv) LIC is deducted: Rs. 500 every month."""

# Employee Salary Program

# Taking input from user
name = input("Enter Employee Name: ")
emp_id = input("Enter Employee ID: ")
department = input("Enter Department: ")
basic_salary = float(input("Enter Basic Salary: "))

# Calculations
DA = 0.92 * basic_salary      # 92% of Basic Salary
HRA = 0.58 * basic_salary     # 58% of Basic Salary
TA = 0.30 * basic_salary      # 30% of Basic Salary
LIC = 500                     # Fixed deduction

# Gross Salary
gross_salary = basic_salary + DA + HRA + TA

# Net Salary
net_salary = gross_salary - LIC

# Displaying Output
print("\n----- Employee Details -----")
print("Name:", name)
print("Employee ID:", emp_id)
print("Department:", department)

print("\n----- Salary Details -----")
print("Basic Salary:", basic_salary)
print("DA (92%):", DA)
print("HRA (58%):", HRA)
print("TA (30%):", TA)
print("LIC Deduction:", LIC)

print("\nGross Salary:", gross_salary)
print("Net Salary:", net_salary)