#Tuples
tup=("elaichi","sugar","salt")
(v1,v2,v3)=tup
print(v1)
print(v3)
print(v2)
v1,v2=v2,v1
print(v1+"   --->v1")
print("v2--->"+v2)

#membership
print("is elaichi avaialble in tuple?"+ str("elaichi"in tup))
print(f"IS elaichi in tuple? {'elaichi' in tup}")