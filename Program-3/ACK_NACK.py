import random

packets = [1, 2, 3, 4, 5]

for packet in packets:

    print("\nSender: Sending packet", packet)

    if random.random() < 0.3:

        print("Receiver: Packet lost")

        print("Sender: No ACK received, retransmitting packet", packet)

        print("Receiver: Packet received")

        print("Receiver: Sending ACK")

        print("Sender: ACK received")

    else:

        print("Receiver: Packet received")

        if random.random() < 0.2:

            print("Receiver: Sending NACK")

            print("Sender: NACK received, retransmitting packet", packet)

            print("Receiver: Packet received correctly")

            print("Receiver: Sending ACK")

        else:

            print("Receiver: Sending ACK")

        print("Sender: ACK received")

print("\nAll packets transmitted successfully")
