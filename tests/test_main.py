import pytest

def test_index(client):
    """Test index route"""
    response = client.get('/')

    assert response.status_code == 200
    data = response.get_json()
    assert 'name' in data
    assert 'endpoints' in data

def test_health_check(client):
    """Test health check endpoint"""
    response = client.get('/health')

    assert response.status_code == 200
    data = response.get_json()
    assert data['status'] == 'healthy'
    assert data['database'] == 'connected'

def test_stats(client, sample_user, sample_post):
    """Test stats endpoint"""
    response = client.get('/stats')

    assert response.status_code == 200
    data = response.get_json()
    assert 'users' in data
    assert 'posts' in data
    assert 'categories' in data
    assert data['users'] >= 1
    assert data['posts'] >= 1

def test_not_found(client):
    """Test 404 error handling"""
    response = client.get('/nonexistent')

    assert response.status_code == 404
    data = response.get_json()
    assert 'error' in data
