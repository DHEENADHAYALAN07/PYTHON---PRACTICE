#if - else

'''age = int(input("Enter your age : "))
if(age >= 18):
    print("You're eligible")

else:
    print("Not eligible")
'''

# elif

'''
age = int(input("Enter your age : "))
if(age >= 18):
    print("You are eligible")
elif(age == 17):
    print("Apply next year")
elif(age == 16):
    print("Apply after 2 year")
else:
    print("Not eligible")
'''

# Nested if

'''
age = int(input("Enter your age : "))
if(age >= 18):
    print("You are eligible")
    gender = str(input("Enter your gender : "))
    if(gender == "male" or gender =="Male"):
        print("Given candidate is male")
    else:
        print("Given candidate is female")
else:
    print("Not eligible")
'''

# odd or even

'''
num = int(input("Enter the number : "))
if(num%2 == 0):
    print("Even number")
else:
    print("Odd number")
'''

# positive,negative and zero

'''
num = int(input("Enter the number : "))
if(num > 0):
    print("Positive")
elif(num < 0):
    print("Negative")
else:
    print("Zero")
'''

# greatest of two numbers

'''
num1 = int(input("Enter the num1 : "))
num2 = int(input("Enter the num2 : "))
if(num1 > num2):
    print("num1 is the greatest")
else:
    print("num2 is the greatest")
'''

# pass or fail

'''
mark = int(input("Enter your mark : "))
if(mark >= 35):
    print("Pass")
else:
    print("Fail")
'''

# grade system

'''
mark = int(input("Enter the mark : ")) # 65
if(mark >= 90): # 65 >= 90
    print("Grade A")
elif(mark >= 75 and mark <= 89): # 65 >= 75 and 65 <= 85
    print("Grade B")
elif(mark >= 50 and mark <= 74): # 65 >= 50 and 65 <= 74
    print("Grade C")
else:
    print("Fail")
'''

# Smallest of three numbers

'''
num1 = int(input("Enter the num1 : " ))
num2 = int(input("Enter the num2 : " ))
num3 = int(input("Enter the num3 : " ))
if(num1 < num2 and num1 < num3):
    print("num1 is the smallest")
elif(num2 < num3):
    print("num2 is the smallest")
else:
    print("num3 is the smallest")

'''

# check vowel or consonant

'''
char = input("Enter the character: ")
if(char == 'a' or char == 'e' or char == 'i' or char == 'o' or char == 'u'):
    print("Yes it is a vowel")
else:
    print("Yes it is a consonant")
'''

# divisible by 5 and 11

'''
num = int(input("Enter the number : "))
if(num%5 == 0 and num%11 == 0):
    print("Yes it is divisible by both 5 and 11")
else:
    print("No, it is not divisible by both 5 and 11")
'''





























    
