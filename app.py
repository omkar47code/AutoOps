
from flask import Flask, render_template_string, jsonify
import psutil
import subprocess
import datetime
import os

app = Flask(__name__)

INCIDENT_LOG = "/opt/autoops/logs/incidents.log"

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="refresh" content="10">
<title>AutoOps | Infrastructure Monitor</title>
<style>
* { box-sizing: border-box; }
body {
    margin: 0;
    background: #0b1120;
    color: #e5e7eb;
    font-family: Arial, sans-serif;
}
header {
    padding: 24px 5%;
    background: #111c30;
    border-bottom: 1px solid #25334a;
    display: flex;
    justify-content: space-between;
    align-items: center;
}
.brand { font-size: 25px; font-weight: bold; color: #38bdf8; }
.subtitle { color: #94a3b8; font-size: 12px; margin-top: 5px; }
.status {
    color: #4ade80;
    background: #123524;
    padding: 9px 14px;
    border-radius: 20px;
    font-size: 12px;
}
main { max-width: 1200px; margin: auto; padding: 30px 5%; }
.section-title { margin: 28px 0 16px; font-size: 17px; }
.grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 18px;
}
.card {
    background: #152238;
    border: 1px solid #273750;
    border-radius: 12px;
    padding: 22px;
}
.card-label { color: #94a3b8; font-size: 13px; }
.metric { font-size: 34px; font-weight: bold; margin: 14px 0; }
.track {
    height: 7px;
    background: #293950;
    border-radius: 10px;
    overflow: hidden;
}
.fill { height: 100%; border-radius: 10px; background: #38bdf8; }
.good { color: #4ade80; }
.warning { color: #fbbf24; }
.bad { color: #f87171; }
.service {
    display: flex;
    justify-content: space-between;
    padding: 15px 0;
    border-bottom: 1px solid #273750;
}
.info { color: #94a3b8; font-size: 13px; margin-top: 12px; }
.incident {
    padding: 13px;
    background: #1c2b40;
    border-radius: 8px;
    margin-top: 10px;
    font-size: 13px;
    overflow-wrap: anywhere;
}
.empty { color: #4ade80; padding: 15px 0; }
footer {
    color: #64748b;
    text-align: center;
    padding: 25px;
    font-size: 12px;
}
</style>
</head>
<body>
<header>
    <div>
        <div class="brand">AUTOOPS</div>
        <div class="subtitle">INFRASTRUCTURE MONITORING PLATFORM</div>
    </div>
    <div class="status">● SYSTEM ONLINE</div>
</header>

<main>
    <div class="info">
        Host: {{ hostname }} &nbsp; | &nbsp;
        Updated: {{ updated }}
    </div>

    <h2 class="section-title">System Overview</h2>
    <div class="grid">
        {% for item in metrics %}
        <div class="card">
            <div class="card-label">{{ item.name }}</div>
            <div class="metric {{ item.color }}">{{ item.value }}%</div>
            <div class="track">
                <div class="fill" style="width: {{ item.value }}%"></div>
            </div>
            <div class="info">{{ item.description }}</div>
        </div>
        {% endfor %}
    </div>

    <h2 class="section-title">Infrastructure Health</h2>
    <div class="grid">
        <div class="card">
            <div class="card-label">SSH Service</div>
            <div class="metric {{ ssh_color }}">{{ ssh_status }}</div>
        </div>
        <div class="card">
            <div class="card-label">Firewall</div>
            <div class="metric {{ firewall_color }}">{{ firewall_status }}</div>
        </div>
        <div class="card">
            <div class="card-label">System Uptime</div>
            <div class="metric">{{ uptime }}</div>
            <div class="info">Load average: {{ load }}</div>
        </div>
    </div>

    <h2 class="section-title">Recent Incidents</h2>
    <div class="card">
        {% if incidents %}
            {% for incident in incidents %}
                <div class="incident">{{ incident }}</div>
            {% endfor %}
        {% else %}
            <div class="empty">✓ No recent incidents recorded</div>
        {% endif %}
    </div>
</main>

<footer>
    AUTOOPS · Autonomous Infrastructure Monitoring & Self-Healing
    <br>Refresh interval: 10 seconds
</footer>
</body>
</html>
"""

def service_status(name):
    result = subprocess.run(
        ["/usr/bin/systemctl", "is-active", name],
        capture_output=True, text=True
    )
    return "RUNNING" if result.stdout.strip() == "active" else "STOPPED"

def get_color(value):
    if value >= 80:
        return "bad"
    if value >= 60:
        return "warning"
    return "good"

@app.route("/")
def dashboard():
    cpu = psutil.cpu_percent(interval=0.3)
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage("/")

    ssh = service_status("sshd")
    firewall = service_status("firewalld")

    incidents = []
    if os.path.exists(INCIDENT_LOG):
        with open(INCIDENT_LOG, "r") as file:
            incidents = file.readlines()[-5:][::-1]

    uptime_seconds = int(datetime.datetime.now().timestamp() - psutil.boot_time())
    uptime = str(datetime.timedelta(seconds=uptime_seconds)).split(".")[0]

    load = ", ".join(str(round(x, 2)) for x in os.getloadavg())

    metrics = [
        {"name": "CPU Usage", "value": round(cpu),
         "color": get_color(cpu), "description": "Processor utilization"},
        {"name": "RAM Usage", "value": round(memory.percent),
         "color": get_color(memory.percent), "description": "Memory utilization"},
        {"name": "Disk Usage", "value": round(disk.percent),
         "color": get_color(disk.percent), "description": "Root filesystem"}
    ]

    return render_template_string(
        HTML,
        hostname=os.uname().nodename,
        updated=datetime.datetime.now().strftime("%d %b %Y, %H:%M:%S"),
        metrics=metrics,
        ssh_status=ssh,
        firewall_status=firewall,
        ssh_color="good" if ssh == "RUNNING" else "bad",
        firewall_color="good" if firewall == "RUNNING" else "bad",
        uptime=uptime,
        load=load,
        incidents=incidents
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

