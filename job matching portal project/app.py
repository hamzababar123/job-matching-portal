from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import json
import os

app = Flask(__name__)
CORS(app)

DB_FILE = 'database.json'

def load_data():
    if not os.path.exists(DB_FILE): return []
    try:
        with open(DB_FILE, 'r', encoding='utf-8') as f:
            content = f.read().strip()
            return json.loads(content) if content else []
    except: return []

def save_to_db(new_entry):
    try:
        data = load_data()
        data.append(new_entry)
        with open(DB_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4)
        return True
    except: return False

@app.route('/')
def home(): return render_template('index.html')

@app.route('/apply')
def apply(): return render_template('apply.html')

@app.route('/admin')
def admin(): return render_template('list.html')

@app.route('/api/submit', methods=['POST'])
def submit_application():
    data = request.json
    if save_to_db(data):
        return jsonify({"status": "ok", "message": "Registered successfully!"}), 201
    return jsonify({"status": "error", "message": "Failed to save"}), 500

@app.route('/api/candidates', methods=['GET'])
def get_candidates():
    return jsonify(load_data())

if __name__ == '__main__':
    app.run(debug=True)