import mysql.connector
from config import DB

def execute(sql, params):
    conn = mysql.connector.connect(**DB)
    cur = conn.cursor()
    cur.execute(sql, params)
    conn.commit()
    last_id = cur.lastrowid
    conn.close()
    return last_id