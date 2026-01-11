#!/usr/bin/env python3
from flask import Flask, jsonify, request
from flask_cors import CORS
import os
import logging

app = Flask(__name__)
CORS(app)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

devices_db = [
    {'id': 1, 'name': 'Device-001', 'owner': 'User1', 'model': 'Samsung S21', 'status': 'active'},
    {'id': 2, 'name': 'Device-002', 'owner': 'User2', 'model': 'iPhone 13', 'status': 'active'},
]

policies_db = [
    {'id': 1, 'name': 'Password Policy', 'description': 'Min 8 chars', 'status': 'active'},
    {'id': 2, 'name': 'Encryption Policy', 'description': 'Device encryption required', 'status': 'active'},
]

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({'service': 'MDM Platform', 'status': 'healthy', 'version': '1.0.0'}), 200

@app.route('/api/config', methods=['GET'])
def config():
    return jsonify({'service': 'MDM Platform', 'android_enterprise_id': 'LC02488f9x'}), 200

@app.route('/api/devices', methods=['GET'])
def get_devices():
    return jsonify({'devices': devices_db, 'total': len(devices_db)}), 200

@app.route('/api/devices/<int:device_id>', methods=['GET'])
def get_device(device_id):
    device = next((d for d in devices_db if d['id'] == device_id), None)
    if device:
        return jsonify(device), 200
    return jsonify({'error': 'Device not found'}), 404

@app.route('/api/devices', methods=['POST'])
def create_device():
    data = request.get_json()
    new_device = {
        'id': max([d['id'] for d in devices_db]) + 1 if devices_db else 1,
        'name': data.get('name'),
        'owner': data.get('owner'),
        'model': data.get('model'),
        'status': 'active'
    }
    devices_db.append(new_device)
    return jsonify(new_device), 201

@app.route('/api/devices/<int:device_id>/lock', methods=['POST'])
def lock_device(device_id):
    device = next((d for d in devices_db if d['id'] == device_id), None)
    if device:
        device['status'] = 'locked'
        return jsonify({'success': True, 'message': 'Device locked'}), 200
    return jsonify({'error': 'Device not found'}), 404

@app.route('/api/devices/<int:device_id>/wipe', methods=['POST'])
def wipe_device(device_id):
    device = next((d for d in devices_db if d['id'] == device_id), None)
    if device:
        device['status'] = 'wiped'
        return jsonify({'success': True, 'message': 'Device wiped'}), 200
    return jsonify({'error': 'Device not found'}), 404

@app.route('/api/policies', methods=['GET'])
def get_policies():
    return jsonify({'policies': policies_db, 'total': len(policies_db)}), 200

@app.route('/api/policies', methods=['POST'])
def create_policy():
    data = request.get_json()
    new_policy = {
        'id': max([p['id'] for p in policies_db]) + 1 if policies_db else 1,
        'name': data.get('name'),
        'description': data.get('description'),
        'status': 'active'
    }
    policies_db.append(new_policy)
    return jsonify(new_policy), 201

@app.route('/api/policies/<int:policy_id>', methods=['GET'])
def get_policy(policy_id):
    policy = next((p for p in policies_db if p['id'] == policy_id), None)
    if policy:
        return jsonify(policy), 200
    return jsonify({'error': 'Policy not found'}), 404

@app.route('/api/policies/<int:policy_id>/apply', methods=['POST'])
def apply_policy(policy_id):
    policy = next((p for p in policies_db if p['id'] == policy_id), None)
    if policy:
        return jsonify({'success': True, 'message': f'Policy {policy_id} applied'}), 200
    return jsonify({'error': 'Policy not found'}), 404

@app.route('/api/analytics/devices', methods=['GET'])
def analytics_devices():
    return jsonify({
        'total': len(devices_db),
        'active': sum(1 for d in devices_db if d['status'] == 'active'),
        'locked': sum(1 for d in devices_db if d['status'] == 'locked'),
        'wiped': sum(1 for d in devices_db if d['status'] == 'wiped')
    }), 200

@app.route('/api/analytics/policies', methods=['GET'])
def analytics_policies():
    return jsonify({
        'total': len(policies_db),
        'active': sum(1 for p in policies_db if p['status'] == 'active'),
        'inactive': sum(1 for p in policies_db if p['status'] != 'active')
    }), 200

@app.route('/api/analytics/threats', methods=['GET'])
def analytics_threats():
    return jsonify({
        'detected': 0,
        'mitigated': 0,
        'pending': 0
    }), 200

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Not Found'}), 404

@app.errorhandler(500)
def server_error(error):
    return jsonify({'error': 'Internal Server Error'}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=False)
