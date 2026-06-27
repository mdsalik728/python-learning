def refill():
    count=1
    while True:
        yield f"refill #{count}"
        count+=1
re=refill()
for _ in range (5):
    print(next(re))
r=refill()
for j in range(3):
    print(next(r))