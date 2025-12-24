# a=10
# b=20
# print(a,"+",b,"=",a+b)
a=int(input("Enter the number:"))
b=int(input("Enter the number:"))
c=int(input("Enter the number:"))
if(a>b):
   if(a>c):
      print(a,"is big than all numbers")
   else:
      print(c,"is big than all numbers")
elif(b>c):
   print(b,"is big than all numbers")
else:
   print(c,"is big than all numbers")