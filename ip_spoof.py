from scapy.all import *
import random
import time

target_ip = "192.168.56.1"
payload='hello'

while True:
    packet = IP(
        src=f"192.168.1.{random.randint(1,254)}",
        dst=target_ip
    ) / TCP(
        sport=RandShort(),
        dport=80,
        flags="S"
    )/ payload

    send(packet)
    time.sleep(1)
    
    
## tcp.flags.syn == 1