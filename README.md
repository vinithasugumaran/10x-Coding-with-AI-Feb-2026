# Task Board Application

A simple Kanban-style task board built with FastAPI and React.

## Features

✅ Three-column board (To Do, In Progress, Done)  
✅ Create, edit, and delete tasks  
✅ Move tasks between columns  
✅ Real-time statistics  
✅ Clean, modern UI  
✅ In-memory storage (no database required)

## Technology Stack

**Backend:**
- Python 3.11+
- FastAPI
- Pydantic
- Uvicorn

**Frontend:**
- React 18
- Vite
- Vanilla CSS

## Project Overview

This project was built from specifications as a workshop project demonstrating AI-assisted development.

All requirements are in the `specs/` folder:
- `requirements.md` - High-level requirements
- `user-stories.md` - User stories with acceptance criteria
- `api-spec.md` - API endpoint specifications
- `frontend-spec.md` - UI/UX specifications

## Project Structure

```
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── api.py           # API endpoints
│   │   ├── models.py        # Pydantic models
│   │   ├── storage.py       # In-memory storage
│   │   └── utils.py         # Utility functions
│   ├── tests/
│   │   ├── __init__.py
│   │   └── test_api.py      # API tests
│   ├── main.py              # FastAPI app entry point
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── Board.jsx
│   │   │   ├── Column.jsx
│   │   │   ├── Header.jsx
│   │   │   ├── TaskCard.jsx
│   │   │   └── TaskForm.jsx
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── index.css
│   │   └── main.jsx
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
│
└── specs/                   # Requirements & specifications
```

## Getting Started

### Prerequisites

- Python 3.11 or higher
- Node.js 18 or higher
- npm or yarn

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the backend server:
```bash
python main.py
```

The API will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Run the development server:
```bash
npm run dev
```

The application will be available at `http://localhost:5173`

## Running Tests

### Backend Tests

```bash
cd backend
pytest
```

To run tests with coverage:
```bash
pytest --cov=app tests/
```

## API Documentation

Once the backend is running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### Key Endpoints

- `GET /tasks` - List all tasks
- `POST /tasks` - Create a new task
- `GET /tasks/{task_id}` - Get a specific task
- `PATCH /tasks/{task_id}` - Update a task
- `PATCH /tasks/{task_id}/move` - Move a task to another column
- `DELETE /tasks/{task_id}` - Delete a task

## Usage Guide

### Creating a Task
1. Click the "+ Add Task" button in the "To Do" column
2. Enter a title (required) and description (optional)
3. Click "Create Task"

### Moving a Task
- Click the arrow buttons (← →) on a task card to move it between columns
- Tasks move sequentially: To Do → In Progress → Done

### Editing a Task
1. Click on any task card
2. Modify the title and/or description
3. Click "Save Changes"

### Deleting a Task
1. Click the 🗑️ icon on a task card
2. Confirm the deletion

## Development

### Backend Development

The backend uses:
- **FastAPI** for the REST API
- **Pydantic** for data validation
- **In-memory storage** (data is lost on restart)

Key files:
- `/backend/app/models.py` - Data models and validation
- `/backend/app/storage.py` - In-memory storage implementation
- `/backend/app/api.py` - API endpoint handlers

### Frontend Development

The frontend uses:
- **React** with functional components and hooks
- **Vite** for fast development and building
- **Vanilla CSS** for styling (no external CSS frameworks)

Key components:
- `App.jsx` - Main app component with state management
- `Board.jsx` - Board layout container
- `Column.jsx` - Individual column component
- `TaskCard.jsx` - Task card component with actions
- `TaskForm.jsx` - Modal form for creating/editing tasks

## Workshop Flow

This project was designed for a workshop with three blocks:

1. **Block 1**: Set up project structure using specifications
2. **Block 2**: Build backend with TDD (Test-Driven Development)
3. **Block 3**: Generate React frontend with AI assistance

## Limitations

- **No persistence**: All data is stored in memory and is lost when the server restarts
- **No authentication**: Anyone can view and modify tasks
- **Single board**: Only one board is supported
- **Fixed columns**: The three columns cannot be customized

## Future Enhancements

- Add database persistence (PostgreSQL, MongoDB, etc.)
- User authentication and authorization
- Multiple boards support
- Drag-and-drop functionality
- Task priorities and labels
- Due dates and reminders
- Task assignments
- Search and filter functionality

## License

MIT License - feel free to use this project for learning and development purposes.

## Contributing

This is a workshop/learning project. Feel free to fork and experiment with it!

---

Built with ❤️ using FastAPI and React


## Workshop Flow

1. **Block 1:** Set up project structure using specs
2. **Block 2:** Build backend with TDD
3. **Block 3:** Generate React frontend with AI

Let's build! 🚀

