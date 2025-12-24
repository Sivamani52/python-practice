student=int(input("Ente the no. of students: "))
j=student
i=1
for i in range(1,j+1):
    maths=int(input(f"Enter the maths marks of student{i}:"))
    telugu=int(input(f"Enter the telugu marks of student{i}:"))
    hindi=int(input(f"Enter the Hindi marks of student{i}: "))
    english=int(input(f"Enter the english marks of student{i}: "))
    social_studies=int(input(f"Enter the Social studies marks of student{i}: "))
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
    i+=1