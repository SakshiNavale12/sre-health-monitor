import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

from unittest.mock import patch, MagicMock
from collector import MetricsCollector


@patch("collector.load_config")
def make_collector(mock_load):
    mock_load.return_value = {
        "thresholds": {"cpu": 80, "memory": 80, "disk": 90, "process_count": 300},
        "anomaly_detection": {"window_size": 20, "z_score_threshold": 2.5},
        "logging": {
            "log_dir": "logs",
            "health_report_file": "health_report.log",
            "alert_file": "alerts.log",
            "anomaly_file": "anomalies.log",
        },
        "monitor": {"interval_seconds": 5},
    }
    return MetricsCollector()


class TestMetricsCollector:

    @patch("collector.load_config")
    @patch("psutil.cpu_percent", return_value=45.0)
    @patch("psutil.virtual_memory")
    @patch("psutil.disk_usage")
    @patch("psutil.process_iter")
    def test_collect_returns_required_keys(
        self, mock_iter, mock_disk, mock_mem, mock_cpu, mock_config
    ):
        mock_config.return_value = {"monitor": {"interval_seconds": 5},
                                    "thresholds": {}, "anomaly_detection": {},
                                    "logging": {}}
        mock_mem.return_value = MagicMock(percent=60.0)
        mock_disk.return_value = MagicMock(percent=70.0)
        mock_iter.return_value = [MagicMock(), MagicMock()]

        collector = MetricsCollector()
        metrics = collector.collect()

        assert "timestamp" in metrics
        assert "cpu" in metrics
        assert "memory" in metrics
        assert "disk" in metrics
        assert "processes" in metrics

    @patch("collector.load_config")
    @patch("psutil.cpu_percent", return_value=45.0)
    @patch("psutil.virtual_memory")
    @patch("psutil.disk_usage")
    @patch("psutil.process_iter")
    def test_cpu_value_is_float(
        self, mock_iter, mock_disk, mock_mem, mock_cpu, mock_config
    ):
        mock_config.return_value = {"monitor": {"interval_seconds": 5},
                                    "thresholds": {}, "anomaly_detection": {},
                                    "logging": {}}
        mock_mem.return_value = MagicMock(percent=60.0)
        mock_disk.return_value = MagicMock(percent=70.0)
        mock_iter.return_value = []

        collector = MetricsCollector()
        metrics = collector.collect()

        assert isinstance(metrics["cpu"], float)

    @patch("collector.load_config")
    @patch("psutil.cpu_percent", return_value=30.0)
    @patch("psutil.virtual_memory")
    @patch("psutil.disk_usage")
    @patch("psutil.process_iter")
    def test_processes_is_integer(
        self, mock_iter, mock_disk, mock_mem, mock_cpu, mock_config
    ):
        mock_config.return_value = {"monitor": {"interval_seconds": 5},
                                    "thresholds": {}, "anomaly_detection": {},
                                    "logging": {}}
        mock_mem.return_value = MagicMock(percent=50.0)
        mock_disk.return_value = MagicMock(percent=60.0)
        mock_iter.return_value = [MagicMock() for _ in range(5)]

        collector = MetricsCollector()
        metrics = collector.collect()

        assert isinstance(metrics["processes"], int)
        assert metrics["processes"] == 5
