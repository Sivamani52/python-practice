# s=open('demo.txt',mode='r')
# print(s.read())
# s.close()




# s=open("demo.txt",mode="r")
# print(s.read())
# s.close()
#
#
#
# s=open("demo.txt",mode="w")
# s.write("Siva is bad boy")
# s.close()
#
# s=open("demo.txt",mode="r+")
# print(s.read())
# s.write("\tI am very very bad boy")
# print(s.read())
# s.close()

s=open("demo.txt",mode="w+")
s.write("\tI am a good boy")
s.seek(0)
print(s.read())




