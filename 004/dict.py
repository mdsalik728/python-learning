users = [
    {"id":1,"total":2000,"coupon":"P20"},
    {"id":2,"total":1000,"coupon":"F200"},
    {"id":3,"total":200,"coupon":"P50"},
    
]
discounts={
    "P20":(0.2,0),
    "F200":(0,200),
    "P50":(0.5,0)
}

for user in users:
    percent,fixed=discounts.get(user["coupon"],(0,0))
    discount= user["total"]*percent+fixed
    print(f"{user["id"]} paid {user["total"]} and got discount of {discount}")
                                