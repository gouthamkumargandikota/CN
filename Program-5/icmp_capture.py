
from scapy.all import sniff, IP, ICMP

def packet_callback(packet):

    if packet.haslayer(IP) and packet.haslayer(ICMP):

        ip = packet[IP]
        icmp = packet[ICMP]

        print("\n----- IP HEADER -----")
        print("Source IP Address:", ip.src)
        print("Destination IP Address:", ip.dst)
        print("IP Version:", ip.version)
        print("Header Length:", ip.ihl)
        print("TTL:", ip.ttl)
        print("Protocol:", ip.proto)
        print("IP Checksum:", ip.chksum)

        print("\n----- ICMP HEADER -----")
        print("ICMP Type:", icmp.type)
        print("ICMP Code:", icmp.code)
        print("ICMP Checksum:", icmp.chksum)
        print("Identifier:", icmp.id)
        print("Sequence Number:", icmp.seq)

        print("-----------------------------")


print("Waiting for ICMP packets...")
print("Run a ping command in another CMD window.")

sniff(
    filter="icmp",
    prn=packet_callback,
    count=4,
    store=False
)

print("\nPacket capturing completed.")
