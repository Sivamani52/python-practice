import socket
s=socket.socket()
print("Socket cretaed")

s.bind(("localhost",9999))
s.listen(3)

print("Waitng for connections")

while True:
   c,add= s.accept()
   print("Connected with ",add)
   s.send(bytes("welcome to my world","utf-8"))
   c.close()
