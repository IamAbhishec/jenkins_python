class Parent:
    def feature(self):
        print("Parent feature")

class Child1(Parent):
    def feature1(self):
        print("Feature 1 from Child1")

class Child2(Parent):
    def feature2(self):
        print("Feature 2 from Child2")

child1 = Child1()
child2 = Child2()
child1.feature()
child2.feature()
child1.feature1()
child2.feature2()
