from sqlite3 import IntegrityError

from flask import Blueprint, jsonify, request

from app.services.subscriber_service import add_subscriber, delete_subscriber


subscriptions_bp = Blueprint('subscriptions', __name__)


@subscriptions_bp.route('/subscribe', methods=['POST'])
def subscribe():
    email = request.form.get('email', '').strip()

    if not email:
        return jsonify({'error': 'Email is required'}), 400

    try:
        add_subscriber(email)
        return '', 201
    except IntegrityError:
        return jsonify({'error': 'Email already registered'}), 409


@subscriptions_bp.route('/unsubscribe', methods=['POST'])
def unsubscribe():
    email = request.form.get('email', '').strip()

    if not email:
        return jsonify({'error': 'Email is required'}), 400

    if delete_subscriber(email) == 1:
        return '', 204

    return jsonify({'error': 'Email not found'}), 404
