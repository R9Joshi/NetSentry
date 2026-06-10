def generate_html_report(
    target,
    services,
    risk_score,
    severity,
    findings,
    recommendations
):

    html = f"""
<!DOCTYPE html>
<html>

<head>

<title>NetSentry Report</title>

<style>

body {{
    font-family: Arial, sans-serif;
    background-color: #f4f6f9;
    margin: 40px;
}}

.header {{
    text-align: center;
    margin-bottom: 30px;
}}

.card {{
    background: white;
    padding: 20px;
    margin-bottom: 20px;
    border-radius: 10px;
    box-shadow: 0px 2px 10px rgba(0,0,0,0.1);
}}

.score {{
    font-size: 42px;
    font-weight: bold;
}}

.critical {{
    background: #d9534f;
    color: white;
    padding: 10px;
    border-radius: 5px;
}}

.high {{
    background: #f0ad4e;
    color: white;
    padding: 10px;
    border-radius: 5px;
}}

.medium {{
    background: #5bc0de;
    color: white;
    padding: 10px;
    border-radius: 5px;
}}

.low {{
    background: #5cb85c;
    color: white;
    padding: 10px;
    border-radius: 5px;
}}

table {{
    width: 100%;
    border-collapse: collapse;
}}

th {{
    background: #343a40;
    color: white;
}}

th,
td {{
    border: 1px solid #ddd;
    padding: 12px;
}}

</style>

</head>

<body>

<div class="header">
    <h1>NetSentry</h1>
    <h2>Security Assessment Report</h2>
</div>

<div class="card">

    <h2>Target</h2>
    <p>{target}</p>

</div>

<div class="card">

    <h2>Risk Summary</h2>

    <p class="score">{risk_score}</p>

    <span class="{severity.lower()}">
        {severity}
    </span>

</div>

<div class="card">

    <h2>Open Services</h2>

    <table>

        <tr>
            <th>Port</th>
            <th>Service</th>
        </tr>
"""

    for service in services:

        html += f"""
<tr>
    <td>{service['port']}</td>
    <td>{service['service']}</td>
</tr>
"""

    html += """
    </table>

</div>

<div class="card">

<h2>Findings</h2>

<ul>
"""

    for finding in findings:

        html += f"<li>{finding}</li>"

    html += """
</ul>

</div>

<div class="card">

<h2>Recommendations</h2>

<ul>
"""

    for recommendation in recommendations:

        html += f"<li>{recommendation}</li>"

    html += """
</ul>

</div>

</body>

</html>
"""

    with open("report.html", "w") as report:

        report.write(html)

    print("\nHTML Report Generated: report.html")
