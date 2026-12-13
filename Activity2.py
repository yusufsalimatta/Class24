class Employee:

    def __init__(self):
        print('Employee created')


    def __del__(self):
        print("Destructor called ")

def create_obj():
    print("Making Object")
    obj = Employee()
    print("Function end")

print('Calling create_obj() function')
create_obj()
print('Program End')