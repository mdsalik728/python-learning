amount=int(input("enter the order amount: "))
fee= 0 if amount>300 else 30 #ternary operator
print(f"fee is {fee}")