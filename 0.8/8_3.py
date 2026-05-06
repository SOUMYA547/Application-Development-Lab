def convert(num, base, steps):
    if num == 0:
        return ""
    rem = num % base
    steps.append((num, base, num // base, rem))
    return convert(num // base, base, steps) + digits[rem]

digits = "0123456789ABCDEF"

num = int(input("Enter decimal number: "))
base = int(input("Enter base (2-16): "))

steps = []
result = convert(num, base, steps)

for i, step in enumerate(steps, 1):
    print(f"Step {i}: {step[0]} ÷ {base} = {step[2]} remainder {step[3]}")

print(f"Result: {num} (decimal) = {result} (base {base})")
