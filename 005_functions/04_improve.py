def calculate_bill(cups,price_per_cup):
    bill= cups*price_per_cup
    return bill

bill =calculate_bill(3,200)
print(f"total bill is {bill}")