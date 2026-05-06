print("1. Area of Circle")
print("2. Area of Rectangle")
print("3. Area of Triangle")

choice = int(input("Enter your choice: "))

match choice:
    case 1:
        r = float(input("Enter radius: "))
        print("Area =", 3.14 * r * r)

    case 2:
        l = float(input("Enter length: "))
        b = float(input("Enter breadth: "))
        print("Area =", l * b)

    case 3:
        b = float(input("Enter base: "))
        h = float(input("Enter height: "))
        print("Area =", 0.5 * b * h)

    case _:
        print("Invalid choice")
