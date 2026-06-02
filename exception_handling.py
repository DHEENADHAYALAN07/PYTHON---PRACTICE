try:
    a = int(input("Enter a number:"))
    print(a)
except Exception as b:
    print("Error is : ",b)
finally:
    print("completed")

