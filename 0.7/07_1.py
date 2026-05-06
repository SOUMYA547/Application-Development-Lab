paisa = int(input("Enter total paisa: "))

rupees = paisa // 100
remaining_paisa = paisa % 100

print(f"{rupees} Rupees and {remaining_paisa} Paisa")

if rupees % 5 == 0:
    print("Only 5 & 10 Rupee Notes Possible: Yes")
else:
    print("Only 5 & 10 Rupee Notes Possible: No")
