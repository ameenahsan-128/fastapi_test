"""
SOLUTIONS: Flask Basic API
"""

from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory storage
todos = []
next_id = 1


@app.route('/todos', methods=['GET'])
def get_todos():
    """Get all todos"""
    return jsonify(todos), 200


@app.route('/todos/<int:todo_id>', methods=['GET'])
def get_todo(todo_id):
    """Get a specific todo"""
    todo = next((t for t in todos if t['id'] == todo_id), None)
    if todo is None:
        return jsonify({"error": "Todo not found"}), 404
    return jsonify(todo), 200


@app.route('/todos', methods=['POST'])
def create_todo():
    """Create a new todo"""
    global next_id
    
    # Validate request data
    if not request.json or 'title' not in request.json:
        return jsonify({"error": "Title is required"}), 400
    
    # Create new todo
    todo = {
        'id': next_id,
        'title': request.json['title'],
        'done': request.json.get('done', False)
    }
    todos.append(todo)
    next_id += 1
    
    return jsonify(todo), 201


@app.route('/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    """Update a todo"""
    todo = next((t for t in todos if t['id'] == todo_id), None)
    if todo is None:
        return jsonify({"error": "Todo not found"}), 404
    
    # Update fields
    if 'title' in request.json:
        todo['title'] = request.json['title']
    if 'done' in request.json:
        todo['done'] = request.json['done']
    
    return jsonify(todo), 200


@app.route('/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    """Delete a todo"""
    global todos
    todo = next((t for t in todos if t['id'] == todo_id), None)
    if todo is None:
        return jsonify({"error": "Todo not found"}), 404
    
    todos = [t for t in todos if t['id'] != todo_id]
    return jsonify({"message": "Todo deleted"}), 200


if __name__ == '__main__':
    app.run(debug=True, port=5000)


# KEY LEARNING POINTS:
# 1. Flask routing: @app.route(path, methods=[...])
# 2. request.json to get JSON data
# 3. jsonify() to return JSON responses
# 4. HTTP status codes: 200 (OK), 201 (Created), 404 (Not Found), 400 (Bad Request)
# 5. Path parameters: <int:todo_id>
# 6. Global variables for in-memory storage
# 7. List comprehension for filtering
# 8. next() with generator for finding items
# 9. Input validation is crucial
# 10. Always return appropriate status codes

# COMMON MISTAKES:
# 1. Forgetting to return jsonify()
# 2. Not checking if request.json exists
# 3. Wrong HTTP status codes
# 4. Not handling 404 cases
# 5. Forgetting 'global' keyword when modifying global variables
