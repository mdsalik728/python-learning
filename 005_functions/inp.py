def c(order=[]):
    order.append("salik")
    print(order)

c()
c()

def c(order=None):
    if order is None:
        order=[]
        order.append("salik")
        print(order)