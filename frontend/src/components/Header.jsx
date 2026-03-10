import React from 'react'

function Header({ stats }) {
  return (
    <header className="header">
      <h1>Task Board</h1>
      <div className="stats">
        <div className="stat">
          <span className="stat-label">Total:</span>
          <span className="stat-value">{stats.total}</span>
        </div>
        <div className="stat">
          <span className="stat-label">To Do:</span>
          <span className="stat-value">{stats.todo}</span>
        </div>
        <div className="stat">
          <span className="stat-label">In Progress:</span>
          <span className="stat-value">{stats.in_progress}</span>
        </div>
        <div className="stat">
          <span className="stat-label">Done:</span>
          <span className="stat-value">{stats.done}</span>
        </div>
      </div>
    </header>
  )
}

export default Header
