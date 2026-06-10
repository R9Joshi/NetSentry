from scapy.all import rdpcap
from collections import Counter


def analyze_pcap(file_path):

    packets = rdpcap(file_path)

    total_packets = len(packets)

    protocols = Counter()

    source_ips = Counter()

    destination_ips = Counter()

    for packet in packets:

        if packet.haslayer("IP"):

            source_ips[packet["IP"].src] += 1

            destination_ips[packet["IP"].dst] += 1

            proto = packet["IP"].proto

            if proto == 6:
                protocols["TCP"] += 1

            elif proto == 17:
                protocols["UDP"] += 1

            elif proto == 1:
                protocols["ICMP"] += 1

            else:
                protocols["OTHER"] += 1

    observations = []

    if protocols["ICMP"] > 10:
        observations.append(
            "High ICMP traffic detected"
        )

    if protocols["UDP"] > 20:
        observations.append(
            "High UDP traffic detected"
        )

    return (
        total_packets,
        protocols,
        source_ips,
        destination_ips,
        observations
    )
