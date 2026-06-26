chai="ginger"
def add_vat(price,vat_rate):
    chai="lemon"
    def inside():
        
        def g():
            nonlocal chai
            chai="yes"
        g()
        
    inside()
    print(chai)  
    return price*(vat_rate/100) + price


orders=[100,150,200]
for price in orders:
    final_amount= add_vat(price,10)
    print(f"The original amount is : {price} and the final amount is: {final_amount}")
print("Global chai",chai)