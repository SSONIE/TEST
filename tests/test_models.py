import pytest
from app.models import User, Post, Category
from app import db

def test_user_creation(app):
    """Test creating a user"""
    user = User(username='testuser', email='test@example.com')
    user.set_password('password123')

    db.session.add(user)
    db.session.commit()

    assert user.id is not None
    assert user.username == 'testuser'
    assert user.email == 'test@example.com'
    assert user.check_password('password123')

def test_user_password_hashing(app):
    """Test password hashing"""
    user = User(username='testuser', email='test@example.com')
    user.set_password('mypassword')

    assert user.password_hash != 'mypassword'
    assert user.check_password('mypassword')
    assert not user.check_password('wrongpassword')

def test_user_to_dict(app, sample_user):
    """Test user to_dict method"""
    user_dict = sample_user.to_dict()

    assert 'id' in user_dict
    assert 'username' in user_dict
    assert 'email' in user_dict
    assert 'created_at' in user_dict
    assert 'password_hash' not in user_dict

def test_post_creation(app, sample_user):
    """Test creating a post"""
    post = Post(
        title='Test Post',
        content='Test content',
        user_id=sample_user.id
    )

    db.session.add(post)
    db.session.commit()

    assert post.id is not None
    assert post.title == 'Test Post'
    assert post.user_id == sample_user.id

def test_post_to_dict(app, sample_post):
    """Test post to_dict method"""
    post_dict = sample_post.to_dict()

    assert 'id' in post_dict
    assert 'title' in post_dict
    assert 'content' in post_dict
    assert 'created_at' in post_dict
    assert 'author' in post_dict

def test_category_creation(app):
    """Test creating a category"""
    category = Category(name='Technology', description='Tech posts')

    db.session.add(category)
    db.session.commit()

    assert category.id is not None
    assert category.name == 'Technology'

def test_user_posts_relationship(app, sample_user):
    """Test user-posts relationship"""
    post1 = Post(title='Post 1', content='Content 1', user_id=sample_user.id)
    post2 = Post(title='Post 2', content='Content 2', user_id=sample_user.id)

    db.session.add_all([post1, post2])
    db.session.commit()

    assert sample_user.posts.count() == 2
