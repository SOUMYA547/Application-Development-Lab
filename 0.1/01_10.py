sec = int(input("Enter seconds: "))

hours = sec // 3600
rem = sec % 3600
minutes = rem // 60
seconds = rem % 60

print(f"{sec} second = {hours} Hour, {minutes} Minute and {seconds} Second")
