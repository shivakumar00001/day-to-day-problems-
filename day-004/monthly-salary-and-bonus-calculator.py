# Day 4 of 210 | Week 1: Python basics
# Project: Monthly salary and bonus calculator
# Topic: Arithmetic operators
# Tool: Python in Colab or VS Code
# Date: 2026-12-21

# Employee Salary Calculator

# Step 1: Get employee details
salary = int(input("Enter monthly salary: "))
bonus_percent = int(input("Enter bonus percentage: "))
tax_percent = int(input("Enter tax percentage: "))

# Step 2: Calculate bonus
bonus = salary * bonus_percent / 100

# Step 3: Calculate gross salary
gross = salary + bonus

print("\n----- Salary Details -----")
print("Monthly Salary:", salary)
print("Bonus:", bonus)
print("Gross Pay:", gross)

# Step 4: Calculate tax
tax = gross * tax_percent / 100

# Step 5: Calculate net salary
net = gross - tax

print("Tax Deduction:", tax)
print("Net Salary:", net)

# Step 6: Calculate yearly net salary
yearly = net * 12
print("Yearly Net Salary:", yearly)

# Step 7: Calculate weekly salary (4 weeks)
weekly = net // 4
print("Weekly Pay (4 weeks):", weekly)

# Step 8: Calculate remaining amount
left_over = net % 4
print("Remaining Amount:", left_over)

print("--------------------------")

# ----- notes and output -----
# Output:
# Enter monthly salary: 45000
# Enter bonus percentage: 15
# Enter tax percentage: 9
# 
# ----- Salary Details -----
# Monthly Salary: 45000
# Bonus: 6750.0
# Gross Pay: 51750.0
# Tax Deduction: 4657.5
# Net Salary: 47092.5
# Yearly Net Salary: 565110.0
# Weekly Pay (4 weeks): 11773.0
# Remaining Amount: 0.5
# --------------------------
# 
