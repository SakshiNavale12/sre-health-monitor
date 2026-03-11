import psutil
import datetime
import yaml
import os


def load_config(config_path="config/config.yaml"):
    with open(config_path, "r") as f:
        return yaml.safe_load(f)


class MetricsCollector:
    def __init__(self, config_path="config/config.yaml"):
        self.config = load_config(config_path)

    def collect(self):
        return {
            "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "cpu": psutil.cpu_percent(interval=1),
            "memory": psutil.virtual_memory().percent,
            "disk": psutil.disk_usage("/").percent,
            "processes": len(list(psutil.process_iter(["pid", "name"]))),
        }

    def collect_series(self, n):
        import time
        interval = self.config["monitor"]["interval_seconds"]
        readings = []
        for i in range(n):
            readings.append(self.collect())
            if i < n - 1:
                time.sleep(interval)
        return readings
