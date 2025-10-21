from flask import Blueprint, request, jsonify, current_app
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models import User, Post, Category

bp = Blueprint('api', __name__, url_prefix='/api')

# Posts endpoints
@bp.route('/posts', methods=['GET'])
def get_posts():
    """Get all published posts"""
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)

        posts = Post.query.filter_by(published=True).order_by(
            Post.created_at.desc()
        ).paginate(page=page, per_page=per_page, error_out=False)

        return jsonify({
            'posts': [post.to_dict() for post in posts.items],
            'total': posts.total,
            'pages': posts.pages,
            'current_page': page
        }), 200

    except Exception as e:
        current_app.logger.error(f'Get posts error: {str(e)}')
        return jsonify({'error': 'Failed to fetch posts'}), 500

@bp.route('/posts/<int:post_id>', methods=['GET'])
def get_post(post_id):
    """Get a single post by ID"""
    try:
        post = Post.query.get(post_id)

        if not post:
            return jsonify({'error': 'Post not found'}), 404

        if not post.published:
            return jsonify({'error': 'Post not available'}), 403

        return jsonify(post.to_dict()), 200

    except Exception as e:
        current_app.logger.error(f'Get post error: {str(e)}')
        return jsonify({'error': 'Failed to fetch post'}), 500

@bp.route('/posts', methods=['POST'])
@jwt_required()
def create_post():
    """Create a new post"""
    try:
        data = request.get_json()
        user_id = get_jwt_identity()

        if not data or not data.get('title') or not data.get('content'):
            return jsonify({'error': 'Missing required fields'}), 400

        post = Post(
            title=data['title'],
            content=data['content'],
            published=data.get('published', False),
            user_id=user_id
        )

        db.session.add(post)
        db.session.commit()

        current_app.logger.info(f'New post created: {post.title} by user {user_id}')

        return jsonify({
            'message': 'Post created successfully',
            'post': post.to_dict()
        }), 201

    except Exception as e:
        db.session.rollback()
        current_app.logger.error(f'Create post error: {str(e)}')
        return jsonify({'error': 'Failed to create post'}), 500

@bp.route('/posts/<int:post_id>', methods=['PUT'])
@jwt_required()
def update_post(post_id):
    """Update an existing post"""
    try:
        user_id = get_jwt_identity()
        post = Post.query.get(post_id)

        if not post:
            return jsonify({'error': 'Post not found'}), 404

        if post.user_id != user_id:
            return jsonify({'error': 'Unauthorized'}), 403

        data = request.get_json()

        if data.get('title'):
            post.title = data['title']
        if data.get('content'):
            post.content = data['content']
        if 'published' in data:
            post.published = data['published']

        db.session.commit()

        current_app.logger.info(f'Post updated: {post.title} by user {user_id}')

        return jsonify({
            'message': 'Post updated successfully',
            'post': post.to_dict()
        }), 200

    except Exception as e:
        db.session.rollback()
        current_app.logger.error(f'Update post error: {str(e)}')
        return jsonify({'error': 'Failed to update post'}), 500

@bp.route('/posts/<int:post_id>', methods=['DELETE'])
@jwt_required()
def delete_post(post_id):
    """Delete a post"""
    try:
        user_id = get_jwt_identity()
        post = Post.query.get(post_id)

        if not post:
            return jsonify({'error': 'Post not found'}), 404

        if post.user_id != user_id:
            return jsonify({'error': 'Unauthorized'}), 403

        db.session.delete(post)
        db.session.commit()

        current_app.logger.info(f'Post deleted: {post_id} by user {user_id}')

        return jsonify({'message': 'Post deleted successfully'}), 200

    except Exception as e:
        db.session.rollback()
        current_app.logger.error(f'Delete post error: {str(e)}')
        return jsonify({'error': 'Failed to delete post'}), 500

# Categories endpoints
@bp.route('/categories', methods=['GET'])
def get_categories():
    """Get all categories"""
    try:
        categories = Category.query.all()
        return jsonify({
            'categories': [cat.to_dict() for cat in categories]
        }), 200

    except Exception as e:
        current_app.logger.error(f'Get categories error: {str(e)}')
        return jsonify({'error': 'Failed to fetch categories'}), 500

@bp.route('/categories', methods=['POST'])
@jwt_required()
def create_category():
    """Create a new category"""
    try:
        data = request.get_json()

        if not data or not data.get('name'):
            return jsonify({'error': 'Missing required fields'}), 400

        if Category.query.filter_by(name=data['name']).first():
            return jsonify({'error': 'Category already exists'}), 400

        category = Category(
            name=data['name'],
            description=data.get('description', '')
        )

        db.session.add(category)
        db.session.commit()

        current_app.logger.info(f'New category created: {category.name}')

        return jsonify({
            'message': 'Category created successfully',
            'category': category.to_dict()
        }), 201

    except Exception as e:
        db.session.rollback()
        current_app.logger.error(f'Create category error: {str(e)}')
        return jsonify({'error': 'Failed to create category'}), 500

# User endpoints
@bp.route('/users', methods=['GET'])
@jwt_required()
def get_users():
    """Get all users (admin only in real app)"""
    try:
        users = User.query.all()
        return jsonify({
            'users': [user.to_dict() for user in users]
        }), 200

    except Exception as e:
        current_app.logger.error(f'Get users error: {str(e)}')
        return jsonify({'error': 'Failed to fetch users'}), 500

@bp.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    """Get a user by ID"""
    try:
        user = User.query.get(user_id)

        if not user:
            return jsonify({'error': 'User not found'}), 404

        return jsonify(user.to_dict()), 200

    except Exception as e:
        current_app.logger.error(f'Get user error: {str(e)}')
        return jsonify({'error': 'Failed to fetch user'}), 500

@bp.route('/users/<int:user_id>/posts', methods=['GET'])
def get_user_posts(user_id):
    """Get all posts by a specific user"""
    try:
        user = User.query.get(user_id)

        if not user:
            return jsonify({'error': 'User not found'}), 404

        posts = Post.query.filter_by(user_id=user_id, published=True).order_by(
            Post.created_at.desc()
        ).all()

        return jsonify({
            'posts': [post.to_dict() for post in posts]
        }), 200

    except Exception as e:
        current_app.logger.error(f'Get user posts error: {str(e)}')
        return jsonify({'error': 'Failed to fetch user posts'}), 500
