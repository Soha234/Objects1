class Employee:
    company = "techCorp"

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    #Instance Method
    def display_info(self):
        print(f"Name: {self.name}, Salary: {self.salary}, Company {Employee.company}")

    #Class Method
    @classmethod
    def change_company(cls, new_company):
        cls.company = new_company

emp1 = Employee("John", 48000)
emp2 = Employee("Gabe", 75000)

emp2.display_info()

Employee.change_company("DataTech")

emp1.display_info()
emp2.display_info()