// ═══════════════════════════════════════════════════════════
// CONFIGURATION
// ═══════════════════════════════════════════════════════════

const API_URL = 'http://127.0.0.1:8000';

// Current filter state
let currentFilter = 'all';

// ═══════════════════════════════════════════════════════════
// INITIALIZATION
// ═══════════════════════════════════════════════════════════

// Load todos when page loads
document.addEventListener('DOMContentLoaded', () => {
    loadTodos();

    // Add Enter key support for todo input
    document.getElementById('todoInput').addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            addTodo();
        }
    });
});

// ═══════════════════════════════════════════════════════════
// FETCH ALL TODOS
// ═══════════════════════════════════════════════════════════

async function loadTodos() {
    showLoading(true);

    try {
        const response = await fetch(`${API_URL}/todos`);
        const data = await response.json();

        if (data.success) {
            displayTodos(data.todos);
            updateCounts(data.todos);
        } else {
            showError('Failed to load todos');
        }
    } catch (error) {
        console.error('Error loading todos:', error);
        showError('Could not connect to server. Make sure Flask API is running on port 8000.');
    } finally {
        showLoading(false);
    }
}

// ═══════════════════════════════════════════════════════════
// ADD NEW TODO
// ═══════════════════════════════════════════════════════════

async function addTodo() {
    const input = document.getElementById('todoInput');
    const title = input.value.trim();

    if (!title) {
        alert('Please enter a task!');
        return;
    }

    try {
        const response = await fetch(`${API_URL}/todos`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                title: title,
                completed: false
            })
        });

        const data = await response.json();

        if (data.success) {
            input.value = ''; // Clear input
            loadTodos(); // Reload todos
        } else {
            showError('Failed to add todo');
        }
    } catch (error) {
        console.error('Error adding todo:', error);
        showError('Could not add todo. Check your connection.');
    }
}

// ═══════════════════════════════════════════════════════════
// UPDATE TODO (TOGGLE COMPLETED)
// ═══════════════════════════════════════════════════════════

async function toggleTodo(id, currentStatus) {
    try {
        const response = await fetch(`${API_URL}/todos/${id}`, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                completed: !currentStatus
            })
        });

        const data = await response.json();

        if (data.success) {
            loadTodos(); // Reload todos
        } else {
            showError('Failed to update todo');
        }
    } catch (error) {
        console.error('Error updating todo:', error);
        showError('Could not update todo. Check your connection.');
    }
}

// ═══════════════════════════════════════════════════════════
// DELETE TODO
// ═══════════════════════════════════════════════════════════

async function deleteTodo(id) {
    if (!confirm('Are you sure you want to delete this task?')) {
        return;
    }

    try {
        const response = await fetch(`${API_URL}/todos/${id}`, {
            method: 'DELETE'
        });

        const data = await response.json();

        if (data.success) {
            loadTodos(); // Reload todos
        } else {
            showError('Failed to delete todo');
        }
    } catch (error) {
        console.error('Error deleting todo:', error);
        showError('Could not delete todo. Check your connection.');
    }
}

// ═══════════════════════════════════════════════════════════
// DISPLAY TODOS
// ═══════════════════════════════════════════════════════════

function displayTodos(todos) {
    const todoList = document.getElementById('todoList');
    const emptyState = document.getElementById('emptyState');

    // Filter todos based on current filter
    let filteredTodos = todos;
    if (currentFilter === 'completed') {
        filteredTodos = todos.filter(todo => todo.completed === 1 || todo.completed === true);
    } else if (currentFilter === 'pending') {
        filteredTodos = todos.filter(todo => todo.completed === 0 || todo.completed === false);
    }

    // Clear list
    todoList.innerHTML = '';

    // Show empty state if no todos
    if (filteredTodos.length === 0) {
        emptyState.classList.add('show');
        return;
    } else {
        emptyState.classList.remove('show');
    }

    // Display each todo
    filteredTodos.forEach(todo => {
        const todoItem = createTodoElement(todo);
        todoList.appendChild(todoItem);
    });
}

// ═══════════════════════════════════════════════════════════
// CREATE TODO ELEMENT
// ═══════════════════════════════════════════════════════════

function createTodoElement(todo) {
    const div = document.createElement('div');
    div.className = `todo-item ${todo.completed ? 'completed' : ''}`;

    // Format date if available
    let dateStr = '';
    if (todo.created_at) {
        const date = new Date(todo.created_at);
        dateStr = date.toLocaleDateString('en-US', {
            month: 'short',
            day: 'numeric',
            year: 'numeric'
        });
    }

    div.innerHTML = `
        <input
            type="checkbox"
            class="todo-checkbox"
            ${todo.completed ? 'checked' : ''}
            onchange="toggleTodo(${todo.id}, ${todo.completed})"
        >
        <span class="todo-text">${escapeHtml(todo.title)}</span>
        <div class="todo-info">
            <span class="todo-id">#${todo.id}</span>
            ${dateStr ? `<span class="todo-date">${dateStr}</span>` : ''}
        </div>
        <button class="btn btn-danger" onclick="deleteTodo(${todo.id})">
            Delete
        </button>
    `;

    return div;
}

// ═══════════════════════════════════════════════════════════
// FILTER TODOS
// ═══════════════════════════════════════════════════════════

function filterTodos(filter) {
    currentFilter = filter;

    // Update active filter button
    document.querySelectorAll('.filter-btn').forEach(btn => {
        btn.classList.remove('active');
    });
    document.getElementById(`filter-${filter}`).classList.add('active');

    // Reload todos with filter
    loadTodos();
}

// ═══════════════════════════════════════════════════════════
// UPDATE COUNTS
// ═══════════════════════════════════════════════════════════

function updateCounts(todos) {
    const total = todos.length;
    const completed = todos.filter(todo => todo.completed === 1 || todo.completed === true).length;
    const pending = total - completed;

    document.getElementById('count-all').textContent = total;
    document.getElementById('count-completed').textContent = completed;
    document.getElementById('count-pending').textContent = pending;
}

// ═══════════════════════════════════════════════════════════
// LOADING STATE
// ═══════════════════════════════════════════════════════════

function showLoading(show) {
    const loadingState = document.getElementById('loadingState');
    const todoList = document.getElementById('todoList');
    const emptyState = document.getElementById('emptyState');

    if (show) {
        loadingState.classList.add('show');
        todoList.style.display = 'none';
        emptyState.classList.remove('show');
    } else {
        loadingState.classList.remove('show');
        todoList.style.display = 'flex';
    }
}

// ═══════════════════════════════════════════════════════════
// ERROR HANDLING
// ═══════════════════════════════════════════════════════════

function showError(message) {
    alert(message);
}

// ═══════════════════════════════════════════════════════════
// UTILITY FUNCTIONS
// ═══════════════════════════════════════════════════════════

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}
