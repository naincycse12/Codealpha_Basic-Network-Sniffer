
import socket
from datetime import datetime

HOST = "127.0.0.1"
PORT = 9999

LOG_FILE = "captured_packets.txt"


def save_packet(packet_info):
    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(packet_info + "\n")


def start_sniffer():

    print("=" * 50)
    print("CODEALPHA - BASIC NETWORK SNIFFER")
    print("=" * 50)

    print(f"Listening address : {HOST}")
    print(f"Listening port    : {PORT}")
    print("Protocol          : UDP")
    print("Status            : RUNNING")
    print("-" * 50)

    packet_count = 0

    # Create a UDP socket
    sock = socket.socket(
        socket.AF_INET,
        socket.SOCK_DGRAM
    )

    try:
        sock.bind((HOST, PORT))

        print("Waiting for UDP packets...")
        print("Press CTRL+C to stop.\n")

        while True:

            data, source = sock.recvfrom(4096)

            packet_count += 1

            source_ip = source[0]
            source_port = source[1]

            destination_ip, destination_port = sock.getsockname()

            packet_size = len(data)

            timestamp = datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )

            packet_info = (
                f"Packet Number : {packet_count}\n"
                f"Time          : {timestamp}\n"
                f"Source IP     : {source_ip}\n"
                f"Source Port   : {source_port}\n"
                f"Destination IP: {destination_ip}\n"
                f"Destination Port: {destination_port}\n"
                f"Protocol      : UDP\n"
                f"Packet Size   : {packet_size} bytes\n"
                f"{'-' * 40}"
            )

            print(packet_info)

            save_packet(packet_info)

    except KeyboardInterrupt:
        print("\nSniffer stopped by user.")

    except OSError as error:
        print("Network error:", error)

    finally:
        sock.close()
        print("Socket closed.")
        print("Total packets received:", packet_count)


if __name__ == "__main__":
    start_sniffer()
