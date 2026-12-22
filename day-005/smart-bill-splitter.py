# Day 5 of 210 | Week 1: Python basics
# Project: Smart bill splitter
# Topic: Comparison and logical operators
# Tool: Python in Colab or VS Code
# Date: 2026-12-22

print("===== SMART BILL SPLITTER =====")

# Step 1: Get bill amount
bill = float(input("Bill amount: "))

# Step 2: Get number of people and service rating
people = int(input("Number of people: "))
rating = int(input("Service rating (1-5): "))

# Step 3: Validate user input
rating_bad = rating < 1 or rating > 5

valid = bill > 0 and people >= 1 and not rating_bad

# Step 4: Calculate group discount
discount_rate = 0

if bill >= 100 and people >= 4:
    discount_rate = 10

# Step 5: Calculate tip percentage
if rating >= 4:
    tip_rate = 15
elif rating == 3:
    tip_rate = 10
else:
    tip_rate = 5

# Step 6: Calculate bill
if valid:

    discount = bill * discount_rate / 100

    after_discount = bill - discount

    tip = after_discount * tip_rate / 100

    total = after_discount + tip

    each = total / people

    # Step 7: Print receipt
    print("\n----- RECEIPT -----")

    print(f"Bill: {bill:.2f}")
    print(f"Discount ({discount_rate}%): {discount:.2f}")
    print(f"Tip ({tip_rate}%): {tip:.2f}")
    print(f"Total: {total:.2f}")
    print(f"Each person pays: {each:.2f}")

    print("-------------------")

# Step 8: Handle invalid input
else:
    print("Invalid input. Bill must be above 0, people at least 1, rating 1 to 5.")

# ----- notes and output -----
# Output:
# ===== SMART BILL SPLITTER =====
# Bill amount: 120
# Number of people: 4
# Service rating (1-5): 5
# 
# ----- RECEIPT -----
# Bill: 120.00
# Discount (10%): 12.00
# Tip (15%): 16.20
# Total: 124.20
# Each person pays: 31.05
# -------------------
# 
