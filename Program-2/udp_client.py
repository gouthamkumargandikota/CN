import socket
client=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
client.sendto(b"TIME",("127.0.0.1",5001))
print("Time request sent to server")
data,addr=client.recvfrom(1024)
print("Current time:",data.decode())
client.close()
 
