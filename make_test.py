from scapy.all import IP, TCP, wrpcap

packets = [IP(src="10.0.0.5", dst="10.0.0.1") / TCP(dport=port) for port in range(1, 31)]
wrpcap("scan_test.pcap", packets)