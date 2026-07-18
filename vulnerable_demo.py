# File contoh untuk testing action - sengaja mengandung kerentanan
import sqlite3

API_KEY = "FAKE-DEMO-KEY-DO-NOT-USE-1234567890"

def get_user(user_id):
    conn = sqlite3.connect("app.db")
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE id = " + user_id
    cursor.execute(query)
    return cursor.fetchone()

def run_command(user_input):
    return eval(user_input)
