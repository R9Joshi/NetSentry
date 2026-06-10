from scanner.port_scan import scan_ports
from risk.risk_engine import calculate_risk
from reports.report_generator import generate_html_report

target = input("Enter IP: ")

result = scan_ports(target)

if not result:

    print("\n[ERROR] No hosts found or target unreachable.")

    exit()

all_services = []

for host in result:

    print(f"\nHost: {host}")

    for service in result[host]:

        all_services.append(service)

        print(
            f"Port {service['port']} "
            f"({service['service']}) Open"
        )

if len(all_services) == 0:

    print("\n[ERROR] No open services discovered.")

    exit()

risk_score, severity, findings, recommendations = calculate_risk(
    all_services
)

print("\n========== RISK REPORT ==========")

print(f"\nRisk Score: {risk_score}")
print(f"Severity: {severity}")

print("\nFindings:")

for finding in findings:
    print(f"- {finding}")

print("\nRecommendations:")

for recommendation in recommendations:
    print(f"- {recommendation}")

generate_html_report(
    target,
    all_services,
    risk_score,
    severity,
    findings,
    recommendations
)
