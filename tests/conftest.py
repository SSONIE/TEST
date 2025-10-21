import pytest
from app import create_app, db
from app.models import User, Post, Category

@pytest.fixture
def app():
    """Create application for testing"""
    app = create_app('testing')

    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()

@pytest.fixture
def client(app):
    """Create test client"""
    return app.test_client()

@pytest.fixture
def runner(app):
    """Create test CLI runner"""
    return app.test_cli_runner()

@pytest.fixture
def auth_headers(client):
    """Create authenticated user and return auth headers"""
    # Register user
    client.post('/auth/register', json={
        'username': 'testuser',
        'email': 'test@example.com',
        'password': 'testpass123'
    })

    # Login
    response = client.post('/auth/login', json={
        'username': 'testuser',
        'password': 'testpass123'
    })

    token = response.get_json()['access_token']
    return {'Authorization': f'Bearer {token}'}

@pytest.fixture
def sample_user(app):
    """Create a sample user"""
    user = User(username='sampleuser', email='sample@example.com')
    user.set_password('password123')
    db.session.add(user)
    db.session.commit()
    return user

@pytest.fixture
def sample_post(app, sample_user):
    """Create a sample post"""
    post = Post(
        title='Sample Post',
        content='This is sample content',
        published=True,
        user_id=sample_user.id
    )
    db.session.add(post)
    db.session.commit()
    return post
