from flask import Flask, request, jsonify
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
DB = "users.db"


@app.route("/signup", methods=["POST"])
def signup():
    """ユーザー登録用エンドポイント"""
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"error": "Missing email or password"}), 400

    hashed_pw = generate_password_hash(password)

    try:
        conn = sqlite3.connect(DB)
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO users (email, password_hash) VALUES (?, ?)",
            (email, hashed_pw)
        )
        conn.commit()
        conn.close()
        return jsonify({"status": "SUCCESS"}), 201
    except sqlite3.IntegrityError:
        return jsonify({"error": "Email already exists"}), 400


@app.route("/signin", methods=["POST"])
def signin():
    """サインイン用エンドポイント"""
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")

    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute("SELECT password_hash FROM users WHERE email = ?", (email,))
    row = cur.fetchone()
    conn.close()

    if row and check_password_hash(row[0], password):
        return jsonify({"status": "SUCCESS", "message": "Signed in!"}), 200
    else:
        return jsonify(
            {"status": "FAIL", "message": "Invalid credentials"}
        ), 401


if __name__ == "__main__":
    app.run(debug=True)
