# a=10
# c=20
# try:
#     print(a+c)
# except:
#     print("error")
# else:
#     print("No error")
# finally:
#    print("always")




def area_sqre(s):
    print(s*s)
def area_rect(l,b):
    print(l*b)
def area_cir(r):
    print((3.14)*r**2)

try:
    area_rect(3,4)
except:
   print("Error")

else:
    area_sqre(4)
finally:
   area_cir(4)