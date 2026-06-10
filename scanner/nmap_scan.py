import nmap


def scan_network(target):

    scanner = nmap.PortScanner()

    scanner.scan(
        hosts=target,
        arguments='-sn'
    )

    hosts = []

    for host in scanner.all_hosts():

        hosts.append(host)

    return hosts
