from pcap.pcap_analyzer import analyze_pcap

(
    total_packets,
    protocols,
    source_ips,
    destination_ips,
    observations
) = analyze_pcap("test.pcap")

print("\n===== PCAP ANALYSIS =====\n")

print(f"Total Packets: {total_packets}")

print("\nProtocols:")

for protocol, count in protocols.items():

    print(f"{protocol}: {count}")

print("\nTop Source IPs:")

for ip, count in source_ips.most_common(5):

    print(f"{ip}: {count}")

print("\nTop Destination IPs:")

for ip, count in destination_ips.most_common(5):

    print(f"{ip}: {count}")

print("\nSecurity Observations:")

if len(observations) == 0:

    print("No suspicious patterns detected.")

else:

    for observation in observations:

        print(f"- {observation}")
