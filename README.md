# NetSentry - Hybrid Network Security Assessment Platform

Built using Python, Nmap, Scapy, PyQt5, and HTML Reporting.

A Python-based cybersecurity platform that combines active network reconnaissance using Nmap with passive packet analysis using Scapy.

---

# Repository Structure

```text
NetSentry/
│
├── screenshots/
│   ├── gui_home.png
│   ├── network_scan.png
│   ├── pcap_analysis.png
│   └── html_report.png
│
├── scanner/
├── risk/
├── reports/
├── pcap/
│
├── gui.py
├── main.py
├── requirements.txt
└── README.md
```

---

# Screenshots

## GUI Dashboard

![GUI Dashboard](screenshots/gui_home.png)

---

## Active Network Assessment

![Network Scan](screenshots/network_scan.png)

---

## Passive Traffic Analysis

![PCAP Analysis](screenshots/pcap_analysis.png)

---

## HTML Security Report

![HTML Report](screenshots/html_report.png)

---

# Overview

NetSentry is a Python-based Hybrid Network Security Assessment Platform designed to combine active network reconnaissance with passive traffic analysis.

The idea behind this project was simple: most beginner projects focus either on network scanning or packet analysis. I wanted to build a single platform that could perform both tasks and present the results in a way that resembles a real-world security assessment workflow.

The project uses Nmap for active network discovery and service enumeration, Scapy for packet capture analysis, PyQt5 for the desktop interface, and HTML reporting for security assessment documentation.

---

# Why I Built This Project

While learning cybersecurity, I noticed that tools like Nmap and Wireshark are often used separately.

Nmap helps answer:

* What systems are alive?
* Which ports are open?
* What services are exposed?

Wireshark and packet analysis help answer:

* What traffic is flowing through the network?
* Which hosts communicate the most?
* Are there any suspicious traffic patterns?

I wanted to understand both perspectives and build a project that combines them into a single workflow.

---

# Project Objectives

* Discover active hosts on a network
* Enumerate open ports and services
* Perform basic risk assessment
* Generate security recommendations
* Analyze PCAP files
* Identify protocol statistics
* Detect basic suspicious traffic patterns
* Generate assessment reports
* Provide both CLI and GUI interfaces

---

# Features

## Active Security Assessment

### Host Discovery

Discovers active systems within a target network using Nmap.

### Port Enumeration

Identifies open TCP ports on discovered hosts.

### Service Detection

Performs service enumeration using Nmap service detection.

Example:

* 22/tcp → SSH
* 80/tcp → HTTP
* 3306/tcp → MySQL

### Risk Assessment Engine

Assigns risk scores based on exposed services.

Examples:

* FTP → Medium Risk
* Telnet → High Risk
* Bind Shell → Critical Risk

### Severity Classification

Maps risk scores to meaningful categories.

* 0–30 → LOW
* 31–70 → MEDIUM
* 71–120 → HIGH
* 120+ → CRITICAL

### Recommendations Engine

Provides remediation guidance based on findings.

Example:

Finding:

```text
Telnet detected
```

Recommendation:

```text
Replace Telnet with SSH
```

---

## Passive Security Assessment

### PCAP Analysis

Analyzes packet capture files using Scapy.

Extracts:

* Total packet count
* Protocol distribution
* Top source IP addresses
* Top destination IP addresses

### Traffic Observation Engine

Generates simple security observations based on captured traffic.

Example:

```text
High ICMP traffic detected
```

---

## Reporting

### HTML Report Generation

Automatically generates an HTML security assessment report containing:

* Target Information
* Risk Score
* Severity
* Findings
* Recommendations
* Open Services

---

## Desktop Application

Built using PyQt5.

Features:

* Start Network Scan
* Analyze PCAP Files
* Unified Results Panel
* Error Handling
* Interactive Interface

---

# Project Architecture

```text
                    NetSentry

                          |
        ----------------------------------
        |                                |
        |                                |
   Active Analysis                 Passive Analysis
        |                                |
        |                                |
      Nmap                           Scapy
        |                                |
        |                                |
 Host Discovery                 PCAP Analysis
 Port Enumeration               Protocol Statistics
 Service Detection              Top Talkers
 Risk Assessment                Security Observations
        |
        |
 Recommendations
        |
        |
 HTML Reports
        |
        |
      GUI
```

---

# Technologies Used

* Python
* Nmap
* python-nmap
* Scapy
* PyQt5
* HTML
* VMware
* Kali Linux
* Metasploitable2

---

# Challenges Faced During Development

### Environment Issues

Kali Linux uses an externally managed Python environment, which initially prevented package installation through pip.

Solution:

* Created a Python virtual environment
* Installed dependencies inside the venv

### Network Discovery Issues

Initially scanned VMware virtual network ranges and received misleading results where nearly every address appeared active.

Investigation revealed:

* VMware NAT infrastructure was being scanned
* The chosen subnet was not suitable for service enumeration

Solution:

* Switched to a dedicated lab environment
* Deployed Metasploitable2 for testing

### Service Detection Problems

Early versions only displayed open ports.

Example:

```text
22 Open
80 Open
```

This lacked context.

Solution:

Implemented service detection using Nmap service enumeration.

### Risk Classification Challenges

The first implementation only displayed raw scan data.

Problem:

Users had to manually interpret security exposure.

Solution:

Created a rule-based risk assessment engine and severity classification model.

### Input Validation Issues

Invalid or unreachable targets were incorrectly generating low-risk results.

Solution:

Added host validation and unreachable target detection.

### GUI Integration

Initially the project existed as multiple independent scripts.

Solution:

Integrated network scanning and PCAP analysis into a unified PyQt5 desktop application.

---

# What I Learned

This project helped me gain hands-on experience with:

* Network reconnaissance
* Service enumeration
* Risk assessment concepts
* Packet analysis
* Python project structuring
* GUI development
* Report generation
* Error handling
* Building modular cybersecurity tools

More importantly, it helped me understand how security tools are designed rather than simply how to use them.

---

# Future Improvements

Potential future enhancements include:

* Export to PDF reports
* Advanced anomaly detection
* CVE enrichment
* Dark mode dashboard
* Real-time packet monitoring
* Threat intelligence integration
* Historical scan comparison

---

# Disclaimer

This project was developed and tested in an isolated lab environment using Metasploitable2 and virtualized systems.

It is intended for educational, research, and authorized security testing purposes only.

---

# Author

**Rishabh Joshi**

Cybersecurity enthusiast focused on hands-on learning through practical projects, network security, threat analysis, and security automation.

This project was built from scratch as part of a self-driven effort to understand how real-world security assessment tools combine active reconnaissance, passive traffic analysis, risk evaluation, and reporting workflows into a single platform.
