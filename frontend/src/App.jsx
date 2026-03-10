import { useState, useEffect } from 'react'
import './App.css'
import Header from './components/Header'
import Board from './components/Board'
import TaskForm from './components/TaskForm'

const API_BASE = '/tasks'

function App() {
  const [tasks, setTasks] = useState({ todo: [], in_progress: [], done: [] })
  const [stats, setStats] = useState({ total: 0, todo: 0, in_progress: 0, done: 0 })
  const [isModalOpen, setIsModalOpen] = useState(false)
  const [editingTask, setEditingTask] = useState(null)
  const [loading, setLoading] = useState(true)

  // Fetch tasks on mount
  useEffect(() => {
    fetchTasks()
  }, [])

  // Calculate statistics whenever tasks change
  useEffect(() => {
    const newStats = {
      todo: tasks.todo.length,
      in_progress: tasks.in_progress.length,
      done: tasks.done.length,
      total: tasks.todo.length + tasks.in_progress.length + tasks.done.length
    }
    setStats(newStats)
  }, [tasks])

  const fetchTasks = async () => {
    try {
      const response = await fetch(API_BASE)
      const data = await response.json()
      
      // Organize tasks by column
      const organized = {
        todo: data.tasks.filter(t => t.column === 'todo'),
        in_progress: data.tasks.filter(t => t.column === 'in_progress'),
        done: data.tasks.filter(t => t.column === 'done')
      }
      
      setTasks(organized)
    } catch (error) {
      console.error('Error fetching tasks:', error)
      alert('Failed to fetch tasks. Make sure the backend is running.')
    } finally {
      setLoading(false)
    }
  }

  const handleAddTask = () => {
    setEditingTask(null)
    setIsModalOpen(true)
  }

  const handleEditTask = (task) => {
    setEditingTask(task)
    setIsModalOpen(true)
  }

  const handleSaveTask = async (taskData) => {
    try {
      if (editingTask) {
        // Update existing task
        const response = await fetch(`${API_BASE}/${editingTask.id}`, {
          method: 'PATCH',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(taskData)
        })
        
        if (!response.ok) throw new Error('Failed to update task')
      } else {
        // Create new task
        const response = await fetch(API_BASE, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(taskData)
        })
        
        if (!response.ok) throw new Error('Failed to create task')
      }
      
      // Refresh tasks
      await fetchTasks()
      setIsModalOpen(false)
      setEditingTask(null)
    } catch (error) {
      console.error('Error saving task:', error)
      alert('Failed to save task')
    }
  }

  const handleMoveTask = async (taskId, newColumn) => {
    try {
      const response = await fetch(`${API_BASE}/${taskId}/move`, {
        method: 'PATCH',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ column: newColumn })
      })
      
      if (!response.ok) throw new Error('Failed to move task')
      
      // Refresh tasks
      await fetchTasks()
    } catch (error) {
      console.error('Error moving task:', error)
      alert('Failed to move task')
    }
  }

  const handleDeleteTask = async (taskId) => {
    if (!confirm('Are you sure you want to delete this task?')) {
      return
    }
    
    try {
      const response = await fetch(`${API_BASE}/${taskId}`, {
        method: 'DELETE'
      })
      
      if (!response.ok) throw new Error('Failed to delete task')
      
      // Refresh tasks
      await fetchTasks()
    } catch (error) {
      console.error('Error deleting task:', error)
      alert('Failed to delete task')
    }
  }

  if (loading) {
    return <div className="loading">Loading...</div>
  }

  return (
    <div className="app">
      <Header stats={stats} />
      <Board 
        tasks={tasks}
        onAddTask={handleAddTask}
        onEditTask={handleEditTask}
        onMoveTask={handleMoveTask}
        onDeleteTask={handleDeleteTask}
      />
      {isModalOpen && (
        <TaskForm
          task={editingTask}
          onSave={handleSaveTask}
          onCancel={() => {
            setIsModalOpen(false)
            setEditingTask(null)
          }}
        />
      )}
    </div>
  )
}

export default App
