import pytest
from app import app


@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


def test_hello_world(client):
    """Test the root route returns 'Hello, World!'"""
    response = client.get('/')
    assert response.status_code == 200
    assert response.data == b"Hello, World!"


def test_health(client):
    """Test the health route returns JSON with status ok"""
    response = client.get('/health')
    assert response.status_code == 200
    assert response.json == {"status": "ok"}


def test_greet(client):
    """Test the greet route returns personalized greeting"""
    response = client.get('/greet/Alice')
    assert response.status_code == 200
    assert response.data == b"Hello, Alice!"
    
    response = client.get('/greet/Bob')
    assert response.status_code == 200
    assert response.data == b"Hello, Bob!"


def test_about(client):
    response = client.get('/about')
    assert response.status_code == 200
    assert b'About' in response.data
