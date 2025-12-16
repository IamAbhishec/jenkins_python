class grandparent:

    def features1(self):
        print("features 1 from grandparent")

class parent(grandparent):

    def features2(self):
        print("features 2 from parent")

class child(parent):

    def features3(self):
        print("features 3 from child")

child = child()
child.features1()
child.features2()
child.features3()

