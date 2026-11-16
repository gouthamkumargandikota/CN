import socket
from datetime import datetime
server=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
server.bind(("127.0.0.1",5001))
print("UDP Time Server is waiting...")
data,addr=server.recvfrom(1024)
print("Request reciever from client")
current_time=datetime.now().strftime("%d-%m-%Y%H:%M:%S")
server.sendto(current_time.encode(),addr)
print("Time sent:",current_time)
server.close()
