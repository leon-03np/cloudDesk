import time
from pathlib import Path

while True:
    Path("/tmp/clouddesk.heartbeat").touch()
    print("cloudDesk application is running...", flush=True)
    time.sleep(10)
