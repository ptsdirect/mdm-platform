from flask import Flask, jsonify, render_template_string
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy', 'service': 'Admin Dashboard'}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
