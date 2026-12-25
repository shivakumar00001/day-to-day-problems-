# Day 7 of 210 | Week 1: Python basics
# Project: Rebuild your weakest project of the week from scratch, no peeking
# Topic: Variables and operators quiz
# Tool: Python in Colab or VS Code
# Date: 2026-12-25

# =====================================
# BILL SPLITTER WITH TIP CALCULATOR
# =====================================

print("===== BILL SPLITTER =====")

# STEP 1: Get bill amount
bill = float(input("Bill amount: "))

# STEP 2: Get tip percentage
tip_percent = int(input("Tip percent: "))

# STEP 3: Get number of people
people = int(input("People: "))


# STEP 4: Calculate tip
tip = bill * tip_percent / 100


# STEP 5: Calculate total bill
total = bill + tip


# STEP 6: Calculate each person's share
each = total / people


# STEP 7: Calculate whole dollars and leftovers
whole_total = int(total)

whole_each = whole_total // people

left_over = whole_total % people


# STEP 8: Display final report

print("\n===== BILL REPORT =====")

print(f"Bill: {bill:.2f}")
print(f"Tip ({tip_percent}%): {tip:.2f}")
print(f"Total: {total:.2f}")
print(f"People: {people}")
print(f"Each pays: {each:.2f}")
print(f"Whole dollars each: {whole_each}")
print(f"Dollars left over: {left_over}")

print("=======================")

# ----- notes and output -----
# Output:
# ===== BILL SPLITTER =====
# Bill amount: 250
# Tip percent: 45
# People: 295
# 
# ===== BILL REPORT =====
# Bill: 250.00
# Tip (45%): 112.50
# Total: 362.50
# People: 295
# Each pays: 1.23
# Whole dollars each: 1
# Dollars left over: 67
# =======================
# 
