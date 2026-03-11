# SRE System Health Monitor

An automated Linux system health monitoring tool built with Python and Bash.
Monitors CPU, memory, disk usage and running processes — logs reports and triggers alerts when thresholds are breached.

## Features
- Real-time CPU, memory, disk, process monitoring
- Automated alert system with threshold detection
- Persistent log generation for incident tracking
- Cron job ready for scheduled automation

## Tech Stack
Python | Bash | Linux | Cron | GitHub Actions

## How to Run

```bash
pip install psutil
python scripts/monitor.py
python scripts/alert.py
```

## Project Structure

```
sre-health-monitor/
├── scripts/
│   ├── monitor.py   # Full system health report
│   └── alert.py     # Threshold-based alert system
├── logs/            # Auto-generated log files
└── README.md
```
