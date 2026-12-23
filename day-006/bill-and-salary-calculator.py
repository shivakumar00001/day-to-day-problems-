# Day 6 of 210 | Week 1: Python basics
# Project: Bill and salary calculator
# Topic: Bill and salary calculator
# Tool: Python in Colab or VS Code
# Date: 2026-12-23

# ==================================
# BILL AND SALARY CALCULATOR
# ==================================

print("================================")
print("     BILL AND SALARY CALCULATOR")
print("================================")

# PART 1: BILL CALCULATOR

print("\n--- BILL CALCULATOR ---")

bill = float(input("Enter total bill amount: ₹"))
people = int(input("Enter number of people: "))

if bill >= 0 and people > 0:

    individual_share = bill / people

    print("\n----- BILL DETAILS -----")
    print("Total Bill: ₹", bill)
    print("Number of People:", people)
    print("Each Person Must Pay: ₹", round(individual_share, 2))

else:
    print("Invalid bill amount or number of people!")


# PART 2: SALARY CALCULATOR

print("\n--- SALARY CALCULATOR ---")

employee_name = input("Enter employee name: ")
basic_salary = float(input("Enter monthly basic salary: ₹"))

if basic_salary >= 0:

    # Calculate allowances
    hra = basic_salary * 0.20
    da = basic_salary * 0.10

    # Calculate monthly salary
    total_salary = basic_salary + hra + da

    # Calculate annual salary
    annual_salary = total_salary * 12

    # Display salary details
    print("\n----- SALARY DETAILS -----")

    print("Employee Name:", employee_name)
    print("Basic Salary: ₹", round(basic_salary, 2))
    print("HRA (20%): ₹", round(hra, 2))
    print("DA (10%): ₹", round(da, 2))
    print("Total Monthly Salary: ₹", round(total_salary, 2))
    print("Annual Salary: ₹", round(annual_salary, 2))

else:
    print("Invalid salary amount!")

print("\n================================")
print("       CALCULATION COMPLETED")
print("================================")

# ----- notes and output -----
# Output:
# ================================
#      BILL AND SALARY CALCULATOR
# ================================
# 
# --- BILL CALCULATOR ---
# Enter total bill amount: ₹3000
# Enter number of people: 3
# 
# ----- BILL DETAILS -----
# Total Bill: ₹ 3000.0
# Number of People: 3
# Each Person Must Pay: ₹ 1000.0
# 
# --- SALARY CALCULATOR ---
# Enter employee name: shiva
# Enter monthly basic salary: ₹30000
# 
# ----- SALARY DETAILS -----
# Employee Name: shiva
# Basic Salary: ₹ 30000.0
# HRA (20%): ₹ 6000.0
# DA (10%): ₹ 3000.0
# Total Monthly Salary: ₹ 39000.0
# Annual Salary: ₹ 468000.0
# 
# ================================
#        CALCULATION COMPLETED
# ================================
# 
