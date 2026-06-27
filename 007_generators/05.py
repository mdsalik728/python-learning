from functools import wraps

def log_activity(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        print(func.__name__)
        print("calling")
        result = func(*args,**kwargs)
        print("done")  
        return result    
    return wrapper

@log_activity
def ch(type):
    print(f"Brewing {type} chai")
    return 5

print(ch("masala"))