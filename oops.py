
# oops --> basic class and object 

'''

class oops:
    def fun(self):
        a=9
        b=6
        self.a = a
        self.b = b
        print("a : ",a)
        print("b : ",b)
    def add(self):
        c = self.a + self.b
        print("add : ",c)

d = oops()
d.fun()
d.add()

'''

'''

class cons:
    def __init__(self):
        a=9
        b=6
        self.a = a
        self.b = b
        print("a : ",a)
        print("b : ",b)
    def add(self):
        c = self.a + self.b
        print("add : ",c)
d = cons()
d.add()

'''


# inheritance --> single inheritance

'''
class parent:
    def fun(self):
        a = 10
        b = 5
        self.a = a
        self.b = b
        print("a :", a)
        print("b :", b)
        print("parent class")
class child(parent):
    def add(self):
        c = self.a + self.b
        print("add : ",c)
        print("child class")
d = child()
d.fun()
d.add()
'''


# inheritance --> hybrid inheritance

class parent:
    def fun(self):
        a = 10
        print("parent property:",a) 
        self.a = a               
class child1(parent):
    def ch1(self):
        b = 20
        self.fun()
        c = self.a + b
        print("child1 property :", c)
        self.c = c

class child2(parent):
    def ch2(self):
        d = 30
        self.fun()
        e = self.a + d
        print("child2 property :", e)
        self.e = e

class child3(child1,child2):
    def ch3(self):
        f = 40
        self.ch1()
        self.ch2()
        g = self.c + self.e + f
        print("child3 property :", g)

v = child3()
v.ch3()
