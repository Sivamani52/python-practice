# def sum(a,b):
#     return  a+b
# print(sum(2,3))


#
# def fun(*a):
#    print("this is my function",a)
#
# fun(1,2,3)
#
# def funs(x,y,z):
#     print("THIs is my function",x,y,z)
# funs(1,2,3)
#
# def name(**a):
#     print("this is me",a)
# name(a=1,b=2)

#
# def add(x,y):
#     print(x+y)
# def sub(x,y):
# #     print(x-y)
# """"----------------Use in anthor function with import keyword------------"""
# def areaof_tri(b,h):
#     print((1/2)*b*h)
# def areaof_cir(r):
#     print(3.14*r**2)
# def areaof_sqre(s):
#     print(s*s)




# def myfun():
#     print("Hello world")
# myfun()

#
# def myfun(a,b):
#     print("the additon of a and b :",a+b)
# myfun(34,30)
#
# def myfun(a,b):
#     return a*b
# print("the mul of a and is: ",myfun(12,10))

#
# def family(child3,child2 ,child1):
#     print("the child3 is: ",child3)
# family("Siva","Varun","akhil")
# family(child1="Siva",child2="Varun",child3="akhil")


# def fun(x,/):
#     print(x)
# def funn(*,x):
#     print(x)
# funn(x=20)


# def fun(a,b,c,/,*,d,e,f):
#     print(a+b+c+d+e+f)
# fun(1,2,3,d=1,e=1,f=1)


# def add(*a):
#     print(a)
# add(2,3,4)

#
# def add(**a):
#     print("the value is "+a["lname"])
# add(fname="siva",lname="varun")

""" Recursion"""
# def fact(n):
#     if n==1:
#         return n
#     else:
#         return n*fact(n-1)
# print(fact(5))



""" Lambda function"""

# x=lambda x:x-2
# print(x(6))
#
# x=lambda x,y,z:x+y+z
# print(x(1,2,3))

#
# def myfun(n):
#     return lambda x:x*n
# mul=myfun(2)
# print(mul(5))

# mylist=[1,2,3,4,5]
# for i in mylist:
#     print([i+3],end=" ")










