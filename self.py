class employee:
    language = "python"
    salary = 1200000

    def getInfo(self):
        print(f"the language is {self.language},the salary is {self.salary}")
    @staticmethod
    def greet():
        print("good morning")



abhi = employee()
abhi.getInfo()
abhi.greet()
#employee.getInfo(abhi)
