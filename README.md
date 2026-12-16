# AutoOps
### Autonomous Infrastructure Monitoring & Self-Healing Platform

AutoOps is a Linux-based infrastructure monitoring and self-healing platform built on Red Hat Enterprise Linux (RHEL). It continuously monitors system health, detects resource-related issues, automatically recovers failed services, and provides a web-based monitoring dashboard.

## Project Overview

AutoOps automates essential Linux system administration tasks through Bash scripting, systemd timers, Python, and Flask.

The platform monitors CPU, memory, disk usage, and critical services. It records incidents, performs automated service recovery, and displays system health information through a web dashboard.

## Key Features

- **System Monitoring:** Tracks CPU, RAM, disk usage, uptime, and system load.
- **Service Monitoring:** Checks the health of SSH and firewalld services.
- **Automated Recovery:** Attempts to restart failed critical services.
- **Incident Management:** Records monitoring alerts and recovery events.
- **Centralized Logging:** Maintains system health and incident logs.
- **Log Rotation:** Uses logrotate to manage historical logs.
- **Web Dashboard:** Displays live system information through a Flask application.
- **Scheduled Execution:** Uses systemd timers to automate monitoring and recovery.

## Technology Stack

| Technology | Purpose |
|---|---|
| Red Hat Enterprise Linux 10 | Operating system |
| Bash | Monitoring and recovery scripts |
| Python 3 | Dashboard backend |
| Flask | Web framework |
| systemd | Service and timer management |
| Git & GitHub | Version control |
| logrotate | Log management |
| firewalld | Firewall management |

## Architecture

```text
              Linux Infrastructure
                       |
                       v
               AutoOps Monitoring
                       |
          +------------+------------+
          |            |            |
         CPU          RAM          Disk
          |            |            |
          +------------+------------+
                       |
                Service Checks
                       |
                       v
                Incident Logging
                       |
             +---------+---------+
             |                   |
             v                   v
       Health Logs         Recovery Engine
                                 |
                                 v
                         Service Restart
                                 |
                                 v
                         Recovery Logs

                Flask Web Dashboard
                         |
                         v
                  Browser Interface
```

## Project Structure

```text
AutoOps/
├── app.py
├── scripts/
│   ├── monitor.sh
│   └── recovery.sh
├── logs/
│   ├── system-health.log
│   └── incidents.log
├── config/
├── .gitignore
└── README.md
```

Runtime logs and the Python virtual environment are excluded from Git.

## Monitoring and Recovery

AutoOps uses scheduled systemd timers to execute monitoring and recovery tasks.

- Monitoring runs every 5 minutes.
- Recovery checks run every 5 minutes.
- CPU, RAM, and disk usage thresholds are configured at 80%.
- Failed SSH and firewalld services trigger recovery attempts.
- Monitoring and recovery events are recorded in log files.

**Note:** Monitoring and recovery currently operate on separate schedules. Recovery is not immediately triggered by a monitoring alert.

## Validation and Testing

The following tests were performed:

| Test | Result |
|---|---|
| CPU threshold alert | Passed |
| RAM threshold alert | Passed |
| Disk threshold alert | Passed |
| Incident logging | Passed |
| Automatic service recovery | Passed |
| Dashboard HTTP response | Passed |
| Dashboard service after reboot | Passed |
| systemd timer validation | Passed |

## Installation

### Requirements

- Red Hat Enterprise Linux 10
- Python 3
- Bash
- systemd
- Git
- Flask

### Clone the repository

```bash
git clone https://github.com/omkar47code/AutoOps.git
cd AutoOps
```

### Python environment

```bash
python3 -m venv venv
source venv/bin/activate
pip install flask
```

### Run the dashboard

```bash
python app.py
```

Open the following address in your browser:

```text
http://localhost:5000
```

The monitoring and recovery scripts require appropriate system permissions and systemd configuration before they can operate as services.

## Future Improvements

- Email and notification-based alerts.
- Historical monitoring charts.
- More detailed service health checks.
- Configurable monitoring thresholds.
- Role-based dashboard access.
- Improved security and production deployment.

## Author

**Vyankatesh Jahagirdar**

GitHub: https://github.com/omkar47code

---

*AutoOps — Monitor. Detect. Recover.*
