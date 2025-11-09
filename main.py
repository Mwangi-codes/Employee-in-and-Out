class Employee():
    def __init__(self):
        print("Employee created")
    
    def __del__(self):
        print("Destrutor called")
        
def create_obj():
    print("Making object...")
    obj = Employee()
    print("funtion end...")
    return obj

print("Calling create_obj() function...")
obj = create_obj()
print("Program end.")