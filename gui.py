import sys

from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QPushButton,
    QLineEdit,
    QTextEdit,
    QVBoxLayout,
    QFileDialog
)

from scanner.port_scan import scan_ports
from risk.risk_engine import calculate_risk
from pcap.pcap_analyzer import analyze_pcap


class NetSentryGUI(QWidget):

    def __init__(self):

        super().__init__()

        self.init_ui()

    def init_ui(self):

        self.setWindowTitle("NetSentry")

        self.resize(800, 600)

        self.title = QLabel(
            "NetSentry Hybrid Security Platform"
        )

        self.target_input = QLineEdit()

        self.target_input.setPlaceholderText(
            "Enter Target IP"
        )

        self.scan_button = QPushButton(
            "Start Network Scan"
        )

        self.scan_button.clicked.connect(
            self.run_scan
        )

        self.pcap_button = QPushButton(
            "Analyze PCAP"
        )

        self.pcap_button.clicked.connect(
            self.run_pcap_analysis
        )

        self.output = QTextEdit()

        self.output.setReadOnly(True)

        layout = QVBoxLayout()

        layout.addWidget(self.title)

        layout.addWidget(self.target_input)

        layout.addWidget(self.scan_button)

        layout.addWidget(self.pcap_button)

        layout.addWidget(self.output)

        self.setLayout(layout)

    def run_scan(self):

        target = self.target_input.text().strip()

        self.output.clear()

        result = scan_ports(target)

        if not result:

            self.output.append(
                "ERROR: Host unreachable or no services found."
            )

            return

        all_services = []

        for host in result:

            self.output.append(
                f"\nHost: {host}"
            )

            for service in result[host]:

                all_services.append(service)

                self.output.append(
                    f"Port {service['port']} "
                    f"({service['service']}) Open"
                )

        if len(all_services) == 0:

            self.output.append(
                "No services discovered."
            )

            return

        risk_score, severity, findings, recommendations = (
            calculate_risk(all_services)
        )

        self.output.append(
            "\n========== RISK REPORT =========="
        )

        self.output.append(
            f"\nRisk Score: {risk_score}"
        )

        self.output.append(
            f"Severity: {severity}"
        )

        self.output.append(
            "\nFindings:"
        )

        for finding in findings:

            self.output.append(
                f"- {finding}"
            )

        self.output.append(
            "\nRecommendations:"
        )

        for recommendation in recommendations:

            self.output.append(
                f"- {recommendation}"
            )

    def run_pcap_analysis(self):

        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select PCAP File",
            "",
            "PCAP Files (*.pcap *.pcapng)"
        )

        if not file_path:

            return

        self.output.clear()

        try:

            (
                total_packets,
                protocols,
                source_ips,
                destination_ips,
                observations
            ) = analyze_pcap(file_path)

            self.output.append(
                "===== PCAP ANALYSIS =====\n"
            )

            self.output.append(
                f"Total Packets: {total_packets}\n"
            )

            self.output.append(
                "Protocols:"
            )

            for protocol, count in protocols.items():

                self.output.append(
                    f"{protocol}: {count}"
                )

            self.output.append(
                "\nTop Source IPs:"
            )

            for ip, count in source_ips.most_common(5):

                self.output.append(
                    f"{ip}: {count}"
                )

            self.output.append(
                "\nTop Destination IPs:"
            )

            for ip, count in destination_ips.most_common(5):

                self.output.append(
                    f"{ip}: {count}"
                )

            self.output.append(
                "\nSecurity Observations:"
            )

            if len(observations) == 0:

                self.output.append(
                    "No suspicious patterns detected."
                )

            else:

                for observation in observations:

                    self.output.append(
                        f"- {observation}"
                    )

        except Exception as e:

            self.output.append(
                f"PCAP Analysis Error: {e}"
            )


app = QApplication(sys.argv)

window = NetSentryGUI()

window.show()

sys.exit(app.exec_())
