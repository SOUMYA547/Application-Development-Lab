import math

def stats(a, b, c, d, e):
    nums = [a, b, c, d, e]
    s = sum(nums)
    avg = s / 5
    variance = sum((x - avg)**2 for x in nums) / 5
    sd = math.sqrt(variance)
    
    print("Sum =", s)
    print("Average =", avg)
    print("Standard Deviation =", sd)

stats(19, 80, 39, 41, 70)
