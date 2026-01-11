from flask import Flask, jsonify, send_file, request
import os

app = Flask(__name__)
APK_STORAGE = '/opt/mdm-platform/apk_storage'

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy', 'service': 'APK Server'}), 200

@app.route('/upload', methods=['POST'])
def upload_apk():
    if 'file' not in request.files:
        return jsonify({'error': 'No file'}), 400
    file = request.files['file']
    if file and file.filename.endswith('.apk'):
        os.makedirs(APK_STORAGE, exist_ok=True)
        filepath = os.path.join(APK_STORAGE, file.filename)
        file.save(filepath)
        return jsonify({'success': True, 'filename': file.filename}), 201
    return jsonify({'error': 'Invalid file'}), 400

@app.route('/list', methods=['GET'])
def list_apks():
    os.makedirs(APK_STORAGE, exist_ok=True)
    files = [f for f in os.listdir(APK_STORAGE) if f.endswith('.apk')]
    return jsonify({'apks': files}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
