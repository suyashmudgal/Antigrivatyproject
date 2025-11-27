from flask import Blueprint, request, jsonify, current_app
import os
import uuid
from werkzeug.utils import secure_filename

upload_bp = Blueprint('upload', __name__)

ALLOWED_EXTENSIONS = {'pdf'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@upload_bp.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
        
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        file_id = str(uuid.uuid4())
        # Save with ID to avoid collisions
        save_name = f"{file_id}_{filename}"
        file_path = os.path.join(current_app.config['UPLOAD_FOLDER'], save_name)
        
        file.save(file_path)
        
        # Save to DB
        from models.models import db, Document
        new_doc = Document(
            id=file_id,
            filename=filename,
            file_path=file_path,
            analysis_status='pending'
        )
        db.session.add(new_doc)
        db.session.commit()
        
        return jsonify({
            'message': 'File uploaded successfully',
            'file_id': file_id,
            'filename': filename,
            'path': file_path
        }), 201
        
    return jsonify({'error': 'File type not allowed'}), 400
