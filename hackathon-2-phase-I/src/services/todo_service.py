from typing import Dict, List, Optional
from src.models.task import Task


class TodoService:
    """
    Service class to handle CRUD operations for tasks.
    Uses in-memory storage with dictionary structure.
    """
    
    def __init__(self):
        """Initialize the service with an empty task collection."""
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1
    
    def add_task(self, description: str) -> Task:
        """
        Add a new task to the collection.
        
        Args:
            description: The task description
            
        Returns:
            The newly created Task object
            
        Raises:
            ValueError: If description is invalid
        """
        if not description or description.strip() == "":
            raise ValueError("Task description must not be empty or consist only of whitespace")
        
        task_id = self._get_next_id()
        task = Task(id=task_id, description=description, completed=False)
        task.validate()
        
        self._tasks[task_id] = task
        return task
    
    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a task by its ID.
        
        Args:
            task_id: The ID of the task to retrieve
            
        Returns:
            The Task object if found, None otherwise
        """
        return self._tasks.get(task_id)
    
    def get_all_tasks(self) -> List[Task]:
        """
        Retrieve all tasks in the collection.
        
        Returns:
            A list of all Task objects, sorted by ID
        """
        return sorted(self._tasks.values(), key=lambda x: x.id)
    
    def update_task(self, task_id: int, new_description: str) -> Optional[Task]:
        """
        Update the description of an existing task.
        
        Args:
            task_id: The ID of the task to update
            new_description: The new description for the task
            
        Returns:
            The updated Task object if successful, None if task doesn't exist
            
        Raises:
            ValueError: If new description is invalid
        """
        if not new_description or new_description.strip() == "":
            raise ValueError("Task description must not be empty or consist only of whitespace")
        
        task = self._tasks.get(task_id)
        if task:
            task.description = new_description
            task.validate()
            return task
        return None
    
    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.
        
        Args:
            task_id: The ID of the task to delete
            
        Returns:
            True if the task was deleted, False if it didn't exist
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False
    
    def mark_task_complete(self, task_id: int) -> bool:
        """
        Mark a task as complete.
        
        Args:
            task_id: The ID of the task to mark complete
            
        Returns:
            True if the task was marked complete, False if it didn't exist
        """
        task = self._tasks.get(task_id)
        if task:
            task.mark_complete()
            return True
        return False
    
    def mark_task_incomplete(self, task_id: int) -> bool:
        """
        Mark a task as incomplete.
        
        Args:
            task_id: The ID of the task to mark incomplete
            
        Returns:
            True if the task was marked incomplete, False if it didn't exist
        """
        task = self._tasks.get(task_id)
        if task:
            task.mark_incomplete()
            return True
        return False
    
    def _get_next_id(self) -> int:
        """
        Get the next available ID for a task.
        Ensures uniqueness even if tasks are deleted.
        
        Returns:
            The next available ID
        """
        while self._next_id in self._tasks:
            self._next_id += 1
        
        current_id = self._next_id
        self._next_id += 1
        return current_id