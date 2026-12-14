# Manual initialization: each instance stores separate employee data.
class Enrollment:
    emp_name = ''
    emp_DOB = ''
    emp_Bgroup = ''
    def initialization(self, name, dob, group):
        self.emp_name, self.emp_DOB, self.emp_Bgroup = name, dob, group
        print('Enrollment is done')
    def display(self):
        print(f'Emp name is: {self.emp_name}')
        print(f'DOB: {self.emp_DOB} BloodGroup: {self.emp_Bgroup}')
e1, e2 = Enrollment(), Enrollment()
e1.initialization('Anu', '1st Jan', 'A+')
e2.initialization('Leo', '2nd Feb', 'O+')
e1.display(); e2.display()
Enrollment().display()  # Defaults are empty until initialized.
