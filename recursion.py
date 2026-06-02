def func(n):
    if n == 1:
        return 1
    else:
        return n * func(n-1)

v = func(5)
print("Factorial is : ", v)