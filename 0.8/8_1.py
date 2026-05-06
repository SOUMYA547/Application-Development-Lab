n = int(input("Enter number of items: "))
subtotal = 0
items = []
for i in range(1, n + 1):
    print(f"\nItem {i}:")
    name = input("Name: ")
    price = float(input("Price: "))
    qty = int(input("Quantity: "))

    amount = price * qty
    subtotal += amount
    items.append((name, qty, amount))

gst = subtotal * 0.18
total = subtotal + gst
print("\n===== CAFÉ BILL =====")
for item in items:
    print(f"{item[0]} × {item[1]}: ₹{item[2]:.2f}")
print("-----------------")
print(f"Subtotal: ₹{subtotal:.2f}")
print(f"GST (18%): ₹{gst:.2f}")
print(f"Total: ₹{total:.2f}")
