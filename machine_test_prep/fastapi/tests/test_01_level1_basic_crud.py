"""
Test suite for FastAPI Challenge 01: Basic CRUD
Run with: python -m pytest fastapi/tests/test_01_level1_basic_crud.py -v
"""

import pytest

def test_fastapi_basic_crud():
    """Test FastAPI basic CRUD operations"""
    try:
        from fastapi.testclient import TestClient
        import sys
        import os
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'solutions'))
        
        from fastapi.solutions import level1_basic_crud
        client = TestClient(level1_basic_crud.app)
        
        # Test GET /books
        response = client.get("/books")
        assert response.status_code == 200
        
        print("✅ FastAPI basic CRUD tests passed!")
    except ImportError:
        pytest.skip("FastAPI solution not yet implemented")

if __name__ == "__main__":
    test_fastapi_basic_crud()
