name = input("Enter your name: ")
tamil = int(input("Enter your Tamil mark: "))
english = int(input("Enter your English mark: "))
maths = int(input("Enter your Maths mark: "))
science = int(input("Enter your Science mark: "))
social = int(input("Enter your Social mark: "))

'''

total = tamil + english + maths + science + social
average = total / 5
print("Name : ", name)
print("Tamil : ", tamil)
print("English : ", english)
print("Maths : ", maths)
print("Science : ", science)
print("Social : ", social)
print("Total : ", total)
print("Average : ", average)

'''

d = {}
d["name"] = name
d["tamil"] = tamil
d["english"] = english
d["maths"] = maths
d["science"] = science
d["social"] = social
d["total"] = tamil + english + maths + science + social
d["average"] = d["total"] / 5
print(d)
