
#!/bin/bash

LOG="/opt/autoops/logs/system-health.log"
INCIDENTS="/opt/autoops/logs/incidents.log"

{
    echo "================================================"
    echo "           AUTOOPS SYSTEM HEALTH"
    echo "================================================"

    echo "Hostname: $(hostname)"
    echo "Date: $(date)"
    echo "Uptime: $(uptime -p)"

    echo ""
    echo "--------------- CPU USAGE ----------------"

    CPU_IDLE=$(LC_ALL=C top -bn1 | awk -F',' '/Cpu\(s\)/ {
        for (i=1; i<=NF; i++)
            if ($i ~ / id/) {
                gsub(/[^0-9.]/, "", $i)
                print $i
            }
    }')

    CPU_USAGE=$(awk -v idle="${CPU_IDLE:-100}" \
        'BEGIN {printf "%.0f", 100-idle}')

    echo "CPU Usage: ${CPU_USAGE}%"

    echo ""
    echo "--------------- RAM & SWAP ----------------"

    free -h

    RAM_USAGE=$(free | awk '/Mem:/ {
        printf "%.0f", ($3/$2)*100
    }')

    echo "RAM Usage: ${RAM_USAGE}%"

    echo ""
    echo "--------------- DISK USAGE ----------------"

    df -h /

    DISK_USAGE=$(df -P / | awk 'NR==2 {
        gsub("%","",$5)
        print $5
    }')

    echo "Disk Usage: ${DISK_USAGE}%"

    echo ""
    echo "--------------- SYSTEM LOAD ---------------"

    uptime

    echo ""
    echo "--------------- TOP 5 PROCESSES ------------"

    ps -eo pid,comm,%cpu,%mem --sort=-%cpu | head -n 6

    echo ""
    echo "--------------- SERVICE STATUS ------------"

    for service in sshd firewalld
    do
        if systemctl is-active --quiet "$service"; then
            echo "$service: RUNNING"
        else
            echo "CRITICAL: $service is NOT RUNNING"
            echo "$(date): SERVICE FAILURE: $service" >> "$INCIDENTS"
        fi
    done

    echo ""
    echo "--------------- ALERT DETECTION ------------"

    if [ "$CPU_USAGE" -gt 80 ]; then
        echo "WARNING: High CPU usage: ${CPU_USAGE}%"
        echo "$(date): HIGH CPU USAGE: ${CPU_USAGE}%" >> "$INCIDENTS"
    fi

    if [ "$RAM_USAGE" -gt 80 ]; then
        echo "WARNING: High RAM usage: ${RAM_USAGE}%"
        echo "$(date): HIGH RAM USAGE: ${RAM_USAGE}%" >> "$INCIDENTS"
    fi

    if [ "$DISK_USAGE" -gt 80 ]; then
        echo "WARNING: High disk usage: ${DISK_USAGE}%"
        echo "$(date): HIGH DISK USAGE: ${DISK_USAGE}%" >> "$INCIDENTS"
    fi

    echo ""
    echo "--------------- MONITORING STATUS ----------"

    echo "AutoOps Monitoring: ACTIVE"
    echo "================================================"
    echo ""

} | tee -a "$LOG"

