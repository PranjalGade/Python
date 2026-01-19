class Employee:
    def __init__(self, n,o):
        self.name=n
        self.occu=o
    def show_details(self):
        print(f"The name of employee is {self.name} and She is {self.occu}")
    
class Manager(Employee):
    def Language(Self):
        print("The language is python ")

e=Employee("Sai","Doctor")
e.show_details()

e1=Manager("raj","Engineer")
e1.show_details()
e1.Language()