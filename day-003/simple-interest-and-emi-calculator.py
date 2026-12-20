# Day 3 of 210 | Week 1: Python basics
# Project: Simple interest and EMI calculator
# Topic: Input and output
# Tool: Python in Colab or VS Code
# Date: 2026-12-20

print("Simple Interest and EMI Calculator")

# Step 1: Get input from the user
principal = float(input("Enter loan amount: "))
rate = float(input("Enter yearly interest rate in percent: "))
years = float(input("Enter number of years: "))

# Step 2: Calculate Simple Interest
simple_interest = principal * rate * years / 100

total_simple = principal + simple_interest

# Step 3: Convert yearly interest rate into monthly rate
monthly_rate = rate / 12 / 100

# Step 4: Calculate total number of months
months = years * 12

# Step 5: Calculate EMI
growth = (1 + monthly_rate) ** months

emi = principal * monthly_rate * growth / (growth - 1)

# Step 6: Calculate total EMI payment
total_emi = emi * months

# Step 7: Calculate extra amount paid
extra = total_emi - principal

# Step 8: Display final results
print()

print("Simple interest")
print(f"Interest: {simple_interest:.2f}")
print(f"Total with simple interest: {total_simple:.2f}")

print()

print("EMI (equal monthly payment)")
print(f"Monthly EMI: {emi:.2f}")
print(f"Total with EMI: {total_emi:.2f}")
print(f"Extra paid over the loan: {extra:.2f}")

# ----- notes and output -----
# Output:
# Simple Interest and EMI Calculator
# Enter loan amount: 120000
# Enter yearly interest rate in percent: 12
# Enter number of years: 25
# 
# Simple interest
# Interest: 360000.00
# Total with simple interest: 480000.00
# 
# EMI (equal monthly payment)
# Monthly EMI: 1263.87
# Total with EMI: 379160.69
# Extra paid over the loan: 259160.69
# 
