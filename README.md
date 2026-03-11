# SRE System Health Monitor

![CI](https://github.com/SakshiNavale12/sre-health-monitor/actions/workflows/ci.yml/badge.svg)

An automated system health monitoring tool built with Python.
Monitors CPU, memory, disk usage and running processes — logs reports, triggers threshold-based alerts, and detects anomalies using statistical analysis.

## Features

- Real-time CPU, memory, disk, and process monitoring
- Threshold-based alerting with configurable limits
- **ML-powered anomaly detection** using Z-score over a rolling window
- Persistent structured logging for incident tracking
- Unit tested with pytest (15+ tests)
- CI/CD pipeline via GitHub Actions (Python 3.10, 3.11, 3.12)
- Externalized config — change thresholds without touching code

## Tech Stack

Python | NumPy | psutil | PyYAML | pytest | GitHub Actions | Linux | Cron

## How It Works

### Architecture

```
MetricsCollector  →  evaluate_thresholds  →  alerts.log
      ↓
AnomalyDetector   →  anomalies.log
      ↓
   monitor.py     →  health_report.log
```

### Anomaly Detection

Static thresholds only catch absolute spikes (e.g. CPU > 80%).
The `AnomalyDetector` uses **Z-score** over a rolling window of recent readings:

```
z = (current_value - mean) / std_deviation
```

If `z > 2.5`, the metric is flagged as anomalous — even if it never crosses the hard threshold.
This catches gradual degradation and sudden bursts that static rules miss.

## Setup

```bash
pip install -r requirements.txt
```

## How to Run

```bash
# Full health report with anomaly detection
python scripts/monitor.py

# Threshold-based alert check
python scripts/alert.py

# Anomaly detector standalone
python scripts/anomaly_detector.py
```

## Run Tests

```bash
python -m pytest tests/ -v
```

## Configuration

All thresholds and settings are in [config/config.yaml](config/config.yaml):

```yaml
thresholds:
  cpu: 80       # Alert if CPU exceeds 80%
  memory: 80
  disk: 90

anomaly_detection:
  window_size: 20        # Readings to keep in rolling window
  z_score_threshold: 2.5 # Standard deviations to flag anomaly
```

## Project Structure

```
sre-health-monitor/
├── scripts/
│   ├── collector.py        # Metrics collection (single source of truth)
│   ├── monitor.py          # Health report orchestrator
│   ├── alert.py            # Threshold-based alerting
│   └── anomaly_detector.py # Z-score anomaly detection (ML)
├── tests/
│   ├── test_collector.py
│   ├── test_alert.py
│   └── test_anomaly_detector.py
├── config/
│   └── config.yaml         # Configurable thresholds and settings
├── .github/
│   └── workflows/
│       └── ci.yml          # GitHub Actions CI pipeline
├── logs/                   # Auto-generated log files
└── requirements.txt
```
