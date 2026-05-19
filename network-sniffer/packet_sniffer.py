from scapy.all import sniff, IP, TCP, UDP, ICMP
from datetime import datetime

packets_list = []

def process_packet(packet):
    if IP in packet:
        data = {
            "src": packet[IP].src,
            "dst": packet[IP].dst,
            "protocol": "OTHER",
            "length": len(packet),
            "time": datetime.now().strftime("%H:%M:%S")
        }

        if TCP in packet:
            data["protocol"] = "TCP"
        elif UDP in packet:
            data["protocol"] = "UDP"
        elif ICMP in packet:
            data["protocol"] = "ICMP"

        packets_list.append(data)

        # keep only last 20 packets
        if len(packets_list) > 20:
            packets_list.pop(0)

def start_sniffing():
    sniff(prn=process_packet, store=False)


def get_packets():
    return packets_list

