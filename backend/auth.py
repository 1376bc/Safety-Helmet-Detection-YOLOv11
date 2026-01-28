# backend/auth.py
import sqlite3
import datetime
import os

DB_PATH = os.path.join("saved_data", "system.db")


class AuthManager:
    def __init__(self):
        if not os.path.exists("saved_data"):
            os.makedirs("saved_data")
        self.init_db()

    def init_db(self):
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        # 用户表
        cur.execute('''CREATE TABLE IF NOT EXISTS users 
                       (username TEXT PRIMARY KEY, password TEXT)''')
        # 登录日志表
        cur.execute('''CREATE TABLE IF NOT EXISTS login_logs 
                       (id INTEGER PRIMARY KEY AUTOINCREMENT, 
                        username TEXT, 
                        login_time TEXT)''')
        # 插入默认管理员
        cur.execute("INSERT OR IGNORE INTO users VALUES (?, ?)", ("admin", "123456"))
        conn.commit()
        conn.close()

    def login(self, username, password):
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
        user = cur.fetchone()

        if user:
            # 记录登录时间
            now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            cur.execute("INSERT INTO login_logs (username, login_time) VALUES (?, ?)", (username, now))
            conn.commit()
            conn.close()
            return True, "Login Success"
        else:
            conn.close()
            return False, "Invalid username or password"

    def register(self, username, password):
        if not username or not password:
            return False, "Username/Password cannot be empty"

        try:
            conn = sqlite3.connect(DB_PATH)
            cur = conn.cursor()
            cur.execute("INSERT INTO users VALUES (?, ?)", (username, password))
            conn.commit()
            conn.close()
            return True, "Registration Success"
        except sqlite3.IntegrityError:
            return False, "Username already exists"

    def get_history(self):
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT username, login_time FROM login_logs ORDER BY id DESC LIMIT 50")
        rows = cur.fetchall()
        conn.close()
        return rows