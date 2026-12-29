"""
Test suite for FastAPI Challenge 02: Async & Dependencies
Run with: python -m pytest fastapi/tests/test_02_level2_async_deps.py -v
"""

import pytest

def test_fastapi_async_deps():
    """Test FastAPI async and dependencies"""
    try:
        from fastapi.testclient import TestClient
        import sys
        import os
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'solutions'))
        
        from fastapi.solutions import level2_async_deps
        client = TestClient(level2_async_deps.app)
        
        # Test public endpoint
        response = client.get("/products")
        assert response.status_code == 200
        
        print("✅ FastAPI async/deps tests passed!")
    except ImportError:
        pytest.skip("FastAPI async solution not yet implemented")

if __name__ == "__main__":
    test_fastapi_async_deps()
