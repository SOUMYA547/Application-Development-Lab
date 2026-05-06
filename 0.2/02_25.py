def sum_squares(n):
    if n == 0:
        return 0
    return n*n + sum_squares(n-1)

print(sum_squares(55))
