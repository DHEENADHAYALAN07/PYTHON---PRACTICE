# Create a list of 10 numbers and print the sum of   all elements.

'''
def sum_of_all():
    a = []
    b = int(input("How many data's you want : "))
    total = 0
    for i in range(b):
        c = int(input("Enter the value : "))
        a.append(c)
        total = total + c
    print(a)
    print(total)
sum_of_all()
'''

# Find the largest and smallest element in a list without using max and min

'''
def find_min_max():
    a = [1,3,4,2,5,6,7,9,8,4]
    a.sort()
    print(a)
    print("Highest value : ", a[-1])
    print("Smallest value : ", a[0])
find_min_max()
'''

# Reverse a list without using built-in reverse()

'''
def reverse():
    a = [1,4,6,8,9,0,3,2,5,7]
    b = []
    for i in range(len(a)-1, -1, -1):
        b.append(a[i])
    print(b)
reverse()
'''

# Remove duplicates from a list.

'''
def remove_duplicates():
    a = [1,2,3,3,4,4,5,6,7,6,8,9,9,11,5]
    b = []
    for i in range(15):
        if(a.count(i)==1):
            b.append(i)
    print(b)
remove_duplicates()
'''

# Find the second largest element in a list.

'''
def second_largest():
    a = [1,5,4,3,5,6,7,8,9,10,13,54,21,65,87,21,32,15]
    a.sort()
    print(a)
    print("Second Largest :", a[-2])    
second_largest()
'''

# Count how many times a given element appears in a list.

'''
def count_element():
    x = [1,2,5,4,2,1,4,6,7,9,3,5,7,9]
    given_element = 2
    print("Count : ",x.count(given_element))
count_element()
'''

# Merge two sorted lists into one sorted list.

'''
def merge_sorted_lists():
    a = [1,3,5,7,9]
    b = [2,4,6,8,10]
    c = a + b
    c.sort()
    print(c)
merge_sorted_lists()
'''

# find the common elements between two lists.

'''
def common_elements():
    a = [1,2,3,4,5,6,7,8,9]
    b = [1,2,3,4,10,11,12,13,14]
    c = []
    for i in range(9):
        if(i in b):
            c.append(i)
    print(c)
common_elements()
'''