inputs=["small","large","medium"]
print("sizes available",inputs)
while( (size:=input("Enter size: ")) not in inputs):
    print(f"sorry {size} not in available size")
