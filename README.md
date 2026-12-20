
# CodeAlpha Basic Network Sniffer

## Project Overview

This project is developed as part of the CodeAlpha
Cyber Security Internship.

The Basic Network Sniffer is a Python-based network
monitoring project using the socket library.

## Features

- UDP packet reception
- Source IP identification
- Destination IP identification
- Source and destination port identification
- Protocol identification
- Packet size calculation
- Packet metadata logging

## Technologies Used

- Python
- Socket Library
- VS Code
- Android Termux

## How It Works

The program creates a UDP socket and listens on
127.0.0.1 port 9999.

When a UDP datagram is sent to this address,
the program receives it and displays its metadata.

The captured metadata is saved in captured_packets.txt.

## How to Run

Run:

python sniffer.py

## Testing

Send a UDP test datagram to the listening port
using a second terminal.

## Important Limitation

This implementation monitors UDP datagrams deliberately
sent to its local listening socket. It does not capture
all network traffic or operate in promiscuous mode.

## Internship

CodeAlpha Cyber Security Internship

Task 1: Basic Network Sniffer
