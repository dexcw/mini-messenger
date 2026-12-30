from datetime import datetime

def logs(actn):
    now = datetime.now().strftime("%H:%M:%S")
    log = [now, actn]
    with open('../logs/server.log', 'a', encoding='utf-8') as logs_:
        logs_.write(f"[{now}] {actn}\n")