from flask import Flask, render_template_string
import subprocess
import datetime

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>AutoOps Dashboard</title>
    <meta http-equiv="refresh" content="10">
    <style>
        body {
            background: #101827;
            color: white;
            font-family: Arial;
            padding: 30px;
        }
        h1 { color: #38bdf8; }
        .card {
            background: #1e293b;
            padding: 20px;
            margin: 15px 0;
            border-radius: 10px;
        }
    </style>
</head>
<body>
    <h1>AutoOps Monitoring Dashboard</h1>
    <p>Last updated: {{ time }}</p>

    {% for name, value in metrics.items() %}
    <div class="card">
        <h2>{{ name }}</h2>
        <h3>{{ value }}</h3>
    </div>
    {% endfor %}
</body>
</html>
"""

def get_output(command):
    return subprocess.check_output(
        command, text=True
    ).strip()

@app.route("/")
def dashboard():
    metrics = {
        "Hostname": get_output(["hostname"]),
        "Uptime": get_output(["uptime", "-p"]),
        "Memory": get_output(["free", "-h"]),
        "Disk": get_output(["df", "-h", "/"]),
    }

    return render_template_string(
        HTML,
        metrics=metrics,
        time=datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
