# network-traffic-analyser
A python app that analyses network packets, with the aim of identifying potentially suspicious activity.

## Features
- upload a .pcap file
- classify IPv4 packets as TCP, UDP or ICMP, including fragments
- chart the protocol counts
- show the top source IP addresses

## Planned
- traffic over time
- port scan detection
- IPv6 support

## How to run
  pip install scapy streamlit pandas
  streamlit run app.py

**Status:** in progress
