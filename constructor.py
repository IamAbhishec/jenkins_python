class employee:
    language = "python"
    salary = 1200000

    def __init__(self, name, salary, language): #dunder method which is automatically called
        self.name = name
        self.salary = salary
        self.language = language


        print("i am crating a object")

    def getInfo(self):
        print(f"the language is {self.language},the salary is {self.salary}")
    @staticmethod
    def greet():
        print("good morning")



abhi = employee("abhi",130000,"javascript")
abhi.getInfo()
abhi.greet()
print(abhi.name,abhi.salary,abhi.language)
#employee.getInfo(abhi)