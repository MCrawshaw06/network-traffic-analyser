# network-traffic-analyser
A python app that analyses network packets, with the aim of identifying potentially suspicious activity.

## Features
- upload a .pcap file
- classify IPv4 packets as TCP, UDP or ICMP, including fragments
- chart the protocol counts
- show the top source IP addresses
- warn about possible port scans (one IP trying more than 20 TCP ports)

## Testing
- run 'python make_test.py' to create a sample capture containing a port scan, then upload 'scan_test.pcap' to the app

## Limitations
- only analyses IPv4
- a busy server replying to many connections can trigger a false port warning

## Planned
- traffic over time
- IPv6 support

## How to run
  pip install scapy streamlit pandas
  streamlit run app.py

**Status:** in progress
