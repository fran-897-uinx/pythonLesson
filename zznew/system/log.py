from datetime import datetime
import time
import psutil
from pathlib import Path

LOG = Path("System.log")


def log(msg):
    LOG.open("a").write(f"{datetime.now()} == {msg} \n")


while True:
    for proc in psutil.process_iter(["name", "cwd", "pid"]):
        cpu = proc.cpu_percent(interval=1)
        mem = proc.memory_percent()
        if cpu > 70:
            log(f"High CPU: {proc.info} {cpu}%")
        if mem > 75:
            log(f"High RAM:{proc.info} {mem}%")
