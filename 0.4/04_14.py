def max_key(d):
    max_val = 0
    max_key = ""

    for key, value in d.items():
        if value > max_val:
            max_val = value
            max_key = key

    return max_key, max_val

marks = {"Math": 90, "Science": 95, "English": 88}
k, v = max_key(marks)
print("Highest:", k, "-", v)
