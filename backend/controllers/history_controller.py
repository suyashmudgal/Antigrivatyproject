from flask import Blueprint, jsonify
from models.models import Document

history_bp = Blueprint('history', __name__)

@history_bp.route('/history', methods=['GET'])
def get_history():
    docs = Document.query.order_by(Document.upload_date.desc()).all()
    return jsonify([doc.to_dict() for doc in docs]), 200
