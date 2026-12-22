
import platform
import socket
import psutil
from datetime import datetime


def check_system_health():
    print("=" * 45)
    print("         IT SYSTEM HEALTH MONITOR")
    print("=" * 45)

    # Basic computer information
    print("\nSYSTEM INFORMATION")
    print("Computer:", socket.gethostname())
    print("Operating System:", platform.system())
    print("OS Version:", platform.release())
    print("Processor:", platform.processor())

    # CPU usage
    cpu = psutil.cpu_percent(interval=1)

    # Memory usage
    memory = psutil.virtual_memory()

    # Disk usage
    disk = psutil.disk_usage("/")

    print("\nSYSTEM PERFORMANCE")
    print(f"CPU Usage: {cpu}%")
    print(f"RAM Usage: {memory.percent}%")
    print(f"RAM Available: {memory.available / (1024**3):.2f} GB")
    print(f"Disk Usage: {disk.percent}%")
    print(f"Free Disk Space: {disk.free / (1024**3):.2f} GB")

    # Health warnings
    print("\nHEALTH REPORT")

    if cpu >= 80:
        print("WARNING: High CPU usage detected.")
    else:
        print("CPU status: Normal")

    if memory.percent >= 80:
        print("WARNING: High RAM usage detected.")
    else:
        print("RAM status: Normal")

    if disk.percent >= 90:
        print("WARNING: Low disk space detected.")
    else:
        print("Disk status: Normal")

    print("\nReport generated:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print("=" * 45)


if __name__ == "__main__":
    check_system_health()
