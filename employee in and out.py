class Employee:
    def _init_(self):
        print('Employee created')
    def _del_(self):
        print("Destructor called")
def create_obj():
    print('making object....')
    obj = Employee()
    print('function end....')
    return obj
print('calling create_obj() function......')
obj = create_obj()
print('program End.....')