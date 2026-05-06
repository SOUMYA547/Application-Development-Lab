def print_odd_even(start, end):
    print("Even numbers:")
    for i in range(start, end+1):
        if i % 2 == 0:
            print(i, end=" ")

    print("\nOdd numbers:")
    for i in range(start, end+1):
        if i % 2 != 0:
            print(i, end=" ")

start = int(input("Start: "))
end = int(input("End: "))
print_odd_even(start, end)
