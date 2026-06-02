# Check if a word is a palindrome

'''
word = input("Enter a word: ")

if word == word[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")
'''

# fibonacci sequence

'''
a = 0
b = 1
for i in range(10):
    print(a)
    c = a + b
    a = b
    b = c
'''

# prime numbers

'''
n = int(input("Enter a number: "))
if n > 1:
    for i in range(2, n):
        if n % i == 0:
            print("Not Prime")
            break
    else:
        print("Prime")
'''
# factorial

num = 5
fact = 1
for i in range(1, num + 1):
    fact = fact * i
print("factorial of 5 is :", fact)

