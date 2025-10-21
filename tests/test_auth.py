import pytest
from app.models import User
from app import db

def test_register_success(client):
    """Test successful user registration"""
    response = client.post('/auth/register', json={
        'username': 'newuser',
        'email': 'newuser@example.com',
        'password': 'password123'
    })

    assert response.status_code == 201
    data = response.get_json()
    assert data['message'] == 'User created successfully'
    assert data['user']['username'] == 'newuser'
    assert data['user']['email'] == 'newuser@example.com'

def test_register_missing_fields(client):
    """Test registration with missing fields"""
    response = client.post('/auth/register', json={
        'username': 'newuser'
    })

    assert response.status_code == 400
    data = response.get_json()
    assert 'error' in data

def test_register_duplicate_username(client, sample_user):
    """Test registration with duplicate username"""
    response = client.post('/auth/register', json={
        'username': sample_user.username,
        'email': 'different@example.com',
        'password': 'password123'
    })

    assert response.status_code == 400
    data = response.get_json()
    assert 'already exists' in data['error']

def test_login_success(client, sample_user):
    """Test successful login"""
    response = client.post('/auth/login', json={
        'username': sample_user.username,
        'password': 'password123'
    })

    assert response.status_code == 200
    data = response.get_json()
    assert 'access_token' in data
    assert 'refresh_token' in data
    assert data['user']['username'] == sample_user.username

def test_login_invalid_credentials(client):
    """Test login with invalid credentials"""
    response = client.post('/auth/login', json={
        'username': 'nonexistent',
        'password': 'wrongpass'
    })

    assert response.status_code == 401
    data = response.get_json()
    assert 'error' in data

def test_login_missing_credentials(client):
    """Test login with missing credentials"""
    response = client.post('/auth/login', json={
        'username': 'testuser'
    })

    assert response.status_code == 400

def test_get_current_user(client, auth_headers):
    """Test getting current user info"""
    response = client.get('/auth/me', headers=auth_headers)

    assert response.status_code == 200
    data = response.get_json()
    assert 'username' in data
    assert 'email' in data

def test_get_current_user_unauthorized(client):
    """Test getting current user without auth"""
    response = client.get('/auth/me')

    assert response.status_code == 401
