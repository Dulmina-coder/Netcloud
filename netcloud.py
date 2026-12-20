# NETCLOUD - Network Monitoring Tool
# Monitors Cisco routers and switches, backs up configurations
# and sends WhatsApp alerts when a device goes down.
#
# Note: This is a shortened version for portfolio purposes.
# Core monitoring, backup and alert logic has been removed.

from flask import Flask, render_template, request, jsonify
from netmiko import ConnectHandler
import threading
import time

app = Flask(__name__)

# Example device list (real devices removed)
devices = [
    {"name": "Router-01", "ip": "192.168.1.1", "type": "cisco_ios"},
    {"name": "Switch-01", "ip": "192.168.1.2", "type": "cisco_ios"},
]

def check_device(device):
    """Check if a device is reachable."""
    try:
        connection = ConnectHandler(
            device_type=device["type"],
            host=device["ip"],
            username="your-username",
            password="your-password",
        )
        output = connection.send_command("show ip interface brief")
        connection.disconnect()
        return {"name": device["name"], "status": "online", "output": output}
    except Exception:
        return {"name": device["name"], "status": "offline"}

@app.route("/")
def dashboard():
    return render_template("dashboard.html")

@app.route("/api/status")
def status():
    results = [check_device(d) for d in devices]
    return jsonify(results)

# Removed for portfolio version:
# - Automated configuration backup
# - CDP topology mapping
# - WhatsApp alert system
# - AI assistant integration

if __name__ == "__main__":
    app.run(debug=True)