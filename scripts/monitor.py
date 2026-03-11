import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from collector import MetricsCollector, load_config
from alert import evaluate_thresholds
from anomaly_detector import AnomalyDetector


def format_report(metrics):
    return f"""
==========================================
  SYSTEM HEALTH REPORT
  Timestamp : {metrics['timestamp']}
==========================================
  CPU Usage    : {metrics['cpu']}%
  Memory Usage : {metrics['memory']}%
  Disk Usage   : {metrics['disk']}%
  Running Procs: {metrics['processes']}
==========================================
"""


def save_report(report, log_file):
    os.makedirs(os.path.dirname(log_file), exist_ok=True)
    with open(log_file, "a") as f:
        f.write(report)


def log_report():
    config = load_config()
    log_file = os.path.join(
        config["logging"]["log_dir"], config["logging"]["health_report_file"]
    )
    anomaly_file = os.path.join(
        config["logging"]["log_dir"], config["logging"]["anomaly_file"]
    )

    collector = MetricsCollector()
    detector = AnomalyDetector(
        window_size=config["anomaly_detection"]["window_size"],
        z_threshold=config["anomaly_detection"]["z_score_threshold"],
    )

    metrics = collector.collect()
    report = format_report(metrics)
    print(report)
    save_report(report, log_file)

    alerts = evaluate_thresholds(metrics, config["thresholds"])
    if alerts:
        for alert in alerts:
            print(alert)
            with open(log_file, "a") as f:
                f.write(alert + "\n")
    else:
        print("[OK] All systems normal.")

    anomalies = detector.update(metrics)
    if anomalies:
        detector.log_anomalies(anomalies, anomaly_file)


if __name__ == "__main__":
    log_report()
