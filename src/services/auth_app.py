from flask import Flask, jsonify, request
from flask_cors import CORS
from datetime import datetime, timedelta
import jwt
import os

app = Flask(__name__)
CORS(app)
app.config['JWT_SECRET_KEY'] = 'jwt-secret'

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy', 'service': 'Auth Server'}), 200

@app.route('/login', methods=['POST'])
def login():
    token = jwt.encode({'exp': datetime.utcnow() + timedelta(hours=24)}, app.config['JWT_SECRET_KEY'], algorithm='HS256')
    return jsonify({'token': token, 'expires_in': 86400}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
