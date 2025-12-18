"""
🟢 LEVEL 1: Flask Basic API (15 minutes)

CHALLENGE: Create a simple Flask REST API for a TODO application

REQUIREMENTS:
1. Create a Flask app with in-memory storage (list of dicts)
2. Implement these endpoints:
   - GET /todos - Return all todos
   - GET /todos/<id> - Return specific todo
   - POST /todos - Create new todo (expects JSON: {"title": "...", "done": false})
   - PUT /todos/<id> - Update todo
   - DELETE /todos/<id> - Delete todo

3. Each todo should have: id, title, done (boolean)

EXAMPLE USAGE:
POST /todos with {"title": "Learn Flask", "done": false}
GET /todos -> [{"id": 1, "title": "Learn Flask", "done": false}]
PUT /todos/1 with {"done": true}
DELETE /todos/1

⏱️ START YOUR TIMER NOW!
"""

from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory storage
todos = []
next_id = 1

# TODO: Implement the endpoints below

@app.route('/todos', methods=['GET'])
def get_todos():
    """Get all todos"""
    pass  # TODO: Implement this


@app.route('/todos/<int:todo_id>', methods=['GET'])
def get_todo(todo_id):
    """Get a specific todo"""
    pass  # TODO: Implement this


@app.route('/todos', methods=['POST'])
def create_todo():
    """Create a new todo"""
    pass  # TODO: Implement this


@app.route('/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    """Update a todo"""
    pass  # TODO: Implement this


@app.route('/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    """Delete a todo"""
    pass  # TODO: Implement this


if __name__ == '__main__':
    app.run(debug=True, port=5000)


# TESTING COMMANDS (run these in another terminal):
"""
# Create a todo
curl -X POST http://localhost:5000/todos -H "Content-Type: application/json" -d '{"title": "Learn Flask", "done": false}'

# Get all todos
curl http://localhost:5000/todos

# Get specific todo
curl http://localhost:5000/todos/1

# Update todo
curl -X PUT http://localhost:5000/todos/1 -H "Content-Type: application/json" -d '{"done": true}'

# Delete todo
curl -X DELETE http://localhost:5000/todos/1
"""
