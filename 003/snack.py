snack=input("Enter your preferred snack: ").lower()
print(f"user said {snack}")
if snack=="cookie" or snack=="samosa":
    print("order coming up")
else:
    print("we only serve samosa and cookie")