import React from 'react'

function TaskCard({ task, onEdit, onMove, onDelete }) {
  const truncateText = (text, maxLength = 50) => {
    if (!text) return ''
    if (text.length <= maxLength) return text
    return text.substring(0, maxLength - 3) + '...'
  }

  const getNextColumn = () => {
    if (task.column === 'todo') return 'in_progress'
    if (task.column === 'in_progress') return 'done'
    return null
  }

  const getPreviousColumn = () => {
    if (task.column === 'done') return 'in_progress'
    if (task.column === 'in_progress') return 'todo'
    return null
  }

  const handleMoveNext = () => {
    const nextColumn = getNextColumn()
    if (nextColumn) {
      onMove(task.id, nextColumn)
    }
  }

  const handleMovePrevious = () => {
    const prevColumn = getPreviousColumn()
    if (prevColumn) {
      onMove(task.id, prevColumn)
    }
  }

  return (
    <div className="task-card" onClick={() => onEdit(task)}>
      <div className="task-content">
        <h3 className="task-title">{task.title}</h3>
        {task.description && (
          <p className="task-description">{truncateText(task.description)}</p>
        )}
      </div>
      
      <div className="task-actions" onClick={(e) => e.stopPropagation()}>
        <div className="move-buttons">
          {getPreviousColumn() && (
            <button 
              className="btn-icon" 
              onClick={handleMovePrevious}
              title="Move left"
            >
              ←
            </button>
          )}
          {getNextColumn() && (
            <button 
              className="btn-icon" 
              onClick={handleMoveNext}
              title="Move right"
            >
              →
            </button>
          )}
        </div>
        <button 
          className="btn-delete" 
          onClick={(e) => {
            e.stopPropagation()
            onDelete(task.id)
          }}
          title="Delete task"
        >
          🗑️
        </button>
      </div>
    </div>
  )
}

export default TaskCard
