def calculate_risk(services):

    risk_score = 0

    findings = []

    recommendations = []

    risk_rules = {
        "ftp": (20, "FTP service detected"),
        "telnet": (30, "Telnet service detected"),
        "mysql": (10, "MySQL service exposed"),
        "postgresql": (10, "PostgreSQL service exposed"),
        "exec": (25, "Remote execution service detected"),
        "login": (25, "Remote login service detected"),
        "bindshell": (50, "Bind shell detected"),
        "vnc": (15, "VNC service exposed"),
        "irc": (10, "IRC service detected")
    }

    for service in services:

        service_name = service["service"]

        if service_name in risk_rules:

            score, finding = risk_rules[service_name]

            risk_score += score

            findings.append(finding)

            if service_name == "ftp":
                recommendations.append(
                    "Replace FTP with SFTP or FTPS"
                )

            elif service_name == "telnet":
                recommendations.append(
                    "Replace Telnet with SSH"
                )

            elif service_name == "mysql":
                recommendations.append(
                    "Restrict MySQL access to trusted hosts"
                )

            elif service_name == "postgresql":
                recommendations.append(
                    "Restrict PostgreSQL access to trusted hosts"
                )

            elif service_name == "bindshell":
                recommendations.append(
                    "Remove exposed bind shell immediately"
                )

            elif service_name == "vnc":
                recommendations.append(
                    "Protect VNC with strong authentication"
                )

            elif service_name == "exec":
                recommendations.append(
                    "Disable legacy remote execution services"
                )

            elif service_name == "login":
                recommendations.append(
                    "Disable legacy remote login services"
                )

    if risk_score <= 30:
        severity = "LOW"

    elif risk_score <= 70:
        severity = "MEDIUM"

    elif risk_score <= 120:
        severity = "HIGH"

    else:
        severity = "CRITICAL"

    return risk_score, severity, findings, recommendations
