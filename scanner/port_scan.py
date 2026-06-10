import nmap


def scan_ports(target_ip):

    scanner = nmap.PortScanner()

    try:

        scanner.scan(
            target_ip,
            arguments="-sS -sV"
        )

    except Exception:

        return {}

    results = {}

    for host in scanner.all_hosts():

        services = []

        if "tcp" in scanner[host]:

            for port in scanner[host]["tcp"]:

                state = scanner[host]["tcp"][port]["state"]

                if state == "open":

                    service_name = scanner[host]["tcp"][port]["name"]

                    services.append({
                        "port": port,
                        "service": service_name
                    })

        if len(services) > 0:

            results[host] = services

    return results
