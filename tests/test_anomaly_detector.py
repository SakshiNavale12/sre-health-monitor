import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

from anomaly_detector import AnomalyDetector


def make_metrics(cpu=30.0, memory=50.0, disk=60.0):
    return {
        "timestamp": "2026-03-12 00:00:00",
        "cpu": cpu,
        "memory": memory,
        "disk": disk,
        "processes": 150,
    }


class TestAnomalyDetector:

    def test_no_anomaly_below_window_size(self):
        detector = AnomalyDetector(window_size=20, z_threshold=2.5)
        for _ in range(10):
            anomalies = detector.update(make_metrics(cpu=30.0))
        assert anomalies == []

    def test_no_anomaly_for_stable_signal(self):
        detector = AnomalyDetector(window_size=20, z_threshold=2.5)
        for _ in range(25):
            anomalies = detector.update(make_metrics(cpu=30.0))
        assert anomalies == []

    def test_anomaly_detected_for_spike(self):
        detector = AnomalyDetector(window_size=20, z_threshold=2.5)
        for _ in range(20):
            detector.update(make_metrics(cpu=30.0))
        anomalies = detector.update(make_metrics(cpu=90.0))
        cpu_anomalies = [a for a in anomalies if "CPU" in a]
        assert len(cpu_anomalies) == 1

    def test_zscore_zero_for_flat_line(self):
        detector = AnomalyDetector()
        series = [30.0] * 10
        score = detector._compute_zscore(series, 30.0)
        assert score == 0.0

    def test_zscore_zero_for_short_series(self):
        detector = AnomalyDetector()
        score = detector._compute_zscore([30.0], 90.0)
        assert score == 0.0

    def test_window_does_not_exceed_max_size(self):
        detector = AnomalyDetector(window_size=20, z_threshold=2.5)
        for _ in range(30):
            detector.update(make_metrics(cpu=30.0))
        assert len(detector.history["cpu"]) == 20

    def test_anomaly_message_contains_metric_name(self):
        detector = AnomalyDetector(window_size=20, z_threshold=2.5)
        for _ in range(20):
            detector.update(make_metrics(memory=50.0))
        anomalies = detector.update(make_metrics(memory=99.0))
        memory_anomalies = [a for a in anomalies if "MEMORY" in a]
        assert len(memory_anomalies) == 1
