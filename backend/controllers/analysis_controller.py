from flask import Blueprint, jsonify, current_app
import os
import glob
from services.text_extractor import TextExtractor
from services.analytics_engine import AnalyticsEngine

analysis_bp = Blueprint('analysis', __name__)

def get_file_path(file_id):
    upload_folder = current_app.config['UPLOAD_FOLDER']
    # Search for file starting with file_id
    pattern = os.path.join(upload_folder, f"{file_id}_*")
    files = glob.glob(pattern)
    if files:
        return files[0]
    return None

@analysis_bp.route('/analyze/<file_id>', methods=['GET'])
def analyze_document(file_id):
    file_path = get_file_path(file_id)
    
    if not file_path:
        return jsonify({'error': 'File not found'}), 404
        
    try:
        # 1. Extract Text
        text, method = TextExtractor.extract_text(file_path)
        
        if not text:
            return jsonify({'error': 'Could not extract text from document'}), 422
            
        # 2. Analyze Text
        analysis_results = AnalyticsEngine.analyze_text(text)
        
        # Update DB
        from models.models import db, Document
        doc = Document.query.get(file_id)
        if doc:
            doc.word_count = analysis_results['word_count']
            doc.num_questions = analysis_results['num_questions']
            doc.analysis_status = 'completed'
            db.session.commit()
        
        # Add metadata
        analysis_results['extraction_method'] = method
        analysis_results['file_id'] = file_id
        analysis_results['filename'] = os.path.basename(file_path).split('_', 1)[1]
        
        return jsonify(analysis_results), 200
        
    except Exception as e:
        # Update DB on failure
        from models.models import db, Document
        doc = Document.query.get(file_id)
        if doc:
            doc.analysis_status = 'failed'
            db.session.commit()
            
        return jsonify({'error': str(e)}), 500
