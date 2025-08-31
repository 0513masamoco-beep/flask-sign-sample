
# 🚀 Flask + SQLite サインイン機能

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Flask](https://img.shields.io/badge/Flask-2.0-green)
![SQLite](https://img.shields.io/badge/SQLite-3-lightgrey)
![License](https://img.shields.io/badge/License-MIT-yellow)

Flask と SQLite を使った **シンプルなサインアップ / サインインAPI** のサンプル実装です。  
パスワードは平文ではなく **ハッシュ化して保存** しています。  

---

## 📂 プロジェクト構成
```
flask_signin/
├── venv/           # 仮想環境
├── init_db.py      # データベース初期化スクリプト
├── app.py          # Flask アプリ本体
└── users.db        # SQLite データベース
```

---

## ⚙️ セットアップ方法

### 1. 仮想環境作成
```bash
python -m venv venv
```

### 2. 仮想環境の有効化
- Windows (PowerShell)
```powershell
.env\Scriptsctivate
```
- Mac / Linux
```bash
source venv/bin/activate
```

### 3. 依存ライブラリのインストール
```bash
pip install flask werkzeug
```

---

## 🗄️ データベース初期化

```bash
python init_db.py
```

実行すると `users.db` が作成され、`users` テーブルが準備されます。

---

## 🚀 サーバー起動
```bash
python app.py
```

起動すると：
```
 * Running on http://127.0.0.1:5000/
```

---

## 🔑 API エンドポイント

### 1. サインアップ (新規登録)
- **URL**: `/signup`
- **Method**: POST  
- **Body (JSON)**:
```json
{
  "email": "test@example.com",
  "password": "mypassword"
}
```
- **成功レスポンス**:
```json
{"status":"SUCCESS"}
```

### 2. サインイン (ログイン)
- **URL**: `/signin`
- **Method**: POST  
- **Body (JSON)**:
```json
{
  "email": "test@example.com",
  "password": "mypassword"
}
```
- **成功レスポンス**:
```json
{"status":"SUCCESS","message":"Signed in!"}
```
- **失敗レスポンス**:
```json
{"status":"FAIL","message":"Invalid credentials"}
```

---

## 🧪 実行例

### Windows (PowerShell)
```powershell
Invoke-RestMethod -Uri http://127.0.0.1:5000/signup -Method POST -Headers @{ "Content-Type"="application/json" } -Body '{"email":"test@example.com","password":"mypassword"}'
```

```powershell
Invoke-RestMethod -Uri http://127.0.0.1:5000/signin -Method POST -Headers @{ "Content-Type"="application/json" } -Body '{"email":"test@example.com","password":"mypassword"}'
```

### Mac / Linux (curl)
```bash
curl -X POST http://127.0.0.1:5000/signup   -H "Content-Type: application/json"   -d '{"email":"test@example.com","password":"mypassword"}'
```

```bash
curl -X POST http://127.0.0.1:5000/signin   -H "Content-Type: application/json"   -d '{"email":"test@example.com","password":"mypassword"}'
```

---

## 📜 ライセンス
MIT License
