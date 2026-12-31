import os, csv
from datetime import datetime
def save_escalation(query, reason):
    os.makedirs("data", exist_ok=True)
    path="data/escalations.csv"; now=datetime.now(); ticket_id="ESC-"+now.strftime("%Y%m%d%H%M%S")
    exists=os.path.exists(path)
    with open(path,"a",newline="",encoding="utf-8") as f:
        w=csv.writer(f)
        if not exists: w.writerow(["ticket_id","time","question","reason","status"])
        w.writerow([ticket_id,now.isoformat(),query,reason,"OPEN"])
    return ticket_id
