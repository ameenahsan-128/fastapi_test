"""
🟡 LEVEL 2: Flask with Database (20 minutes)

CHALLENGE: Create a Flask API with SQLite database for a User management system

REQUIREMENTS:
1. Use SQLite database (users.db)
2. User model: id, username, email, created_at
3. Implement endpoints:
   - GET /users - Get all users
   - GET /users/<id> - Get user by ID
   - POST /users - Create user (validate email format)
   - DELETE /users/<id> - Delete user

4. Use proper error handling
5. Validate email format before creating user

HINTS:
- Use sqlite3 module
- Email validation: check for @ and .
- Return 400 for validation errors
- Return 404 for not found

⏱️ START YOUR TIMER NOW!
"""

from flask import Flask, request, jsonify
import sqlite3
from datetime import datetime
import re

app = Flask(__name__)
DATABASE = 'users.db'


def get_db():
    """Get database connection"""
    pass  # TODO: Implement this


def init_db():
    """Initialize database with users table"""
    pass  # TODO: Implement this


def validate_email(email):
    """Validate email format"""
    pass  # TODO: Implement this


@app.route('/users', methods=['GET'])
def get_users():
    """Get all users"""
    pass  # TODO: Implement this


@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    """Get user by ID"""
    pass  # TODO: Implement this


@app.route('/users', methods=['POST'])
def create_user():
    """Create a new user"""
    pass  # TODO: Implement this


@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    """Delete a user"""
    pass  # TODO: Implement this


if __name__ == '__main__':
    init_db()
    app.run(debug=True, port=5000)


# TESTING COMMANDS:
"""
# Create user
curl -X POST http://localhost:5000/users -H "Content-Type: application/json" -d '{"username": "john", "email": "john@example.com"}'

# Get all users
curl http://localhost:5000/users

# Get specific user
curl http://localhost:5000/users/1

# Delete user
curl -X DELETE http://localhost:5000/users/1
"""
