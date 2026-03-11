import numpy as np
import os
import datetime


class AnomalyDetector:
    """
    Detects anomalies using Z-score over a rolling window.

    Unlike static thresholds that only flag absolute values (e.g. CPU > 80%),
    Z-score detects when a metric spikes relative to its own recent history.
    This catches gradual degradation and sudden bursts that never cross a
    hard threshold.
    """

    def __init__(self, window_size=20, z_threshold=2.5):
        self.window_size = window_size
        self.z_threshold = z_threshold
        self.history = {"cpu": [], "memory": [], "disk": []}

    def _compute_zscore(self, series, new_value):
        if len(series) < 2:
            return 0.0
        mean = np.mean(series)
        std = np.std(series)
        if std == 0:
            return 0.0 if new_value == mean else float("inf")
        return abs((new_value - mean) / std)

    def is_anomaly(self, metric, value):
        series = self.history.get(metric, [])
        return self._compute_zscore(series, value) > self.z_threshold

    def update(self, metrics):
        anomalies = []
        for metric in ["cpu", "memory", "disk"]:
            value = metrics[metric]
            if len(self.history[metric]) >= self.window_size:
                self.history[metric].pop(0)

            if len(self.history[metric]) >= self.window_size - 1:
                zscore = self._compute_zscore(self.history[metric], value)
                if zscore > self.z_threshold:
                    anomalies.append(
                        f"[ANOMALY] {metric.upper()} spike detected: "
                        f"{value}% (z-score: {zscore:.2f})"
                    )

            self.history[metric].append(value)
        return anomalies

    def log_anomalies(self, anomalies, log_file="logs/anomalies.log"):
        if not anomalies:
            return
        os.makedirs(os.path.dirname(log_file), exist_ok=True)
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(log_file, "a") as f:
            for anomaly in anomalies:
                line = f"[{timestamp}] {anomaly}"
                print(line)
                f.write(line + "\n")


if __name__ == "__main__":
    from collector import MetricsCollector

    collector = MetricsCollector()
    detector = AnomalyDetector()

    print("Collecting baseline readings (this will take a moment)...")
    for i in range(5):
        metrics = collector.collect()
        anomalies = detector.update(metrics)
        print(f"  Reading {i+1}: CPU={metrics['cpu']}% Memory={metrics['memory']}%")
        if anomalies:
            detector.log_anomalies(anomalies)

    print("\nAnomaly detection running. Monitoring for spikes...")
