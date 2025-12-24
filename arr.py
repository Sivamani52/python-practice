# import array
# x=array.array('i',[1,2,3,4,5])
# print(x)

# from array import *
# arr=array('i',[1,3,4,5,6])
# print(arr)
# #
# from numpy import *
# arr=array([1,2,3,4,5.0],float)
# print(arr)


# from array import *
# arr=array('i',[])
# n=int(input("Enter length of the array:"))
# for i in range(n):
#     y=int(input(f"Enter the array{i+1}  here"))
#     arr.append(y)
# print(arr)


# from numpy import *
# arr=logspace(1,2,20)
# print(arr)


# from numpy import *
# arr=linspace(1,2,20)
# print(arr)
# #

# from numpy import *
# arr=zeros(5)
# print(arr)

# from numpy import *
# arr=ones(5)
# print(arr)



""""python iterable"""
#
# class myclass():
#     def __iter__(self):
#         self.a=1
#         return self
#     def __next__(self):
#         x=self.a
#         self.a +=1
#         return x
# newclass=myclass()
# new=iter(newclass)
# print(next(new))
# print(next(new))
# print(next(new))
# print(next(new))
# print(next(new))

#
# class myclass():
#     def __iter__(self):
#         self.a=1
#         return self
#     def __next__(self):
#         x=self.a
#         self.a +=1
#         return x
# newclass=myclass()
# myiter=iter(newclass)
# print(next(myiter))
# print(next(myiter))
# print(next(myiter))
# print(next(myiter))
# print(next(myiter))


# class myclass():
#     def __iter__(self):
#         self.a=1
#         return self
#     def __next__(self):
#       if self.a<=20:
#           x=self.a
#           self.a +=1
#           return x
#       else:
#           raise StopIteration
# newclass=myclass()
# myiter=iter(newclass)
# for i in myiter:
#     print(i)

"""Copying an array"""

# from numpy import *
# arr1=([1,3,4,5])
# arr2=arr1
# arr1[1]=7
# print(arr1)
# print(arr2)
#

#
# from numpy import *
# arr=array([
#     [1,2,3],
#     [4,5,7],
#
#          ])
# print(arr)
# arr2=arr.flatten()        #it will the covert inton sinle matrix
# print(arr2)

#
#
# from numpy import *
# arr1=([
#
#     [1,2,3,4,5,6],
#     [9,8,7,6,5,4]
#
# ])
#
# # arr2=arr1.flatten()
# arr2=arr1.flatten()
# arr3=arr2.reshape(3,4)
#
# print(arr3)


# from numpy import *
# m=matrix('1,2,3;4,5,6')
# m2=matrix('1,2;2,1;2,4')
# # print(m)
# result=m*m2
# print(result)



