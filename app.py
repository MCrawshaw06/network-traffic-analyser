import pandas as pd
import streamlit as st
from scapy.all import rdpcap, IP

#pick out ICMP, TCP, UDP protocols
def protocol(packet): 
    if packet.haslayer(IP):
        if packet[IP].proto == 1:
            return "ICMP"
        elif packet[IP].proto == 6:
            return "TCP"
        elif packet[IP].proto == 17:
            return "UDP"
    return "Other"

#set up for web browser
st.title("Network Traffic Analyser")
file = st.file_uploader("Upload a capture", type="pcap")


if file:
    packets = rdpcap(file)
    source_add = pd.Series([p[IP].src for p in packets if p.haslayer(IP)]).value_counts().head(10)
    counts = pd.Series([protocol(p) for p in packets]).value_counts()
    st.subheader("Protocols")
    st.bar_chart(counts)
    st.subheader("Top source IPs")
    st.bar_chart(source_add, sort=False)
