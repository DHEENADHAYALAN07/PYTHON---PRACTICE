class method:
    def over(self):
        print("Python")
class ride(method):
    def over(self):
        super().over()
        print("Class")

d = ride()
d.over()

