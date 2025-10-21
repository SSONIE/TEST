import pytest
from app.models import Post, Category
from app import db

def test_get_posts(client, sample_post):
    """Test getting all posts"""
    response = client.get('/api/posts')

    assert response.status_code == 200
    data = response.get_json()
    assert 'posts' in data
    assert len(data['posts']) > 0

def test_get_post_by_id(client, sample_post):
    """Test getting a specific post"""
    response = client.get(f'/api/posts/{sample_post.id}')

    assert response.status_code == 200
    data = response.get_json()
    assert data['title'] == sample_post.title
    assert data['content'] == sample_post.content

def test_get_nonexistent_post(client):
    """Test getting a non-existent post"""
    response = client.get('/api/posts/999')

    assert response.status_code == 404

def test_create_post(client, auth_headers):
    """Test creating a new post"""
    response = client.post('/api/posts', headers=auth_headers, json={
        'title': 'Test Post',
        'content': 'Test content here',
        'published': True
    })

    assert response.status_code == 201
    data = response.get_json()
    assert data['message'] == 'Post created successfully'
    assert data['post']['title'] == 'Test Post'

def test_create_post_unauthorized(client):
    """Test creating post without auth"""
    response = client.post('/api/posts', json={
        'title': 'Test Post',
        'content': 'Test content'
    })

    assert response.status_code == 401

def test_create_post_missing_fields(client, auth_headers):
    """Test creating post with missing fields"""
    response = client.post('/api/posts', headers=auth_headers, json={
        'title': 'Test Post'
    })

    assert response.status_code == 400

def test_update_post(client, auth_headers, sample_post):
    """Test updating a post"""
    # First create a post as authenticated user
    create_response = client.post('/api/posts', headers=auth_headers, json={
        'title': 'Original Title',
        'content': 'Original content',
        'published': False
    })

    post_id = create_response.get_json()['post']['id']

    # Update the post
    response = client.put(f'/api/posts/{post_id}', headers=auth_headers, json={
        'title': 'Updated Title',
        'published': True
    })

    assert response.status_code == 200
    data = response.get_json()
    assert data['post']['title'] == 'Updated Title'
    assert data['post']['published'] == True

def test_delete_post(client, auth_headers):
    """Test deleting a post"""
    # First create a post
    create_response = client.post('/api/posts', headers=auth_headers, json={
        'title': 'To Be Deleted',
        'content': 'This will be deleted'
    })

    post_id = create_response.get_json()['post']['id']

    # Delete the post
    response = client.delete(f'/api/posts/{post_id}', headers=auth_headers)

    assert response.status_code == 200
    data = response.get_json()
    assert 'deleted successfully' in data['message']

def test_get_categories(client):
    """Test getting all categories"""
    response = client.get('/api/categories')

    assert response.status_code == 200
    data = response.get_json()
    assert 'categories' in data

def test_create_category(client, auth_headers):
    """Test creating a new category"""
    response = client.post('/api/categories', headers=auth_headers, json={
        'name': 'Technology',
        'description': 'Tech related posts'
    })

    assert response.status_code == 201
    data = response.get_json()
    assert data['category']['name'] == 'Technology'

def test_get_users(client, auth_headers):
    """Test getting all users"""
    response = client.get('/api/users', headers=auth_headers)

    assert response.status_code == 200
    data = response.get_json()
    assert 'users' in data

def test_get_user_by_id(client, sample_user):
    """Test getting a specific user"""
    response = client.get(f'/api/users/{sample_user.id}')

    assert response.status_code == 200
    data = response.get_json()
    assert data['username'] == sample_user.username

def test_get_user_posts(client, sample_user, sample_post):
    """Test getting posts by a specific user"""
    response = client.get(f'/api/users/{sample_user.id}/posts')

    assert response.status_code == 200
    data = response.get_json()
    assert 'posts' in data
