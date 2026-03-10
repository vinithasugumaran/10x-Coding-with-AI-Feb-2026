import React from 'react'
import Column from './Column'

const COLUMNS = [
  { id: 'todo', title: 'To Do', showAddButton: true },
  { id: 'in_progress', title: 'In Progress', showAddButton: false },
  { id: 'done', title: 'Done', showAddButton: false }
]

function Board({ tasks, onAddTask, onEditTask, onMoveTask, onDeleteTask }) {
  return (
    <div className="board">
      {COLUMNS.map(column => (
        <Column
          key={column.id}
          columnId={column.id}
          title={column.title}
          tasks={tasks[column.id]}
          showAddButton={column.showAddButton}
          onAddTask={onAddTask}
          onEditTask={onEditTask}
          onMoveTask={onMoveTask}
          onDeleteTask={onDeleteTask}
        />
      ))}
    </div>
  )
}

export default Board
