def local():
    yield "masala chai"

def imported():
    yield "matcha"

def full():
    yield from local()
    yield from imported()

for chai in full():
    print(chai)

def chai_stall():
    try:
        while True:
            order=yield "waiting"
    except:
        print("no more orders")

st=chai_stall()
print(next(st))
st.close()