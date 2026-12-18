import math

class cse:
    def mech(self, r):
        area = math.pi * r * r
        print("Area of the circle:", area)

r = float(input("Enter the radius: "))

obj = cse()
obj.mech(r)