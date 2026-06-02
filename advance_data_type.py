# list - [] --> ordered,changeable,allow duplicates,indexing

# task 1 --> Create a list of 10 numbers and print the sum of all elements

'''
a = []
b = int(input("How many data's you want : "))
total = 0
for i in range(b):
    c = int(input("Enter value : "))
    a.append(c)
    total = total + c
print(a)
print(total)
'''  
    
# task 2 --> Find the largest and smallest element in a list without using max and min

'''
a = [1,4,5,2,3,8,9,6,7]
a.sort()
print(a)
print("Highest value : ", a[-1])
print("Smallest value : ", a[0])
'''

# task 3 --> Reverse a list without using built-in reverse().

'''
a = [1,4,6,8,9,0,3,2,5,7]
b = []
for i in range(len(a)-1,0,-1):
    b.append(a[i])
print(b)
'''

# task 4 --> Remove duplicates from a list.

'''
a = [1,2,3,3,4,4,5,6,7,6,8,9,9,11,5]
b = []
for i in range(15):
    if(a.count(i)==1):
        b.append(i)
print(b)
'''

# task 5 --> Find the second largest element in a list.

'''
a = [1,5,4,3,5,6,7,8,9,10,13,54,21,65,87,21,32,15]
a.sort()
print(a)
print("Second Largest :", a[-2])
'''

# task 6 --> Count how many times a given element appears in a list.

'''
x = [1,2,5,4,2,1,4,6,7,9,3,5,7,9]
given_element = 2
print("Count : ",x.count(given_element))
'''

# task 7 --> Merge two sorted lists into one sorted list

'''
a = [1,5,6,3,4,2,8,7,9]
b = [10,13,12,14,18,19,17]
a.sort()
b.sort()
a.extend(b)
print(a)
'''

# task 8 --> Find the common elements between two lists

'''
a = [1,2,3,4,5,6,7,8,9]
b = [1,2,3,4,10,11,12,13,14]
c = []
for i in range(9):
    if(i in b):
        c.append(i)
print(c)
'''





















