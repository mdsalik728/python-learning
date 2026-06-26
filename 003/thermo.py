device=input("enter device status: ").lower()\

if device=="active":
    
    temp=int(input("enter temperature: "))
    if temp>35:
        print("High temperature alert!!")
    else:
        print("temperature normal")
else:
    print("device is offline")