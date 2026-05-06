def pascal_pyramid(n):
    for i in range(n):
        # Print leading spaces for pyramid shape
        print(" " * (n - i), end="")

        # Generate Pascal numbers
        num = 1
        for j in range(i + 1):
            print(num, end=" ")
            num = num * (i - j) // (j + 1)
        
        print()  # New Line

n = int(input("Enter number of rows: "))
pascal_pyramid(n)
