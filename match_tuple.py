import ast

point = ast.literal_eval(input("Enter the tuples: "))

match point:
    case (0, 0):
        print("Origin")
    case (x, 0):
        print(f"Point on the x-axis at {x}")
    case (0, y):
        print(f"Point on the y-axis at {y}")
    case (x, y):
        print(f"Point at ({x}, {y})")
