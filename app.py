import pandas as pd
import streamlit as st
from scapy.all import rdpcap, TCP, UDP, ICMP

def protocol(packet):
    for layer in (ICMP, TCP, UDP):
        if packet.haslayer(layer):
            return layer.__name__
    return "Other"

st.title("Network Traffic Analyser")
file = st.file_uploader("Upload a capture", type="pcap")

if file:
    counts = pd.Series([protocol(p) for p in rdpcap(file)]).value_counts()
    st.bar_chart(counts)