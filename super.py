class Parent:
    def __init__(self):
        print("Parent constructor")

    def feature(self):
        print("Feature from Parent")

class Child(Parent):
    def __init__(self):
        super().__init__()  # Call Parent's constructor
        print("Child constructor")

    def feature(self):
        super().feature()  # Call Parent's feature method
        print("Feature from Child")

child = Child()
child.feature()
