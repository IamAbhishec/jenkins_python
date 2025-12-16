def greater( x , y , z):

    if x>y and x>z:
        return x
    elif y>x and y>z:
        return y
    else:
        return z

a = int(input("enter the number: "))
b = int(input("enter the number: "))
c = int(input("enter the number: "))

print("the greater number is: ",greater(a, b, c))
