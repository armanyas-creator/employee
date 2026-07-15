class employee():
    def __init__(self):
        print("employee created")

    def __del__(self):
        print("destructor called, employee deleted")
    
def createobj():
    obj=employee()
    return obj
obj= createobj()
