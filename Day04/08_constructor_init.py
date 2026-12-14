# __init__ runs automatically when an object is created.
class Enrollment:
    def __init__(self, name, dob, group):
        self.emp_name, self.emp_DOB, self.emp_Bgroup = name, dob, group
        print('Enrollment is done')
    def display(self):
        print(f'Emp name is: {self.emp_name}')
        print(f'DOB: {self.emp_DOB} BloodGroup: {self.emp_Bgroup}')
obj = Enrollment('Arun', '1st Jan', 'A+')
obj.display()
# Missing required constructor arguments would cause TypeError.
