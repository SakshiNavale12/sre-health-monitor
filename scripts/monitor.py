import psutil
import datetime
import os

LOG_DIR = "logs"
LOG_FILE = os.path.join(LOG_DIR, "health_report.log")

def get_timestamp():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def check_cpu():
    return psutil.cpu_percent(interval=1)

def check_memory():
    return psutil.virtual_memory().percent

def check_disk():
    return psutil.disk_usage('/').percent

def check_processes():
    return len(list(psutil.process_iter(['pid', 'name'])))

def log_report():
    cpu    = check_cpu()
    memory = check_memory()
    disk   = check_disk()
    procs  = check_processes()

    report = f"""
==========================================
  SYSTEM HEALTH REPORT
  Timestamp : {get_timestamp()}
==========================================
  CPU Usage    : {cpu}%
  Memory Usage : {memory}%
  Disk Usage   : {disk}%
  Running Procs: {procs}
==========================================
"""
    print(report)
    os.makedirs(LOG_DIR, exist_ok=True)
    with open(LOG_FILE, "a") as f:
        f.write(report)

    alerts = []
    if cpu > 80:
        alerts.append(f"[ALERT] High CPU Usage: {cpu}%")
    if memory > 80:
        alerts.append(f"[ALERT] High Memory Usage: {memory}%")
    if disk > 90:
        alerts.append(f"[ALERT] High Disk Usage: {disk}%")

    if alerts:
        for alert in alerts:
            print(alert)
            with open(LOG_FILE, "a") as f:
                f.write(alert + "\n")
    else:
        print("[OK] All systems normal.")

if __name__ == "__main__":
    log_report()
