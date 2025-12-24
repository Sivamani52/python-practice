#class myclass():
#    x=10
#p1=myclass()
#print(p1.x)


#
# class myclass():
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#
# p1=myclass("Siva",18)
# print(f"My name is:{p1.name} and age is:{p1.age}")

"""    __init__(self) """
# from collections.abc import async_generator
# from tkinter.font import names

#
# class myclass():
#     def __init__(orgname,name,age):
#         orgname.name=name
#         orgname.age=age
# p1=myclass("Siva",18)
# print(f"My name is:{p1.name} and age is:{p1.age}")

"""   __init__(self)    and __str__(self)   """
# class myclass():
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def __str__(self):
#         return f"{self.name}({self.age})"
#
# p1=myclass("Siva",18)
# print(p1)
#



# class myclass():
#     x=10
# p1=myclass()
# print(p1.x)

#
# class myclass():
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
# p1=myclass("Siva",18)
# print(f"MY name is:{p1.name} and age is:{p1.age}")



# class myclass():
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def __str__(self):
#         return f"{self.name} ({self.age})"
#
# p1=myclass("Siva",18)
# print(p1)


# class myclass():
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def fun(self):
#        print( f"{self.name} ({self.age})")
#
# p1=myclass("Siva",18)
# p1.fun()


# fruits=["banana","Orange"]
# colour=["white","black"]
# class family():
#     def __init__(self,name,color):
#         self.name=name
#         self.color=color
# p1=family(fruits[0],colour[1])
# print(p1.name,p1.color)


#
# class myclass():
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#
# p1=myclass("Siva",18)
# p1.age=19
# print(p1.age)
# # del p1
# # print(p1.age)
# p1.name="Sivamani"
# print(p1.name)


# class myclass():
#     pass
# p1=myclass()
# print(id(p1))
# print(type(p1))
# print(type(myclass))

"""Inheritance"""

# class myclass():
#     def __init__(self,fname,lname,age):
#         self.firstname=fname
#         self.lastname=lname
#         self.age=age
#     def fun(self):
#         print(f"The name of person is: {self.firstname} {self.lastname} and age is:{self.age}")
#
# class student(myclass):
#     pass
#
# p1=student("Sivamani","Nadavala",18)
# p1.fun()


#
# class myclass():
#     def __init__(self,fname,lname):
#         self.firstname=fname
#         self.lastname=lname
#
#     def fun(self):
#         print(f"The name of person is: {self.firstname} {self.lastname} ")
#
# class student(myclass):
#     def __init__(self,fname,lname):
#         super().__init__(fname,lname)
#         self.gyear=2019
# p1=student("Sivamani","Nadavala")
# print(p1.gyear)



# class myclass():
#     def __init__(self,fname,lname,age):
#         self.fname=fname
#         self.lname=lname
#         self.age=age
#     def fun(self):
#         print(f"my name is {self.fname} {self.lname} and age is:{self.age}")
# class person(myclass):
#     def __init__(self,fname,lname,age):
#         super().__init__(fname,lname,age)
#         self.gyear=2023
#
# p1=person("SIVAMANI","NADAVALA",18)
# print(p1.gyear)
# p1.fun()



"""__iter__ and __next__"""
# class myclass:
#     def __iter__(self):
#         self.a=1
#         return  self
#
#     def __next__(self):
#         x=self.a
#         self.a+=1
#         return x
#
# newclass=myclass()
# myiter=iter(newclass)
# print(next(myiter))
# print(next(myiter))
# print(next(myiter))

"""__iter__ and __next__"""
# class myclass:
#     def __iter__(self):
#         self.a=1
#         return  self
#
#     def __next__(self):
#         if self.a<=20:
#           x=self.a
#           self.a+=1
#           return x
#         else:
#             raise StopIteration
#
# newclass=myclass()
#
# for i in newclass:
#     print(i)


# class myclass:
#     def fun(self):
#         print("fun1")
#     def fun2(self):
#         print("fun2")
# newclass=myclass()
# newclass.fun()
# newclass.fun2()


# class myclass:
#     def __init__(self,cpu,ram):
#         self.cpu=cpu
#         self.ram=ram
#     def fun(self):
#         self.age=30
#         print(f"cpu is {self.cpu} and ram is:{self.ram}")
# p1=myclass("i5","512Gb")
# p1.fun()


# class car:
#     wheels=5
#     def __init__(self,brand,year):
#         self.brand=brand
#         self.year=year
#     def drive(self):
#         print(f"The brand is {self.brand} and year is:{self.year} and { self.wheels}")
# car1=car("Bmw",2006)
# car2=car("RolesRoyal",2007)
# car1.wheels=6
# car1.drive()
# car2.drive()



# class student:
#     school="Z.P.H.S High school"
#     def __init__(self,sub1,sub2,sub3):
#         self.sub1=sub1
#         self.sub2=sub2
#         self.sub3=sub3
#     def avg(self):
#         return (self.sub1+self.sub2+self.sub3)/3
#     @classmethod
#     def getschool(child):
#        return child.school
#
#     @staticmethod
#     def info(self):
#         print("Printed succesfully")
#
#
# student1=student(60,90,90)
# print(student1.avg())
# print(student.getschool)
# student1.info("x")


"""inheritance multi level and multi"""

class MyClass:
  x = 5

p1 = MyClass()
print(p1.x)




