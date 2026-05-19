from scapy.all import *
def handler(packet):
    packet.show()
    print("="*60)
sniff(iface="enp0s3",filter="port 53", prn=handler, store=0)