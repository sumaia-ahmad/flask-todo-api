# Todo Manager - Full-stack Web Application

A professional, full-stack todo management application built with Flask (Python) backend and vanilla JavaScript frontend. Features a modern UI with real-time updates, data persistence using SQLite, and full CRUD operations.

## Features

### Backend (Flask REST API)
- **RESTful API** with 8 endpoints
- **SQLite Database** for persistent data storage
- **CRUD Operations**: Create, Read, Update, Delete todos
- **CORS enabled** for frontend integration
- **Automatic timestamps** for each todo
- **Data validation** and error handling

### Frontend (HTML/CSS/JavaScript)
- **Modern, responsive UI** with gradient design
- **Real-time updates** without page refresh
- **Filter system**: View All, Pending, or Completed tasks
- **Task counters** for each category
- **Professional styling** with smooth animations
- **Mobile-friendly** responsive design
- **Loading states** and empty state messages

## Technology Stack

- **Backend**: Python 3, Flask, SQLite3
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Database**: SQLite
- **API**: RESTful architecture

## Project Structure

```
flask-todo-api/
├── todo_api_db.py      # Main Flask application with database
├── index.html          # Frontend interface
├── script.js           # JavaScript for API integration
├── style.css           # Professional styling
├── todos.db            # SQLite database (auto-created)
└── README.md           # This file
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/sumaia-ahmad/flask-todo-api.git
cd flask-todo-api
```

2. Install dependencies:
```bash
pip3 install flask flask-cors
```

3. Run the Flask API:
```bash
python3 todo_api_db.py
```

The API will start on `http://127.0.0.1:8000`

4. Open the frontend:
- Simply open `index.html` in your web browser
- Or use Live Server in VS Code

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | API documentation |
| GET | `/todos` | Get all todos |
| GET | `/todos/<id>` | Get specific todo by ID |
| POST | `/todos` | Create new todo |
| PUT | `/todos/<id>` | Update todo |
| DELETE | `/todos/<id>` | Delete todo |
| GET | `/todos/completed` | Get completed todos only |
| GET | `/todos/pending` | Get pending todos only |

## API Usage Examples

### Get all todos
```bash
curl http://127.0.0.1:8000/todos
```

### Create a new todo
```bash
curl -X POST http://127.0.0.1:8000/todos \
  -H "Content-Type: application/json" \
  -d '{"title": "Learn Flask", "completed": false}'
```

### Update a todo
```bash
curl -X PUT http://127.0.0.1:8000/todos/1 \
  -H "Content-Type: application/json" \
  -d '{"completed": true}'
```

### Delete a todo
```bash
curl -X DELETE http://127.0.0.1:8000/todos/1
```

## Database Schema

```sql
CREATE TABLE todos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    completed BOOLEAN DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## Features Demonstration

1. **Add Tasks**: Type in the input field and click "Add Task" or press Enter
2. **Mark Complete**: Check the checkbox to mark tasks as completed
3. **Filter Tasks**: Use filter buttons to view All, Pending, or Completed tasks
4. **Delete Tasks**: Click the "Delete" button to remove tasks
5. **Persistent Data**: All tasks are saved to SQLite database and survive server restart

## Configuration

- **Port**: Default is 8000 (can be changed in `todo_api_db.py`)
- **Database**: `todos.db` (auto-created on first run)
- **Debug Mode**: Enabled by default (disable for production)

## Key Concepts Demonstrated

- RESTful API design
- Database integration with SQLite
- CRUD operations
- Frontend-Backend integration
- Asynchronous JavaScript (async/await)
- Fetch API for HTTP requests
- DOM manipulation
- Event handling
- Responsive web design
- Error handling
- Data persistence

## Screenshots

### Main Interface
- Professional gradient header
- Clean, modern task list
- Real-time filtering system
- Smooth animations and hover effects

### Features
- Task counters for All, Pending, and Completed
- Checkbox to mark tasks complete
- Delete button for each task
- Task IDs and timestamps
- Empty state messages
- Loading indicators

## Development Notes

- Uses `JSON_AS_ASCII = False` for Unicode support
- CORS enabled for cross-origin requests
- Sample data automatically added on first run
- Timestamps in ISO format
- Row factory for dictionary-style database results

## Future Enhancements

- User authentication
- Task categories/tags
- Due dates and reminders
- Priority levels
- Search functionality
- Bulk operations
- Export/Import data

## Author

**Sumaia Ahmad**
- Software Engineering Graduate
- Backend Developer | Full-stack Developer
- GitHub: [@sumaia-ahmad](https://github.com/sumaia-ahmad)

## License

MIT License - Feel free to use this project for learning and portfolio purposes.

## Acknowledgments

Built as part of learning Flask and full-stack web development. This project demonstrates practical skills in:
- Python backend development
- REST API design
- Database management
- Frontend integration
- Modern web development practices

---

**Note**: This is a learning project showcasing full-stack development skills for portfolio and job applications.
