from functools import wraps
def require_admin(func):
    @wraps(func)
    def wrapper(user_role):
        if user_role!="admin":
            print('access denied:Admins Only')
            
        else:
            return func(user_role)
    return wrapper

@require_admin
def access_tea_inventory(role):
    print("access granted")   
 
print(access_tea_inventory("user"))    