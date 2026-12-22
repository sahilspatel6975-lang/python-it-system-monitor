
import platform
import socket
import psutil
import csv
import os
from datetime import datetime


def check_network_connectivity():

    try:
        start_time = datetime.now()

        # Attempt to connect to Cloudflare over HTTPS port 443
        connection = socket.create_connection(
            ("1.1.1.1", 443),
            timeout=3
        )

        connection.close()

        end_time = datetime.now()

        latency = (end_time - start_time).total_seconds() * 1000

        return "Connected", round(latency, 2)

    except OSError:
        return "Unavailable", None


def check_system_health():

    print("Network Status:", network_status)

if network_latency is not None:
    print("Network Latency:", network_latency, "ms")
    print("=" * 45)
    print("         IT SYSTEM HEALTH MONITOR")
    print("=" * 45)

    # System information
    computer = socket.gethostname()
    operating_system = platform.system()
    os_version = platform.release()

    print("\nSYSTEM INFORMATION")
    print("Computer:", computer)
    print("Operating System:", operating_system)
    print("OS Version:", os_version)
    print("Processor:", platform.processor())

    # CPU monitoring
    cpu = psutil.cpu_percent(interval=1)

    # RAM monitoring
    memory = psutil.virtual_memory()

    # Disk monitoring
    disk_path = os.path.abspath(os.sep)
    disk = psutil.disk_usage(disk_path)

    # Network monitoring
    network_status, network_latency = check_network_connectivity()
    
    print("\nSYSTEM PERFORMANCE")
    print(f"CPU Usage: {cpu}%")
    print(f"RAM Usage: {memory.percent}%")
    print(f"RAM Available: {memory.available / (1024**3):.2f} GB")
    print(f"Disk Usage: {disk.percent}%")
    print(f"Free Disk Space: {disk.free / (1024**3):.2f} GB")
    print("Network Status:", network_status)

    if network_latency is not None:
        print("Network Latency:", network_latency, "ms")
    # Health checks
    print("\nHEALTH REPORT")

    cpu_status = "WARNING" if cpu >= 80 else "Normal"
    ram_status = "WARNING" if memory.percent >= 80 else "Normal"
    disk_status = "WARNING" if disk.percent >= 90 else "Normal"

    print("CPU status:", cpu_status)
    print("RAM status:", ram_status)
    print("Disk status:", disk_status)

    # Generate timestamp
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Save results to CSV
    filename = "health_reports.csv"
    file_exists = os.path.isfile(filename)

    with open(filename, "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "Timestamp",
                "Computer",
                "Operating System",
                "CPU Usage",
                "RAM Usage",
                "Available RAM (GB)",
                "Disk Usage",
                "Free Disk Space (GB)",
                "CPU Status",
                "RAM Status",
                "Disk Status",
                "Network Status",
                "Network Latency (ms)"
            ])

        writer.writerow([
            timestamp,
            computer,
            operating_system,
            cpu,
            memory.percent,
            round(memory.available / (1024**3), 2),
            disk.percent,
            round(disk.free / (1024**3), 2),
            cpu_status,
            ram_status,
            disk_status,
            network_status,
            network_latency
        ])

    print("\nReport generated:", timestamp)
    print("Report saved to:", filename)
    print("=" * 45)


if __name__ == "__main__":
    check_system_health()
