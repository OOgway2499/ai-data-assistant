import os
import pytest
import io
from app import create_app
from database.db import db

@pytest.fixture
def client():
    # Use an in-memory db for testing
    class TestConfig:
        TESTING = True
        SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
        SQLALCHEMY_TRACK_MODIFICATIONS = False
        UPLOAD_FOLDER = os.path.join(os.getcwd(), 'test_uploads')
        GROK_API_KEY = "test_key"
        
    app = create_app(TestConfig)
    
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
        yield client

def test_health_check(client):
    response = client.get('/health')
    assert response.status_code == 200
    assert response.json == {"status": "healthy"}

def test_upload_missing_file(client):
    response = client.post('/datasets/upload')
    assert response.status_code == 400
    assert "error" in response.json

def test_upload_invalid_file(client):
    data = {'file': (io.BytesIO(b"not CSV content"), 'test.txt')}
    response = client.post('/datasets/upload', data=data, content_type='multipart/form-data')
    assert response.status_code == 400
    assert "must be a CSV" in response.json['error']

def test_analyze_missing_payload(client):
    response = client.post('/chat/analyze', json={})
    assert response.status_code == 400
    assert "required" in response.json['error'].lower() or "invalid" in response.json['error'].lower()

def test_analyze_invalid_dataset(client):
    response = client.post('/chat/analyze', json={'dataset_id': 9999, 'question': 'test'})
    assert response.status_code == 404
    assert 'not found' in response.json['error'].lower()
