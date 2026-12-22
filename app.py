import pandas as pd
import streamlit as st
from scapy.all import rdpcap, IP

def protocol(packet):
    if packet.haslayer(IP):
        if packet[IP].proto == 1:
            return "ICMP"
        elif packet[IP].proto == 6:
            return "TCP"
        elif packet[IP].proto == 17:
            return "UDP"
    return "Other"

st.title("Network Traffic Analyser")
file = st.file_uploader("Upload a capture", type="pcap")

if file:
    counts = pd.Series([protocol(p) for p in rdpcap(file)]).value_counts()
    st.bar_chart(counts)