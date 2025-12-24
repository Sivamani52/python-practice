# # {
# # Driver Code Starts
# # Initial Template for Python 3
#
# # } Driver Code Ends
# # User function Template for python3
# a = int(input("enter the value a"))
# b = int(input("entre the value b"))
#
#
# # Function to check value and
# # return accordingly
# def check_status(a, b, flag):
#     ##Your code here
#     ##Either True or False is returned
#     if a<0 & b >= 0:
#         flag = False
#     elif a>=0 & b<0:
#         flag=False
#     else:
#         flag = True
#     print(flag)
#
#
# check_status(1,2,"True")


# celcius=float(input("Enter celcius:"))
# forenheat=(celcius*9/5)+32
# print(forenheat)

# import calendar
# year=int(input("Enter the year:"))
# month=int(input("Enter the month:"))
# x=calendar.month(year,month)
# print(x)

import json
details={
         "name":"siva",
          "age":19,
           "parents":[
               {"Daddy":"Ballaih",
                "Mother":"Swathi"
                }
           ],
          "bro":[
              {
                  "sasi":9,
                  "rutwi":5,
                  "Hansi":3
              }
          ]


}
print(details)
x=json.dumps(details,indent=4)
print(x)


# class student:
#     def __init__(self,name,roll_no):
#         self.name=name
#         self.roll_no=roll_no
#         self.lap=self.laptop()
#
#
#     def show(self):
#         print(f"My name is {self.name} and roll no is:{self.roll_no}")
#         self.lap.show()
#
#     class laptop:
#         def __init__(self):
#             self.brand="Dell"
#             self.cpu="i5"
#             self.ram="16GB"
#
#         def show(self):
#             print(self.brand,self.cpu,self.ram)
#
# s1=student("Siva",200)
# s1.show


import socket