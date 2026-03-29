from flask import Blueprint, request, jsonify
from app.models.user import User
from app import db
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity

bp = Blueprint('auth', __name__, url_prefix='/api/auth')


@bp.route('/register', methods=['POST'])
def register():
    """用户注册"""
    try:
        data = request.get_json()

        # 验证输入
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
            full_name=data.get('full_name', '')
        )
        user.set_password(data['password'])

        db.session.add(user)
        db.session.commit()

        return jsonify({
            'message': '注册成功',
            'user': user.to_dict()
        }), 201

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@bp.route('/login', methods=['POST'])
def login():
    """用户登录"""
    try:
        data = request.get_json()

        if not data.get('username') or not data.get('password'):
            return jsonify({'error': '用户名和密码都是必填项'}), 400

        # 查找用户
        user = User.query.filter_by(username=data['username']).first()

        if not user or not user.check_password(data['password']):
            return jsonify({'error': '用户名或密码错误'}), 401

        # 生成JWT令牌
        access_token = create_access_token(identity=str(user.id))

        return jsonify({
            'message': '登录成功',
            'access_token': access_token,
            'user': user.to_dict()
        }), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@bp.route('/profile', methods=['GET'])
@jwt_required()
def get_profile():
    """获取用户资料"""
    try:
        user_id = int(get_jwt_identity())
        user = User.query.get(user_id)

        if not user:
            return jsonify({'error': '用户不存在'}), 404

        return jsonify(user.to_dict()), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@bp.route('/profile', methods=['PUT'])
@jwt_required()
def update_profile():
    """更新用户资料"""
    try:
        user_id = int(get_jwt_identity())
        user = User.query.get(user_id)

        if not user:
            return jsonify({'error': '用户不存在'}), 404

        data = request.get_json()

        # 更新允许的字段
        allowed_fields = ['full_name', 'avatar', 'bio']
        for field in allowed_fields:
            if field in data:
                setattr(user, field, data[field])

        db.session.commit()

        return jsonify({
            'message': '资料更新成功',
            'user': user.to_dict()
        }), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@bp.route('/change-password', methods=['POST'])
@jwt_required()
def change_password():
    """修改密码"""
    try:
        user_id = int(get_jwt_identity())
        user = User.query.get(user_id)

        if not user:
            return jsonify({'error': '用户不存在'}), 404

        data = request.get_json()
        old_password = data.get('old_password')
        new_password = data.get('new_password')

        # 验证旧密码
        if not user.check_password(old_password):
            return jsonify({'error': '原密码错误'}), 400

        # 验证新密码
        if not new_password or len(new_password) < 6:
            return jsonify({'error': '新密码长度至少6位'}), 400

        # 更新密码
        user.set_password(new_password)
        db.session.commit()

        return jsonify({'message': '密码修改成功'}), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@bp.route('/stats', methods=['GET'])
@jwt_required()
def get_user_stats():
    """获取用户学习统计"""
    try:
        user_id = int(get_jwt_identity())
        user = User.query.get(user_id)

        if not user:
            return jsonify({'error': '用户不存在'}), 404

        # 计算注册天数
        from datetime import datetime
        days_since_joined = (datetime.utcnow() - user.created_at).days

        # TODO: 后续可以从学习记录表中获取真实数据
        stats = {
            'terms_learned': 0,  # 已学术语数
            'courses_completed': 0,  # 已完成课程数
            'study_days': days_since_joined,  # 注册天数
            'total_study_time': 0,  # 总学习时长（分钟）
            'points': user.points,  # 积分
            'level': user.level,  # 等级
            'next_level_points': user.level * 100,  # 下一级所需积分
            'achievements': [  # 成就列表
                {
                    'id': 1,
                    'name': '初学者',
                    'description': '完成首次登录',
                    'icon': 'Star',
                    'unlocked': True,
                    'unlocked_at': user.created_at.isoformat() if user.created_at else None
                },
                {
                    'id': 2,
                    'name': '学习者',
                    'description': '累计学习7天',
                    'icon': 'Calendar',
                    'unlocked': days_since_joined >= 7,
                    'unlocked_at': None
                },
                {
                    'id': 3,
                    'name': '探索者',
                    'description': '学习10个AI术语',
                    'icon': 'Search',
                    'unlocked': False,
                    'unlocked_at': None
                },
                {
                    'id': 4,
                    'name': '课程达人',
                    'description': '完成第一门课程',
                    'icon': 'Trophy',
                    'unlocked': False,
                    'unlocked_at': None
                }
            ]
        }

        return jsonify(stats), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500
