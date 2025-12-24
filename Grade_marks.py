maths=int(input("Enter the maths marks of student: "))
telugu=int(input("Enter the telugu marks of student:"))
hindi=int(input("Enter the Hindi marks of student: "))
english=int(input("Enter the english marks of student: "))
social_studies=int(input("Enter the Social studies marks of student: "))
total=(maths+telugu+hindi+english+social_studies)
avg=(total)/500*100
if(avg>90):
   print("The student has A grade")
elif(avg>60 and avg<90):
   print("the student has B grade")
elif(avg<60 and avg>30):
   print("the student is pass in exam")
else:
   print("Faile in exam")