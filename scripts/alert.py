import psutil
import datetime
import os

ALERT_FILE = "logs/alerts.log"
THRESHOLDS = {"cpu": 80, "memory": 80, "disk": 90}

def get_timestamp():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def check_and_alert():
    os.makedirs("logs", exist_ok=True)
    alerts = []

    cpu = psutil.cpu_percent(interval=1)
    mem = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent

    if cpu > THRESHOLDS["cpu"]:
        alerts.append(f"[{get_timestamp()}] CRITICAL: CPU at {cpu}%")
    if mem > THRESHOLDS["memory"]:
        alerts.append(f"[{get_timestamp()}] CRITICAL: Memory at {mem}%")
    if disk > THRESHOLDS["disk"]:
        alerts.append(f"[{get_timestamp()}] CRITICAL: Disk at {disk}%")

    if alerts:
        for a in alerts:
            print(a)
            with open(ALERT_FILE, "a") as f:
                f.write(a + "\n")
    else:
        print(f"[{get_timestamp()}] All systems OK.")

if __name__ == "__main__":
    check_and_alert()
