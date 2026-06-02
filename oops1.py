class method:
    def func(self):
        a = 10
        b = 5
        self.a = a
        self.b = b
    def add(self):
        c = self.a + self.b
        print("Add :", c)
    def sub(self):
        d = self.a - self.b
        print("Sub :", d)

v = method()
v.func()
v.add()
v.sub()


