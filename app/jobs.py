import uuid
import threading
from app.exporter import export_users

jobs = {}

def start_export(filters):

    export_id = str(uuid.uuid4())
    filepath = f"exports/{export_id}.csv"

    jobs[export_id] = {"status":"processing"}

    def run():
        export_users(filters,filepath)
        jobs[export_id]["status"]="completed"
        jobs[export_id]["file"]=filepath

    thread = threading.Thread(target=run)
    thread.start()

    return export_id
