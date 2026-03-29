from flask import Blueprint, request, jsonify
from app.models.ai_term import AITerm
from app.models.user import User
from app import db
from flask_jwt_extended import jwt_required, get_jwt_identity

bp = Blueprint('ai_terms', __name__, url_prefix='/api/ai-terms')

@bp.route('/', methods=['GET'])
def get_ai_terms():
    """获取AI术语列表"""
    try:
        # 分页参数
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 20, type=int)
        category = request.args.get('category')
        search = request.args.get('search')
        difficulty = request.args.get('difficulty', type=int)

        # 构建查询
        query = AITerm.query

        if category:
            query = query.filter(AITerm.category == category)
        if search:
            query = query.filter(AITerm.term.contains(search) | AITerm.definition.contains(search))
        if difficulty:
            query = query.filter(AITerm.difficulty_level == difficulty)

        # 分页
        pagination = query.paginate(
            page=page, per_page=per_page, error_out=False
        )

        terms = [term.to_dict() for term in pagination.items]

        return jsonify({
            'terms': terms,
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': page
        }), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/<int:term_id>', methods=['GET'])
def get_ai_term(term_id):
    """获取单个AI术语详情"""
    try:
        term = AITerm.query.get_or_404(term_id)
        return jsonify(term.to_dict()), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 404

@bp.route('/categories', methods=['GET'])
def get_categories():
    """获取所有AI术语分类"""
    try:
        categories = db.session.query(AITerm.category).distinct().all()
        category_list = [cat[0] for cat in categories]
        return jsonify({'categories': category_list}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/search', methods=['GET'])
def search_terms():
    """搜索AI术语"""
    try:
        query = request.args.get('q', '')
        if not query:
            return jsonify({'terms': []}), 200

        terms = AITerm.query.filter(
            AITerm.term.contains(query) |
            AITerm.definition.contains(query) |
            AITerm.tags.contains(query)
        ).limit(10).all()

        result = [term.to_dict() for term in terms]
        return jsonify({'terms': result}), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/random', methods=['GET'])
def get_random_terms():
    """获取随机AI术语"""
    try:
        count = request.args.get('count', 5, type=int)
        terms = AITerm.query.order_by(db.func.random()).limit(count).all()
        result = [term.to_dict() for term in terms]
        return jsonify({'terms': result}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/difficulty/<int:level>', methods=['GET'])
def get_terms_by_difficulty(level):
    """根据难度级别获取术语"""
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 20, type=int)

        pagination = AITerm.query.filter(
            AITerm.difficulty_level == level
        ).paginate(page=page, per_page=per_page, error_out=False)

        terms = [term.to_dict() for term in pagination.items]

        return jsonify({
            'terms': terms,
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': page,
            'difficulty_level': level
        }), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500