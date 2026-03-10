import React from 'react'
import TaskCard from './TaskCard'

function Column({ columnId, title, tasks, showAddButton, onAddTask, onEditTask, onMoveTask, onDeleteTask }) {
  const getColumnClass = () => {
    return `column column-${columnId}`
  }

  return (
    <div className={getColumnClass()}>
      <div className="column-header">
        <h2>{title}</h2>
        <span className="task-count">{tasks.length}</span>
      </div>
      
      {showAddButton && (
        <button className="add-task-btn" onClick={onAddTask}>
          + Add Task
        </button>
      )}
      
      <div className="task-list">
        {tasks.length === 0 ? (
          <div className="empty-message">No tasks yet</div>
        ) : (
          tasks.map(task => (
            <TaskCard
              key={task.id}
              task={task}
              onEdit={onEditTask}
              onMove={onMoveTask}
              onDelete={onDeleteTask}
            />
          ))
        )}
      </div>
    </div>
  )
}

export default Column
