"""
SOLUTIONS: Flask with Database
"""

from flask import Flask, request, jsonify
import sqlite3
from datetime import datetime
import re

app = Flask(__name__)
DATABASE = 'users.db'


def get_db():
    """Get database connection"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row  # Return rows as dictionaries
    return conn


def init_db():
    """Initialize database with users table"""
    conn = get_db()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            email TEXT NOT NULL UNIQUE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()


def validate_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


@app.route('/users', methods=['GET'])
def get_users():
    """Get all users"""
    conn = get_db()
    users = conn.execute('SELECT * FROM users').fetchall()
    conn.close()
    
    # Convert to list of dicts
    return jsonify([dict(user) for user in users]), 200


@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    """Get user by ID"""
    conn = get_db()
    user = conn.execute('SELECT * FROM users WHERE id = ?', (user_id,)).fetchone()
    conn.close()
    
    if user is None:
        return jsonify({"error": "User not found"}), 404
    
    return jsonify(dict(user)), 200


@app.route('/users', methods=['POST'])
def create_user():
    """Create a new user"""
    # Validate request
    if not request.json:
        return jsonify({"error": "Request must be JSON"}), 400
    
    username = request.json.get('username')
    email = request.json.get('email')
    
    # Validate required fields
    if not username or not email:
        return jsonify({"error": "Username and email are required"}), 400
    
    # Validate email format
    if not validate_email(email):
        return jsonify({"error": "Invalid email format"}), 400
    
    # Insert into database
    try:
        conn = get_db()
        cursor = conn.execute(
            'INSERT INTO users (username, email) VALUES (?, ?)',
            (username, email)
        )
        user_id = cursor.lastrowid
        conn.commit()
        
        # Get the created user
        user = conn.execute('SELECT * FROM users WHERE id = ?', (user_id,)).fetchone()
        conn.close()
        
        return jsonify(dict(user)), 201
    
    except sqlite3.IntegrityError:
        return jsonify({"error": "Username or email already exists"}), 400


@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    """Delete a user"""
    conn = get_db()
    
    # Check if user exists
    user = conn.execute('SELECT * FROM users WHERE id = ?', (user_id,)).fetchone()
    if user is None:
        conn.close()
        return jsonify({"error": "User not found"}), 404
    
    # Delete user
    conn.execute('DELETE FROM users WHERE id = ?', (user_id,))
    conn.commit()
    conn.close()
    
    return jsonify({"message": "User deleted successfully"}), 200


if __name__ == '__main__':
    init_db()
    app.run(debug=True, port=5000)


# KEY LEARNING POINTS:
# 1. SQLite integration: sqlite3.connect()
# 2. Row factory for dict-like results
# 3. Parameterized queries to prevent SQL injection: execute(query, (params,))
# 4. CREATE TABLE IF NOT EXISTS
# 5. AUTOINCREMENT for primary keys
# 6. Try-except for handling database errors (IntegrityError for unique constraints)
# 7. cursor.lastrowid to get inserted ID
# 8. Email validation with regex
# 9. Always close database connections
# 10. Check existence before delete

# COMMON MISTAKES:
# 1. SQL injection vulnerability (not using parameterized queries)
# 2. Forgetting to commit changes
# 3. Not closing database connections
# 4. Not handling unique constraint violations
# 5. Not validating input data
# 6. Returning wrong status codes
# 7. Not converting Row objects to dicts for JSON serialization
