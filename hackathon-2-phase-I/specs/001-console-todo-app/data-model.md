# Data Model: Console Todo Application

## Task Entity

### Properties
- **id**: Integer (auto-incrementing unique identifier)
- **description**: String (the task description, non-empty)
- **completed**: Boolean (whether the task is completed, default: false)
- **created_at**: DateTime (timestamp when task was created, auto-generated)

### Validations
- Description must not be empty or consist only of whitespace
- ID must be unique within the application session
- ID must be a positive integer

### State Transitions
- New task: `completed = false` by default
- When marked complete: `completed = true`
- When marked incomplete: `completed = false`

## In-Memory Storage Structure

### Task Collection
- **Data Structure**: Dictionary with integer keys (task IDs) and Task objects as values
- **Access Pattern**: O(1) lookup by ID
- **Iteration**: Sequential access for viewing all tasks

### ID Generation
- **Strategy**: Auto-incrementing integer starting from 1
- **Collision Handling**: Check for existence before assignment
- **Sequence Continuity**: Maintain sequence even if tasks are deleted