import sqlite3

# DBに接続（なければ自動作成される）
conn = sqlite3.connect("users.db")
cur = conn.cursor()

# ユーザー情報を保存するテーブルを作成
cur.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL
)
""")

# 保存して閉じる
conn.commit()
conn.close()

print("✅ Database initialized: users.db が作成されました")
