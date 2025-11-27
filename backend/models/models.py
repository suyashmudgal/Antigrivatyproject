from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Document(db.Model):
    id = db.Column(db.String(36), primary_key=True)
    filename = db.Column(db.String(255), nullable=False)
    upload_date = db.Column(db.DateTime, default=datetime.utcnow)
    file_path = db.Column(db.String(512), nullable=False)
    
    # Analysis results (stored as JSON string or separate fields)
    # For MVP, we can store summary stats here
    word_count = db.Column(db.Integer, nullable=True)
    num_questions = db.Column(db.Integer, nullable=True)
    analysis_status = db.Column(db.String(20), default='pending') # pending, completed, failed
    
    def to_dict(self):
        return {
            'id': self.id,
            'filename': self.filename,
            'upload_date': self.upload_date.isoformat(),
            'word_count': self.word_count,
            'num_questions': self.num_questions,
            'status': self.analysis_status
        }
