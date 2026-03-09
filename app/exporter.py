import csv
import uuid
from app.db import get_connection

CHUNK_SIZE = 1000

def export_users(filters, filepath):

    conn = get_connection()
    cur = conn.cursor(name='export_cursor')

    query = "SELECT id,name,email,country_code,lifetime_value FROM users WHERE 1=1"

    if filters.get("country_code"):
        query += f" AND country_code='{filters['country_code']}'"

    cur.execute(query)

    with open(filepath,"w",newline="") as f:

        writer = csv.writer(f)
        writer.writerow(["id","name","email","country_code","lifetime_value"])

        while True:
            rows = cur.fetchmany(CHUNK_SIZE)
            if not rows:
                break
            writer.writerows(rows)

    cur.close()
    conn.close()
