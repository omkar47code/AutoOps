#!/bin/bash

INCIDENTS="/opt/autoops/logs/incidents.log"

for service in sshd firewalld
do
    if ! systemctl is-active --quiet "$service"; then

        echo "$(date): RECOVERY ATTEMPT: $service" >> "$INCIDENTS"

        if systemctl restart "$service"; then
            sleep 2

            if systemctl is-active --quiet "$service"; then
                echo "$(date): RECOVERY SUCCESS: $service" >> "$INCIDENTS"
            else
                echo "$(date): RECOVERY FAILED: $service" >> "$INCIDENTS"
            fi
        else
            echo "$(date): RESTART COMMAND FAILED: $service" >> "$INCIDENTS"
        fi
    fi
done
