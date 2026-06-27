def serve():
    yield "hello"
    yield "hi"
    yield "bye"

stall= serve()
# # print(next(stall))    
# # print(next(stall))    
# # print(next(stall))    

for greet in stall:
    print(greet)