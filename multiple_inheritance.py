class parent1:

    def features1(self):
        print("features 1 from parents1")

class parent2:

    def features2(self):
        print("features 2 from parents2")

class child(parent1, parent2):

    def features3(self):
        print("features 3 from child")

child = child()
child.features1()
child.features2()
child.features3()

