# Simple pytest tests for the Flask app
from app import app

def test_home_page():
    client = app.test_client()
    response = client.get('/')
    assert response.status_code == 200
    assert b'Check Weather' in response.data or b'DevOps Weather App' in response.data
