# Logger

from datetime import datetime
from pathlib import Path

def logs(actn): # actn mean action
    log_path = Path(__file__).resolve().parent.parent / "logs" / "server.log"
    now = datetime.now().strftime("%H:%M:%S")
    log = [now, actn]
    with open(log_path, 'a', encoding='utf-8') as logs_:
        logs_.write(f"[{now}] {actn}\n")