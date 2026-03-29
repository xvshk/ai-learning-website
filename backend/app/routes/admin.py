from flask import Blueprint, request, jsonify
from app.models.user import User
from app.models.ai_term import AITerm, AICourse
from app import db
from flask_jwt_extended import jwt_required, get_jwt_identity

bp = Blueprint('admin', __name__, url_prefix='/api/admin')


def admin_required(fn):
    """管理员权限检查装饰器"""
    from functools import wraps

    @wraps(fn)
    @jwt_required()
    def wrapper(*args, **kwargs):
        user_id = int(get_jwt_identity())
        user = User.query.get(user_id)
        if not user or user.role != 'admin':
            return jsonify({'error': '需要管理员权限'}), 403
        return fn(*args, **kwargs)

    return wrapper


@bp.route('/stats', methods=['GET'])
@admin_required
def get_stats():
    """获取统计数据"""
    try:
        stats = {
            'users': User.query.count(),
            'courses': AICourse.query.count(),
            'terms': AITerm.query.count(),
            'learning_records': 0  # 暂时为0，后续可以添加学习记录表
        }
        return jsonify(stats), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@bp.route('/users', methods=['GET'])
@admin_required
def get_users():
    """获取用户列表"""
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        role = request.args.get('role')

        query = User.query
        if role:
            query = query.filter_by(role=role)

        pagination = query.paginate(page=page, per_page=per_page, error_out=False)
        users = [user.to_dict() for user in pagination.items]

        return jsonify({
            'users': users,
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': page
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@bp.route('/users/<int:user_id>', methods=['GET'])
@admin_required
def get_user(user_id):
    """获取单个用户详情"""
    try:
        user = User.query.get_or_404(user_id)
        return jsonify(user.to_dict()), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 404


@bp.route('/users/<int:user_id>', methods=['PUT'])
@admin_required
def update_user(user_id):
    """更新用户信息"""
    try:
        user = User.query.get_or_404(user_id)
        data = request.get_json()

        # 更新允许的字段
        allowed_fields = ['username', 'email', 'full_name', 'role', 'bio']
        for field in allowed_fields:
            if field in data:
                setattr(user, field, data[field])

        # 如果提供了新密码
        if 'password' in data and data['password']:
            user.set_password(data['password'])

        db.session.commit()
        return jsonify({
            'message': '用户更新成功',
            'user': user.to_dict()
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@bp.route('/users/<int:user_id>', methods=['DELETE'])
@admin_required
def delete_user(user_id):
    """删除用户"""
    try:
        user = User.query.get_or_404(user_id)

        # 防止删除自己
        current_user_id = int(get_jwt_identity())
        if user.id == current_user_id:
            return jsonify({'error': '不能删除当前登录的用户'}), 400

        db.session.delete(user)
        db.session.commit()
        return jsonify({'message': '用户删除成功'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@bp.route('/users', methods=['POST'])
@admin_required
def create_user():
    """创建新用户（管理员功能）"""
    try:
        data = request.get_json()

        # 验证必填字段
        if not data.get('username') or not data.get('email') or not data.get('password'):
            return jsonify({'error': '用户名、邮箱和密码都是必填项'}), 400

        # 检查用户名是否已存在
        if User.query.filter_by(username=data['username']).first():
            return jsonify({'error': '用户名已存在'}), 400

        # 检查邮箱是否已存在
        if User.query.filter_by(email=data['email']).first():
            return jsonify({'error': '邮箱已被注册'}), 400

        # 创建用户
        user = User(
            username=data['username'],
            email=data['email'],
            full_name=data.get('full_name', ''),
            role=data.get('role', 'student')
        )
        user.set_password(data['password'])

        db.session.add(user)
        db.session.commit()

        return jsonify({
            'message': '用户创建成功',
            'user': user.to_dict()
        }), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@bp.route('/courses', methods=['POST'])
@admin_required
def create_course():
    """创建课程"""
    try:
        data = request.get_json()

        course = AICourse(
            title=data.get('title'),
            description=data.get('description'),
            category=data.get('category'),
            difficulty_level=data.get('difficulty_level', 1),
            duration_minutes=data.get('duration_minutes'),
            image_url=data.get('image_url'),
            is_published=data.get('is_published', True)
        )

        db.session.add(course)
        db.session.commit()

        return jsonify({
            'message': '课程创建成功',
            'course': course.to_dict()
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@bp.route('/courses/<int:course_id>', methods=['PUT'])
@admin_required
def update_course(course_id):
    """更新课程"""
    try:
        course = AICourse.query.get_or_404(course_id)
        data = request.get_json()

        allowed_fields = ['title', 'description', 'category', 'difficulty_level',
                         'duration_minutes', 'image_url', 'is_published']
        for field in allowed_fields:
            if field in data:
                setattr(course, field, data[field])

        db.session.commit()
        return jsonify({
            'message': '课程更新成功',
            'course': course.to_dict()
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@bp.route('/courses/<int:course_id>', methods=['DELETE'])
@admin_required
def delete_course(course_id):
    """删除课程"""
    try:
        course = AICourse.query.get_or_404(course_id)
        db.session.delete(course)
        db.session.commit()
        return jsonify({'message': '课程删除成功'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@bp.route('/terms', methods=['POST'])
@admin_required
def create_term():
    """创建AI术语"""
    try:
        data = request.get_json()

        term = AITerm(
            term=data.get('term'),
            definition=data.get('definition'),
            category=data.get('category'),
            difficulty_level=data.get('difficulty_level', 1),
            example=data.get('example')
        )

        db.session.add(term)
        db.session.commit()

        return jsonify({
            'message': '术语创建成功',
            'term': term.to_dict()
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@bp.route('/terms/<int:term_id>', methods=['PUT'])
@admin_required
def update_term(term_id):
    """更新术语"""
    try:
        term = AITerm.query.get_or_404(term_id)
        data = request.get_json()

        allowed_fields = ['term', 'definition', 'category', 'difficulty_level', 'example']
        for field in allowed_fields:
            if field in data:
                setattr(term, field, data[field])

        db.session.commit()
        return jsonify({
            'message': '术语更新成功',
            'term': term.to_dict()
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@bp.route('/terms/<int:term_id>', methods=['DELETE'])
@admin_required
def delete_term(term_id):
    """删除术语"""
    try:
        term = AITerm.query.get_or_404(term_id)
        db.session.delete(term)
        db.session.commit()
        return jsonify({'message': '术语删除成功'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500
