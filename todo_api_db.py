# Import libraries
from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
from datetime import datetime

# Create Flask app
app = Flask(__name__)

# Enable CORS to allow frontend to communicate with API
CORS(app)

# Configure to display non-ASCII characters properly
app.config['JSON_AS_ASCII'] = False

# Database file path
DATABASE = 'todos.db'


# ═══════════════════════════════════════════════════════════
# Database Helper Functions
# ═══════════════════════════════════════════════════════════

def get_db_connection():
    """Create a database connection"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row  # Return rows as dictionaries
    return conn


def init_db():
    """Initialize the database with todos table"""
    conn = get_db_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS todos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            completed BOOLEAN DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    # Add sample data if table is empty
    count = conn.execute('SELECT COUNT(*) FROM todos').fetchone()[0]
    if count == 0:
        sample_todos = [
            ('Learn Flask', 1),
            ('Build Todo API', 0),
            ('Upload project to GitHub', 0)
        ]
        conn.executemany(
            'INSERT INTO todos (title, completed) VALUES (?, ?)',
            sample_todos
        )

    conn.commit()
    conn.close()


# Initialize database when app starts
init_db()


# ═══════════════════════════════════════════════════════════
# 1️⃣ GET /todos - Get all todos
# ═══════════════════════════════════════════════════════════
@app.route('/todos', methods=['GET'])
def get_all_todos():
    """Get all todos from database"""
    conn = get_db_connection()
    todos = conn.execute('SELECT * FROM todos ORDER BY id').fetchall()
    conn.close()

    # Convert to list of dictionaries
    todos_list = [dict(row) for row in todos]

    return jsonify({
        "success": True,
        "count": len(todos_list),
        "todos": todos_list
    })


# ═══════════════════════════════════════════════════════════
# 2️⃣ GET /todos/<id> - Get a specific todo
# ═══════════════════════════════════════════════════════════
@app.route('/todos/<int:todo_id>', methods=['GET'])
def get_todo(todo_id):
    """Get a specific todo by ID from database"""
    conn = get_db_connection()
    todo = conn.execute('SELECT * FROM todos WHERE id = ?', (todo_id,)).fetchone()
    conn.close()

    if todo:
        return jsonify({
            "success": True,
            "todo": dict(todo)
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
    """Create a new todo in database"""
    # Get data from request
    data = request.get_json()

    # Validate that title exists
    if not data or 'title' not in data:
        return jsonify({
            "success": False,
            "message": "Title is required"
        }), 400

    title = data['title']
    completed = data.get('completed', False)

    # Insert into database
    conn = get_db_connection()
    cursor = conn.execute(
        'INSERT INTO todos (title, completed) VALUES (?, ?)',
        (title, completed)
    )
    todo_id = cursor.lastrowid
    conn.commit()

    # Get the newly created todo
    new_todo = conn.execute('SELECT * FROM todos WHERE id = ?', (todo_id,)).fetchone()
    conn.close()

    return jsonify({
        "success": True,
        "message": "Todo created successfully",
        "todo": dict(new_todo)
    }), 201


# ═══════════════════════════════════════════════════════════
# 4️⃣ PUT /todos/<id> - Update a todo
# ═══════════════════════════════════════════════════════════
@app.route('/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    """Update an existing todo in database"""
    # Check if todo exists
    conn = get_db_connection()
    todo = conn.execute('SELECT * FROM todos WHERE id = ?', (todo_id,)).fetchone()

    if not todo:
        conn.close()
        return jsonify({
            "success": False,
            "message": f"Todo with id {todo_id} not found"
        }), 404

    # Get new data
    data = request.get_json()

    # Build update query dynamically
    updates = []
    params = []

    if 'title' in data:
        updates.append('title = ?')
        params.append(data['title'])

    if 'completed' in data:
        updates.append('completed = ?')
        params.append(data['completed'])

    if updates:
        params.append(todo_id)
        query = f"UPDATE todos SET {', '.join(updates)} WHERE id = ?"
        conn.execute(query, params)
        conn.commit()

    # Get updated todo
    updated_todo = conn.execute('SELECT * FROM todos WHERE id = ?', (todo_id,)).fetchone()
    conn.close()

    return jsonify({
        "success": True,
        "message": "Todo updated successfully",
        "todo": dict(updated_todo)
    })


# ═══════════════════════════════════════════════════════════
# 5️⃣ DELETE /todos/<id> - Delete a todo
# ═══════════════════════════════════════════════════════════
@app.route('/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    """Delete a todo from database"""
    conn = get_db_connection()

    # Check if todo exists
    todo = conn.execute('SELECT * FROM todos WHERE id = ?', (todo_id,)).fetchone()

    if not todo:
        conn.close()
        return jsonify({
            "success": False,
            "message": f"Todo with id {todo_id} not found"
        }), 404

    # Delete the todo
    conn.execute('DELETE FROM todos WHERE id = ?', (todo_id,))
    conn.commit()
    conn.close()

    return jsonify({
        "success": True,
        "message": "Todo deleted successfully",
        "deleted_todo": dict(todo)
    })


# ═══════════════════════════════════════════════════════════
# 6️⃣ GET /todos/completed - Get completed todos only
# ═══════════════════════════════════════════════════════════
@app.route('/todos/completed', methods=['GET'])
def get_completed_todos():
    """Get completed todos from database"""
    conn = get_db_connection()
    todos = conn.execute('SELECT * FROM todos WHERE completed = 1 ORDER BY id').fetchall()
    conn.close()

    todos_list = [dict(row) for row in todos]

    return jsonify({
        "success": True,
        "count": len(todos_list),
        "todos": todos_list
    })


# ═══════════════════════════════════════════════════════════
# 7️⃣ GET /todos/pending - Get pending todos only
# ═══════════════════════════════════════════════════════════
@app.route('/todos/pending', methods=['GET'])
def get_pending_todos():
    """Get pending todos from database"""
    conn = get_db_connection()
    todos = conn.execute('SELECT * FROM todos WHERE completed = 0 ORDER BY id').fetchall()
    conn.close()

    todos_list = [dict(row) for row in todos]

    return jsonify({
        "success": True,
        "count": len(todos_list),
        "todos": todos_list
    })


# ═══════════════════════════════════════════════════════════
# 8️⃣ GET / - Home page (API Documentation)
# ═══════════════════════════════════════════════════════════
@app.route('/')
def home():
    """API homepage with documentation"""
    return jsonify({
        "message": "Welcome to Todo API with Database",
        "version": "2.0",
        "database": "SQLite",
        "endpoints": {
            "GET /todos": "Get all todos",
            "GET /todos/<id>": "Get a specific todo",
            "POST /todos": "Create a new todo",
            "PUT /todos/<id>": "Update a todo",
            "DELETE /todos/<id>": "Delete a todo",
            "GET /todos/completed": "Get completed todos",
            "GET /todos/pending": "Get pending todos"
        },
        "features": {
            "Data Persistence": "All data saved to SQLite database",
            "Auto-increment IDs": "IDs generated automatically",
            "Timestamps": "Creation time tracked for each todo"
        },
        "example": {
            "Create todo": "POST /todos with JSON: {\"title\": \"My task\"}",
            "Update todo": "PUT /todos/1 with JSON: {\"completed\": true}"
        }
    })


# Run the app
if __name__ == '__main__':
    app.run(debug=True, port=8000)
