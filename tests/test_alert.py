import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

from alert import evaluate_thresholds

THRESHOLDS = {"cpu": 80, "memory": 80, "disk": 90}

NORMAL_METRICS = {
    "timestamp": "2026-03-12 00:00:00",
    "cpu": 30.0,
    "memory": 50.0,
    "disk": 60.0,
    "processes": 150,
}


class TestEvaluateThresholds:

    def test_no_alerts_when_all_normal(self):
        alerts = evaluate_thresholds(NORMAL_METRICS, THRESHOLDS)
        assert alerts == []

    def test_cpu_alert_triggered(self):
        metrics = {**NORMAL_METRICS, "cpu": 90.0}
        alerts = evaluate_thresholds(metrics, THRESHOLDS)
        assert len(alerts) == 1
        assert "CPU" in alerts[0]

    def test_memory_alert_triggered(self):
        metrics = {**NORMAL_METRICS, "memory": 85.0}
        alerts = evaluate_thresholds(metrics, THRESHOLDS)
        assert len(alerts) == 1
        assert "Memory" in alerts[0]

    def test_disk_alert_triggered(self):
        metrics = {**NORMAL_METRICS, "disk": 95.0}
        alerts = evaluate_thresholds(metrics, THRESHOLDS)
        assert len(alerts) == 1
        assert "Disk" in alerts[0]

    def test_multiple_alerts_returned(self):
        metrics = {**NORMAL_METRICS, "cpu": 90.0, "memory": 90.0, "disk": 95.0}
        alerts = evaluate_thresholds(metrics, THRESHOLDS)
        assert len(alerts) == 3

    def test_alert_message_contains_value(self):
        metrics = {**NORMAL_METRICS, "cpu": 92.5}
        alerts = evaluate_thresholds(metrics, THRESHOLDS)
        assert "92.5" in alerts[0]

    def test_exactly_at_threshold_no_alert(self):
        metrics = {**NORMAL_METRICS, "cpu": 80.0}
        alerts = evaluate_thresholds(metrics, THRESHOLDS)
        assert alerts == []
