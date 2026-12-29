"""
Test suite for Flask Challenge 01: Basic API
Run with: python -m pytest flask/tests/test_01_level1_basic_api.py -v
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'solutions'))

import pytest
from flask import json

def test_flask_basic_api():
    """Test Flask basic API endpoints"""
    try:
        from flask.solutions import level1_basic_api as app_module
        app = app_module.app
        client = app.test_client()
        
        # Test GET /todos
        response = client.get('/todos')
        assert response.status_code == 200
        
        # Test POST /todos
        response = client.post('/todos', 
                             json={'title': 'Test', 'completed': False},
                             content_type='application/json')
        assert response.status_code in [200, 201]
        
        print("✅ Flask basic API tests passed!")
    except ImportError:
        pytest.skip("Flask solution not yet implemented")

if __name__ == "__main__":
    test_flask_basic_api()
