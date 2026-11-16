
import random

total_packets = 5
window_size = 3
packet = 1

while packet <= total_packets:
    end = min(packet + window_size - 1, total_packets)

    print("\nSending packets", packet, "to", end)
    lost = 0

    for i in range(packet, end + 1):
        print("Sending packet", i)

        if random.random() < 0.3:
            lost = i
            print("Packet", i, "lost!")
            break
        else:
            print("ACK received for packet", i)

    if lost != 0:
        print("Go-Back-N: Retransmitting from packet", lost)
        packet = lost
    else:
        packet = end + 1

print("\nAll packets transmitted successfully")
