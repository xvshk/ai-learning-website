from app import db
from datetime import datetime

class AITerm(db.Model):
    __tablename__ = 'ai_terms'

    id = db.Column(db.Integer, primary_key=True)
    term = db.Column(db.String(100), unique=True, nullable=False)
    category = db.Column(db.String(50), nullable=False)  # 如: '基础概念', '机器学习', '深度学习', '大模型'
    definition = db.Column(db.Text, nullable=False)
    detailed_explanation = db.Column(db.Text)
    examples = db.Column(db.Text)  # JSON格式的示例
    related_terms = db.Column(db.Text)  # JSON格式的相关术语
    difficulty_level = db.Column(db.Integer, default=1)  # 1-5级难度
    tags = db.Column(db.Text)  # JSON格式的标签
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'term': self.term,
            'category': self.category,
            'definition': self.definition,
            'detailed_explanation': self.detailed_explanation,
            'examples': self.examples,
            'related_terms': self.related_terms,
            'difficulty_level': self.difficulty_level,
            'tags': self.tags,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }

class AICourse(db.Model):
    __tablename__ = 'ai_courses'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    category = db.Column(db.String(50), nullable=False)
    difficulty_level = db.Column(db.Integer, default=1)
    duration = db.Column(db.Integer)  # 学习时长(分钟)
    content = db.Column(db.Text)  # 课程内容
    prerequisites = db.Column(db.Text)  # 前置要求
    learning_objectives = db.Column(db.Text)  # 学习目标
    tags = db.Column(db.Text)  # JSON格式的标签
    is_published = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'category': self.category,
            'difficulty_level': self.difficulty_level,
            'duration': self.duration,
            'content': self.content,
            'prerequisites': self.prerequisites,
            'learning_objectives': self.learning_objectives,
            'tags': self.tags,
            'is_published': self.is_published,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }