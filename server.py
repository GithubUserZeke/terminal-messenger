from flask import Flask, request, jsonify
import sqlite3
import datetime

app = Flask(__name__)

# Database setup
conn = sqlite3.connect('messenger.db', check_same_thread=False)
c = conn.cursor()
c.execute('''CREATE TABLE IF NOT EXISTS users 
             (fake_id TEXT PRIMARY KEY, email TEXT)''')
c.execute('''CREATE TABLE IF NOT EXISTS messages 
             (id INTEGER PRIMARY KEY, from_id TEXT, to_id TEXT, 
              message TEXT, timestamp TEXT, read INTEGER DEFAULT 0)''')
conn.commit()

@app.route('/register', methods=['POST'])
def register():
    data = request.json
    fake_id = data.get('fake_id')
    email = data.get('email')
    if not fake_id or not email:
        return jsonify({"error": "Missing data"}), 400
    c.execute("INSERT OR REPLACE INTO users VALUES (?, ?)", (fake_id, email))
    conn.commit()
    return jsonify({"status": "registered"})

@app.route('/send', methods=['POST'])
def send():
    data = request.json
    from_id = data.get('from')
    to_id = data.get('to')
    msg = data.get('message')
    if not all([from_id, to_id, msg]):
        return jsonify({"error": "Missing data"}), 400
    
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    c.execute("INSERT INTO messages (from_id, to_id, message, timestamp) VALUES (?,?,?,?)",
              (from_id, to_id, msg, timestamp))
    conn.commit()
    return jsonify({"status": "sent"})

@app.route('/inbox', methods=['GET'])
def inbox():
    fake_id = request.args.get('fake_id')
    c.execute("SELECT from_id, message, timestamp FROM messages WHERE to_id=? ORDER BY timestamp DESC", (fake_id,))
    msgs = c.fetchall()
    c.execute("UPDATE messages SET read=1 WHERE to_id=?", (fake_id,))
    conn.commit()
    return jsonify({"messages": msgs})

@app.route('/users', methods=['GET'])
def list_users():
    c.execute("SELECT fake_id FROM users")
    return jsonify({"users": [row[0] for row in c.fetchall()]})

if __name__ == '__main__':
    print("Keep this window open")
    app.run(host='0.0.0.0', port=5000, debug=False)
