def func():
    print("welcome")
    order=yield "yes"
    
    
    # # f=yield
    print("sent",order)
    y=yield
    # while True:
    #     print(order)
    #     order=yield


stall=func()
print(next(stall))
stall.send("salik")
stall.send("salik")
stall.close()