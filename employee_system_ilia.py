import numpy as np


# کلاس اصلی کارمند
class Employee:
    company = "My Company"
    role = "Employee"

    def __init__(self, code, name, salary):
        if code <= 0 or name.strip() == "":
            raise ValueError("Invalid code or name")
        if not Employee.is_valid(salary):
            raise ValueError("Invalid salary")
        self.__code = code
        self.__name = name
        self.__salary = salary

    def get_code(self):
        return self.__code

    def get_salary(self):
        return self.__salary

    def calculate_salary(self):
        return self.__salary

    def show(self):
        print(self.__code, self.__name, self.role, self.calculate_salary())

    @staticmethod
    def is_valid(salary):
        return salary > 0

    @classmethod
    def show_company(cls):
        print("Company:", cls.company)


# مدیر (حقوق پایه + پاداش)
class Manager(Employee):
    role = "Manager"

    def __init__(self, code, name, salary, bonus):
        super().__init__(code, name, salary)
        if bonus < 0:
            raise ValueError("Invalid bonus")
        self.__bonus = bonus

    def calculate_salary(self):
        return self.get_salary() + self.__bonus


# برنامه نویس (حقوق پایه + اضافه کاری)
class Programmer(Employee):
    role = "Programmer"

    def __init__(self, code, name, salary, hours):
        super().__init__(code, name, salary)
        if hours < 0:
            raise ValueError("Invalid hours")
        self.__hours = hours

    def calculate_salary(self):
        return self.get_salary() + self.__hours * 200000


# ثبت کارمند، کد نباید تکراری باشه
def add_employee(employees, employee):
    if employee.get_code() in employees:
        raise ValueError("Duplicate code")
    employees[employee.get_code()] = employee


# جستجوی خطی با کد پرسنلی
def search(employees, code):
    for key in employees:
        if key == code:
            return employees[key]
    return None


# کارمندهای نمونه
employee_list = [
    Employee(101, "Sara", 20000000),
    Manager(102, "Ali", 40000000, 10000000),
    Programmer(103, "Reza", 30000000, 25),
]

# دیکشنری: کد -> کارمند
employees = {}
for e in employee_list:
    add_employee(employees, e)

Employee.show_company()
for e in employees.values():
    e.show()

# میانگین حقوق با numpy
salaries = []
for e in employees.values():
    salaries.append(e.calculate_salary())
print("Average:", np.mean(salaries))

# تست ورودی اشتباه
try:
    add_employee(employees, Employee(104, "Test", -5))
except ValueError as error:
    print("Error:", error)

try:
    add_employee(employees, Employee(101, "Test", 1000))
except ValueError as error:
    print("Error:", error)

# جستجو تا وقتی که 0 وارد بشه
while True:
    try:
        code = int(input("Enter code (0 = exit): "))
    except ValueError:
        print("Please enter a number")
        continue

    if code == 0:
        break

    result = search(employees, code)
    if result is None:
        print("Not found")
    else:
        result.show()
