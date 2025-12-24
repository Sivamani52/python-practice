class car():
    def  __init__(self,brand,year):
        self.brand=brand
        self.year=year

    def move(self):
        print("Rode")


class plane():
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year

    def move(self):
        print("sky")


# class boat():
#     def __init__(self, brand, year):
#         self.brand = brand
#         self.year = year
#
#     def move(self):
#         print("Water")
#
#
# class ship():
#     def __init__(self, brand, year):
#         self.brand = brand
#         self.year = year
#
#     def move(self):
#         print("Sea")
# car1=car("BMW",1999)
# plane1=plane("aeroplane",2000)
# boat1=boat("smallboat",2001)
# ship1=ship("Stremaer",2002)
# for x in (car1,plane1,boat1,ship1):
#     x.move()


""""Inheritance polymorphism"""

class vehicle():
    def __init__(self,brand,year):
        self.brand=brand
        self.year=year
    def move(self):
        print("Road")

class car(vehicle):
    pass
class plane(vehicle):
    def move(self):
        print("sky")
class boat(vehicle):
    def move(self):
        print("Water")
car1=car("BMW",2023)
plane1=plane("smallplane",2024)
boat1=boat("bigboat",2025)

for x in (car1,plane1,boat1):
    print(x.brand,x.year)
    x.move()
