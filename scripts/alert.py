import os
import datetime
import sys

sys.path.insert(0, os.path.dirname(__file__))
from collector import MetricsCollector, load_config


def evaluate_thresholds(metrics, thresholds):
    """Pure function: checks metrics against thresholds, returns list of alert strings."""
    alerts = []
    if metrics["cpu"] > thresholds["cpu"]:
        alerts.append(f"[CRITICAL] CPU at {metrics['cpu']}% (threshold: {thresholds['cpu']}%)")
    if metrics["memory"] > thresholds["memory"]:
        alerts.append(
            f"[CRITICAL] Memory at {metrics['memory']}% (threshold: {thresholds['memory']}%)"
        )
    if metrics["disk"] > thresholds["disk"]:
        alerts.append(
            f"[CRITICAL] Disk at {metrics['disk']}% (threshold: {thresholds['disk']}%)"
        )
    return alerts


def run():
    config = load_config()
    thresholds = config["thresholds"]
    alert_file = os.path.join(
        config["logging"]["log_dir"], config["logging"]["alert_file"]
    )
    os.makedirs(config["logging"]["log_dir"], exist_ok=True)

    collector = MetricsCollector()
    metrics = collector.collect()
    alerts = evaluate_thresholds(metrics, thresholds)

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    if alerts:
        for alert in alerts:
            line = f"[{timestamp}] {alert}"
            print(line)
            with open(alert_file, "a") as f:
                f.write(line + "\n")
    else:
        print(f"[{timestamp}] All systems OK.")


if __name__ == "__main__":
    run()
