sales={2,3,4,5,6,7,8,1,6,6,6,6,6,6}
saled=[2,3,4,5,6,7,8,1,6,6,6,6,6,6]
total=sum(sale for sale in sales if sale>5)
totaled=sum(sale for sale in saled if sale>5)
print(total,"total for set")
print(totaled,"total for list")