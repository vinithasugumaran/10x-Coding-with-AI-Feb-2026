import pytest
from fastapi.testclient import TestClient
from backend.main import app
from backend.app.storage import storage

client = TestClient(app)


@pytest.fixture(autouse=True)
def clear_storage():
    """Clear storage before each test"""
    storage.clear()
    yield
    storage.clear()


class TestGetTasks:
    """Tests for GET /tasks endpoint"""
    
    def test_get_tasks_empty(self):
        """Test getting tasks when none exist"""
        response = client.get("/tasks")
        assert response.status_code == 200
        data = response.json()
        assert data["tasks"] == []
        assert data["total"] == 0
    
    def test_get_tasks_with_data(self):
        """Test getting tasks when some exist"""
        # Create a task first
        client.post("/tasks", json={"title": "Test Task", "description": "Test description"})
        
        response = client.get("/tasks")
        assert response.status_code == 200
        data = response.json()
        assert len(data["tasks"]) == 1
        assert data["total"] == 1
        assert data["tasks"][0]["title"] == "Test Task"


class TestGetTask:
    """Tests for GET /tasks/{task_id} endpoint"""
    
    def test_get_task_not_found(self):
        """Test getting a non-existent task"""
        response = client.get("/tasks/nonexistent")
        assert response.status_code == 404
        assert "not found" in response.json()["detail"].lower()
    
    def test_get_task_success(self):
        """Test getting an existing task"""
        # Create a task
        create_response = client.post("/tasks", json={"title": "Test Task"})
        task_id = create_response.json()["id"]
        
        # Get the task
        response = client.get(f"/tasks/{task_id}")
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == task_id
        assert data["title"] == "Test Task"


class TestCreateTask:
    """Tests for POST /tasks endpoint"""
    
    def test_create_task_minimal(self):
        """Test creating a task with only title"""
        response = client.post("/tasks", json={"title": "New Task"})
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == "New Task"
        assert data["description"] is None
        assert data["column"] == "todo"
        assert "id" in data
        assert "created_at" in data
        assert "updated_at" in data
    
    def test_create_task_with_description(self):
        """Test creating a task with title and description"""
        response = client.post("/tasks", json={
            "title": "New Task",
            "description": "Task description"
        })
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == "New Task"
        assert data["description"] == "Task description"
    
    def test_create_task_empty_title(self):
        """Test creating a task with empty title"""
        response = client.post("/tasks", json={"title": ""})
        assert response.status_code == 400
    
    def test_create_task_no_title(self):
        """Test creating a task without title"""
        response = client.post("/tasks", json={})
        assert response.status_code == 422  # Validation error
    
    def test_create_task_title_too_long(self):
        """Test creating a task with title exceeding max length"""
        long_title = "x" * 101
        response = client.post("/tasks", json={"title": long_title})
        assert response.status_code == 422


class TestUpdateTask:
    """Tests for PATCH /tasks/{task_id} endpoint"""
    
    def test_update_task_not_found(self):
        """Test updating a non-existent task"""
        response = client.patch("/tasks/nonexistent", json={"title": "Updated"})
        assert response.status_code == 404
    
    def test_update_task_title(self):
        """Test updating task title"""
        # Create a task
        create_response = client.post("/tasks", json={"title": "Original"})
        task_id = create_response.json()["id"]
        
        # Update title
        response = client.patch(f"/tasks/{task_id}", json={"title": "Updated"})
        assert response.status_code == 200
        data = response.json()
        assert data["title"] == "Updated"
    
    def test_update_task_description(self):
        """Test updating task description"""
        # Create a task
        create_response = client.post("/tasks", json={"title": "Task"})
        task_id = create_response.json()["id"]
        
        # Update description
        response = client.patch(f"/tasks/{task_id}", json={"description": "New desc"})
        assert response.status_code == 200
        data = response.json()
        assert data["description"] == "New desc"
    
    def test_update_task_both_fields(self):
        """Test updating both title and description"""
        # Create a task
        create_response = client.post("/tasks", json={"title": "Task"})
        task_id = create_response.json()["id"]
        
        # Update both
        response = client.patch(f"/tasks/{task_id}", json={
            "title": "Updated Title",
            "description": "Updated Description"
        })
        assert response.status_code == 200
        data = response.json()
        assert data["title"] == "Updated Title"
        assert data["description"] == "Updated Description"


class TestMoveTask:
    """Tests for PATCH /tasks/{task_id}/move endpoint"""
    
    def test_move_task_not_found(self):
        """Test moving a non-existent task"""
        response = client.patch("/tasks/nonexistent/move", json={"column": "done"})
        assert response.status_code == 404
    
    def test_move_task_to_in_progress(self):
        """Test moving task to in_progress"""
        # Create a task
        create_response = client.post("/tasks", json={"title": "Task"})
        task_id = create_response.json()["id"]
        
        # Move to in_progress
        response = client.patch(f"/tasks/{task_id}/move", json={"column": "in_progress"})
        assert response.status_code == 200
        data = response.json()
        assert data["column"] == "in_progress"
    
    def test_move_task_to_done(self):
        """Test moving task to done"""
        # Create a task
        create_response = client.post("/tasks", json={"title": "Task"})
        task_id = create_response.json()["id"]
        
        # Move to done
        response = client.patch(f"/tasks/{task_id}/move", json={"column": "done"})
        assert response.status_code == 200
        data = response.json()
        assert data["column"] == "done"
    
    def test_move_task_invalid_column(self):
        """Test moving task to invalid column"""
        # Create a task
        create_response = client.post("/tasks", json={"title": "Task"})
        task_id = create_response.json()["id"]
        
        # Try to move to invalid column
        response = client.patch(f"/tasks/{task_id}/move", json={"column": "invalid"})
        assert response.status_code == 422  # Validation error


class TestDeleteTask:
    """Tests for DELETE /tasks/{task_id} endpoint"""
    
    def test_delete_task_not_found(self):
        """Test deleting a non-existent task"""
        response = client.delete("/tasks/nonexistent")
        assert response.status_code == 404
    
    def test_delete_task_success(self):
        """Test deleting an existing task"""
        # Create a task
        create_response = client.post("/tasks", json={"title": "Task"})
        task_id = create_response.json()["id"]
        
        # Delete it
        response = client.delete(f"/tasks/{task_id}")
        assert response.status_code == 200
        data = response.json()
        assert data["deleted"] is True
        
        # Verify it's gone
        get_response = client.get(f"/tasks/{task_id}")
        assert get_response.status_code == 404


class TestRootEndpoint:
    """Tests for GET / endpoint"""
    
    def test_root(self):
        """Test root endpoint"""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "version" in data
