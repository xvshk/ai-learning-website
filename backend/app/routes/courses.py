from flask import Blueprint, request, jsonify
from app.models.ai_term import AICourse
from app import db
from flask_jwt_extended import jwt_required, get_jwt_identity

bp = Blueprint('courses', __name__, url_prefix='/api/courses')

@bp.route('/', methods=['GET'])
def get_courses():
    """获取课程列表"""
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        category = request.args.get('category')
        difficulty = request.args.get('difficulty', type=int)

        query = AICourse.query.filter_by(is_published=True)

        if category:
            query = query.filter(AICourse.category == category)
        if difficulty:
            query = query.filter(AICourse.difficulty_level == difficulty)

        pagination = query.paginate(
            page=page, per_page=per_page, error_out=False
        )

        courses = [course.to_dict() for course in pagination.items]

        return jsonify({
            'courses': courses,
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': page
        }), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/<int:course_id>', methods=['GET'])
def get_course(course_id):
    """获取单个课程详情"""
    try:
        course = AICourse.query.get_or_404(course_id)
        return jsonify(course.to_dict()), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 404

@bp.route('/categories', methods=['GET'])
def get_course_categories():
    """获取所有课程分类"""
    try:
        categories = db.session.query(AICourse.category).distinct().all()
        category_list = [cat[0] for cat in categories if cat[0]]
        return jsonify({'categories': category_list}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/recommended', methods=['GET'])
def get_recommended_courses():
    """获取推荐课程"""
    try:
        count = request.args.get('count', 5, type=int)
        courses = AICourse.query.filter_by(is_published=True).limit(count).all()
        result = [course.to_dict() for course in courses]
        return jsonify({'courses': result}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500