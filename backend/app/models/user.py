from app import db
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    full_name = db.Column(db.String(100))
    avatar = db.Column(db.String(255))
    bio = db.Column(db.Text)
    role = db.Column(db.String(20), default='student')  # student, teacher, admin
    level = db.Column(db.Integer, default=1)
    points = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # 关系 - 暂时注释掉，后续可以扩展
    # learning_progress = db.relationship('LearningProgress', backref='user', lazy=True)
    # completed_courses = db.relationship('UserCourse', backref='user', lazy=True)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'full_name': self.full_name,
            'avatar': self.avatar,
            'bio': self.bio,
            'role': self.role,
            'level': self.level,
            'points': self.points,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
