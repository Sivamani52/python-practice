# """Data types"""
# a=10        #int...
# b=2.10      #float...
# c=3+5j      #complex.....
# print(int(b))
# print(float(a))
# print(complex(a))
                # import random                    #random keyword-it returns random value in it
                # print(random.randrange(1,5))

"""Type converting"""
# x=5
# y=5.0
# z='6'
# print(str(x))
# print(str(y))
# print(str(z))

# name="sivamni's"         #the string allows ' " and ''' and """ aslo we use this for differnt purpose,see below...
# Name='Sivmani'
# N_ame='''Sivamani is a "good" boy and he is studing in btech colleege he is a clever student'''
# print(name)
# print(Name)
# print(N_ame)
# print(len(name))
# print(len(Name))
# print(len(N_ame))              #it returns the length of sentence or word...
# print("studing" in N_ame)         #the "in" tells the word is present is not in sentence or not...
# if "studing" in N_ame:
#     print("true statement")
# print("btech" not in N_ame)        #the statement is false so it reaturns false....
#





               # name="Sivamani"
               #print(name[0:5:2])      #[0:5:2] means   name[start:stop:skip]..........
               # name="kanchana"
               # print(name[-8:-1])

"""string operations"""
#      #concatination..........
# n1="Siva"
# n2="mani"
# print(n1+n2)

       #repetation.........                              #Repeat the valus of user defined times...
# name="siva"*2
# print(name)
# print(3*name)     #it print siva into 6times without gap...

        #length.....
# god="Lord shiva"
# print(len(god))




"""String function"""
               #upper()
# name="sivmani"
# print(name.upper())   #  ---------- it capitalize the whole word-------------

             #Lower()
# name="KANCHANA"
# print(name.lower())          #------------it lowerize the letters of word----------

            #strip()
# flower="   Roja   "
# print(len(flower))
# x=flower.strip()                     #-------------it removes the left and right spaces but dont remove the "word btw spaces"--------------------
# print(x)
# print(len(x))

                   #rstrip()
#
# flower="   Roja   "
# print(len(flower))
# x=flower.rstrip()                     #-------------it removes only right spaces but dont remove the "word btw spaces"--------------------
# print(x)
# print(len(x))

                #lstrip()
# flower="   Roja   "
# print(len(flower))
# x=flower.lstrip()                     #-------------it removes only the left spaces but dont remove the "word btw spaces"--------------------
# print(x)
# print(len(x))

          #replace()
# str="silver spoon"
# print(str)
# print(str.replace("sp","m"))              #-------- it replaces the word into given word----------
#
# name="siva mani"
# print(name.replace("mani","money"))

             # split()
# fruits="apple drink icecream"
# print(fruits.split())                                 #--------it turns the words into list----------


              #capitalize()
# word="iam a student"
# print(word.capitalize())                 #----------it only capitalize the starting letter---------



#             #centre()
# name="middle"
# print(name.center(50))
# print(name.center(100))                  #---------------It centre the given word by user--------------




                 #count()
# dad="Ballaiah"
# print(dad.count("l"))
# print(dad.count("B"))                                      #-----------it returns the value of (given letter) is how many times repeated------------

           #endswith()
# mom="Swathi"
# print(mom.endswith("i"))
# print(mom.endswith("thi"))                    #----------it returns true when user given to end letter-----------

         #starstwith()
# mom="Swathi"
# print(mom.startswith("Swa"))
# print(mom.startswith("S"))         #----------it returns true when user given to starting letter-----------


      #find()
# name="Siva"
# print(name.find("a"))     #----------it returns the value postion in the string or list-----------
     #index()
# name="Siva"
# print(name.index("a"))                        #--------------it returns the index value of the string------------

#                        #isalnum()
# s="Siva143"
# print(s.isalnum())                #--------------true when string has [  (A-Z)  and (a-z)  and (0-9)  ]  ------------------- it returns

#                         #isalpha()
# s="Siva143"
# print(s.isalpha())                #--------------true when string has [  (A-Z)  and (a-z) only  ]  ------------------- it returns


                         #istitle()
# sentence="iam internatioanl student"
# print(sentence.istitle())                                #------------it returns true when first letter of string is capital--------------

               #titile()
# sentence="iam internatioanl student"
# print(sentence.title())
#
# for i in range(1,101):
#     if(i==50):
#         continue
#     print(i)
#
#
""" --------------------   List----------------"""

# fruits=["apple",10,"Siva",10.2]
# print(type(fruits))
# fruits.append("Bananna")
# print(fruits)

# flower="Roja"
# print(flower.replace('R','k'))
# print(flower)
#
# fruits=["apple","banana","orange","mango"]
# newlist=[x if x!="banana" else "carrot" for x in fruits ]
# print(newlist)
# #
# fruits=["apple","banana","orange","mango"]
# for i in fruits:
#     print(i)
#     for j in i:
#         print(j)
#
# flowers=["Roja","mandara","white_flower","Dasani"]
# flowers.sort(key = str.lower)
# print(flowers)
# print(flowers)
# flowers.sort(reverse=True)
# print(flowers)

# flowers=["Roja","mandara","white_flower","Dasani"]
# mylist=flowers.copy()
# print(mylist)
# myl=list(mylist)
# print(myl)
# print([:])
#
# flowers=["Roja","mandara","white_flower","Dasani"]
# mylist=[1,2,3]
# for x in mylist:
#     flowers.append(x)
# print(flowers)
# list2=[1,2,3]
# flowers.extend(list2)
# print(flowers)
# flowers.append()








#
#
# import random
# print(f"Random number is :{random.randint(1,100)}")

#
# thisdict={'a':'Name','b':'age','c':'sec'}
# print(thisdict)
# print(thisdict.get('a'))
# thisdict.pop('a')
# print(thisdict)
# print(thisdict.popitem())
# del thisdict["b"]
# print(thisdict)
#
# details={"name":"Siva","class":"B.tech","age":18}
# # for i  in details:
# #      print(i)
# #     print(details[i])
# for i in details.values():
#     print(i)
# for i in details.keys():
#     print(i)
#
# for x,y in details.items():
#     print(x,y)
#
#
# information=details.copy()
# print(information)
# information=dict(details)
# print(information)
#
# family ={
#          "Bros":{"name":"sasi","age":15},
#          "cousins":{"Poorna":5,"Deva":7},
#          "Bava":{"Sravan":27,"Vamsi":25}
# }
# print(family)
# print(family["Bava"])
# print(family["Bava"]["Sravan"])
#
# for x,obj in family.items():
#     print(x)
#     for y in obj:
#         print(y,":",obj[y])



# list={1:2,2:3}
# list2={6:7,8:9}
# list.update(list2)
# print(list)

#
# a=[3,4,1,8,7,21,28,91,101]
# a.sort()
# print(a)



# mylist=["name","age","Gender"]
# values=["Siva",18,"Male"]
# dictonary=dict(zip(mylist,values))
# print(dictonary)
# print(dictonary.values())
# print(dictonary.keys())

#
# print(bin(2))
# print(oct(2))
# print(hex(2))
# print(0b10)

# i=0
# while i<10:
#     i = i + 1
#     if i==3:
#
#         continue
#     print(i)


# for i in "banana":
#     print(i)
# fruits=["banana","apple","grapes"]
# color=["red","Green","White"]
# for i in color:
#     for j in fruits:
#         print(i,j)
#
# for i in range(6):
#     print(i)
# else:
#     print("Working :")

#
# for i in range(6):
#     if i==3:
#         break
#     print(i)
#
# else:
#     print("Working")



# def myfun(food):
#     for i in food:
#      print(i)
# fruits=[1,2,3,4,5]
# myfun(fruits)

"""Bitwise operators"""
# print(12 & 13)
# print(12 | 13)
# print(~12)
# print(12^13)
# print(10 << 2)
# print(10 >> 2)


#
# import math
# x=math.sqrt(25)
# print(x)
# print(math.floor(2.9))
# print(math.ceil(2.1))

# import math as m
# print(m.sqrt(81))
# print(m.floor(2.9))
# print(m.ceil(2.1))

#
# from math import sqrt,pow
# print(pow(2,3))
# print(sqrt(100))
#
# x=input("Enter a exp:")
# print(x)

# y=input("Enter a exp:")[0]
# print(y)

# x=eval(input("Enter a exp:"))
# print(x)

"""scope"""

# x=300
# def add(n):
#     global x
#     x=200
#     print(x)
# add(5)
# print(x)

# x=300
# # def fun():
# #     x=200
# #     def funn():
# #         print(x)
# #     funn()
# #
# # fun()
# # print(x)

#
# def fun1():
#     x="Hello"
#     def fun2():
#         nonlocal x
#         x="Hello world"
#     fun2()
#     return x
# print (fun1())



