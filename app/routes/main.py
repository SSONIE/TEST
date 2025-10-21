from flask import Blueprint, jsonify, current_app
from app import db
from app.models import User, Post, Category

bp = Blueprint('main', __name__)

@bp.route('/')
def index():
    """Home route with API information"""
    return jsonify({
        'name': 'Flask REST API',
        'version': '1.0.0',
        'description': 'A feature-rich REST API with authentication, posts, and categories',
        'endpoints': {
            'auth': {
                'register': 'POST /auth/register',
                'login': 'POST /auth/login',
                'logout': 'POST /auth/logout',
                'refresh': 'POST /auth/refresh',
                'me': 'GET /auth/me'
            },
            'posts': {
                'list': 'GET /api/posts',
                'get': 'GET /api/posts/<id>',
                'create': 'POST /api/posts',
                'update': 'PUT /api/posts/<id>',
                'delete': 'DELETE /api/posts/<id>'
            },
            'categories': {
                'list': 'GET /api/categories',
                'create': 'POST /api/categories'
            },
            'users': {
                'list': 'GET /api/users',
                'get': 'GET /api/users/<id>',
                'posts': 'GET /api/users/<id>/posts'
            }
        }
    }), 200

@bp.route('/health')
def health():
    """Health check endpoint"""
    try:
        # Check database connection
        db.session.execute(db.text('SELECT 1'))

        return jsonify({
            'status': 'healthy',
            'database': 'connected'
        }), 200

    except Exception as e:
        current_app.logger.error(f'Health check failed: {str(e)}')
        return jsonify({
            'status': 'unhealthy',
            'database': 'disconnected',
            'error': str(e)
        }), 500

@bp.route('/stats')
def stats():
    """Get application statistics"""
    try:
        user_count = User.query.count()
        post_count = Post.query.count()
        published_post_count = Post.query.filter_by(published=True).count()
        category_count = Category.query.count()

        return jsonify({
            'users': user_count,
            'posts': post_count,
            'published_posts': published_post_count,
            'categories': category_count
        }), 200

    except Exception as e:
        current_app.logger.error(f'Stats error: {str(e)}')
        return jsonify({'error': 'Failed to fetch stats'}), 500

@bp.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Resource not found'}), 404

@bp.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    db.session.rollback()
    return jsonify({'error': 'Internal server error'}), 500
