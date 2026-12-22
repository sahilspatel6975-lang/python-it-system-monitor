# Python IT System Health Monitor

A beginner-friendly IT system monitoring tool built with Python. It collects basic computer performance metrics, checks system health, and saves reports to a CSV file.

## Features

- Displays computer and operating system information.
- Monitors CPU usage.
- Monitors RAM usage and available memory.
- Monitors disk usage and free disk space.
- Identifies high resource usage with warning messages.
- Saves monitoring results to `health_reports.csv`.

## Technologies Used

- Python
- psutil
- CSV
- Windows

## Requirements

- Python 3 installed
- `psutil` Python library

## Installation

1. Clone or download this repository.
2. Open a terminal in the project folder.
3. Install the required library:

```bash
py -m pip install -r requirements.txt
```

## How to Run

Execute:

```bash
py monitor.py
```

The program displays a system health report and saves the results to `health_reports.csv`.

## Example Output

```text
SYSTEM PERFORMANCE

CPU Usage: 15.0%
RAM Usage: 62.0%
Disk Usage: 73.0%

HEALTH REPORT

CPU status: Normal
RAM status: Normal
Disk status: Normal
```

*Example values are illustrative and will vary depending on the computer.*

## Project Purpose

This project demonstrates beginner-level Python programming, system monitoring, performance reporting, and basic IT troubleshooting concepts.
