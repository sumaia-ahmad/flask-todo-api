# Import libraries
from flask import Flask, request, jsonify

# Create Flask app
app = Flask(__name__)

# Configure to display non-ASCII characters properly
app.config['JSON_AS_ASCII'] = False

# Task list (temporary - replaces Database for now)
# In real projects we use a Database
todos = [
    {"id": 1, "title": "Learn Flask", "completed": True},
    {"id": 2, "title": "Build Todo API", "completed": False},
    {"id": 3, "title": "Upload project to GitHub", "completed": False}
]

# Counter for generating new IDs
next_id = 4


# ═══════════════════════════════════════════════════════════
# 1️⃣ GET /todos - Get all todos
# ═══════════════════════════════════════════════════════════
@app.route('/todos', methods=['GET'])
def get_all_todos():
    """Get all todos"""
    return jsonify({
        "success": True,
        "count": len(todos),
        "todos": todos
    })


# ═══════════════════════════════════════════════════════════
# 2️⃣ GET /todos/<id> - Get a specific todo
# ═══════════════════════════════════════════════════════════
@app.route('/todos/<int:todo_id>', methods=['GET'])
def get_todo(todo_id):
    """Get a specific todo by ID"""
    # Search for the todo
    todo = None
    for t in todos:
        if t["id"] == todo_id:
            todo = t
            break

    # If found
    if todo:
        return jsonify({
            "success": True,
            "todo": todo
        })
    else:
        return jsonify({
            "success": False,
            "message": f"Todo with id {todo_id} not found"
        }), 404


# ═══════════════════════════════════════════════════════════
# 3️⃣ POST /todos - Create a new todo
# ═══════════════════════════════════════════════════════════
@app.route('/todos', methods=['POST'])
def create_todo():
    """Create a new todo"""
    global next_id

    # Get data from request
    data = request.get_json()

    # Validate that title exists
    if not data or 'title' not in data:
        return jsonify({
            "success": False,
            "message": "Title is required"
        }), 400

    # Create new todo
    new_todo = {
        "id": next_id,
        "title": data['title'],
        "completed": data.get('completed', False)  # Default to False
    }

    # Add to list
    todos.append(new_todo)
    next_id += 1

    return jsonify({
        "success": True,
        "message": "Todo created successfully",
        "todo": new_todo
    }), 201


# ═══════════════════════════════════════════════════════════
# 4️⃣ PUT /todos/<id> - Update a todo
# ═══════════════════════════════════════════════════════════
@app.route('/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    """Update an existing todo"""
    # Search for the todo
    todo = None
    for t in todos:
        if t["id"] == todo_id:
            todo = t
            break

    if not todo:
        return jsonify({
            "success": False,
            "message": f"Todo with id {todo_id} not found"
        }), 404

    # Get new data
    data = request.get_json()

    # Update fields
    if 'title' in data:
        todo['title'] = data['title']
    if 'completed' in data:
        todo['completed'] = data['completed']

    return jsonify({
        "success": True,
        "message": "Todo updated successfully",
        "todo": todo
    })


# ═══════════════════════════════════════════════════════════
# 5️⃣ DELETE /todos/<id> - Delete a todo
# ═══════════════════════════════════════════════════════════
@app.route('/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    """Delete a todo"""
    global todos

    # Search for the todo
    todo = None
    for t in todos:
        if t["id"] == todo_id:
            todo = t
            break

    if not todo:
        return jsonify({
            "success": False,
            "message": f"Todo with id {todo_id} not found"
        }), 404

    # Delete the todo
    todos.remove(todo)

    return jsonify({
        "success": True,
        "message": "Todo deleted successfully",
        "deleted_todo": todo
    })


# ═══════════════════════════════════════════════════════════
# 6️⃣ GET /todos/completed - Get completed todos only
# ═══════════════════════════════════════════════════════════
@app.route('/todos/completed', methods=['GET'])
def get_completed_todos():
    """Get completed todos"""
    completed = [t for t in todos if t['completed']]
    return jsonify({
        "success": True,
        "count": len(completed),
        "todos": completed
    })


# ═══════════════════════════════════════════════════════════
# 7️⃣ GET /todos/pending - Get pending todos only
# ═══════════════════════════════════════════════════════════
@app.route('/todos/pending', methods=['GET'])
def get_pending_todos():
    """Get pending todos"""
    pending = [t for t in todos if not t['completed']]
    return jsonify({
        "success": True,
        "count": len(pending),
        "todos": pending
    })


# ═══════════════════════════════════════════════════════════
# 8️⃣ GET / - Home page (API Documentation)
# ═══════════════════════════════════════════════════════════
@app.route('/')
def home():
    """API homepage with documentation"""
    return jsonify({
        "message": "Welcome to Todo API! 🎉",
        "endpoints": {
            "GET /todos": "Get all todos",
            "GET /todos/<id>": "Get a specific todo",
            "POST /todos": "Create a new todo",
            "PUT /todos/<id>": "Update a todo",
            "DELETE /todos/<id>": "Delete a todo",
            "GET /todos/completed": "Get completed todos",
            "GET /todos/pending": "Get pending todos"
        },
        "example": {
            "Create todo": "POST /todos with JSON: {\"title\": \"My task\"}",
            "Update todo": "PUT /todos/1 with JSON: {\"completed\": true}"
        }
    })


# Run the app
if __name__ == '__main__':
    app.run(debug=True, port=3000)
