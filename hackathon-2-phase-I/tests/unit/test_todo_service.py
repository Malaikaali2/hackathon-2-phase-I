import pytest
from src.services.todo_service import TodoService
from src.models.task import Task


class TestTodoServiceAddViewOperations:
    """Unit tests for TodoService add and view operations."""
    
    def test_add_task_success(self):
        """Test adding a task successfully."""
        service = TodoService()
        
        task = service.add_task("Test task description")
        
        assert task is not None
        assert task.id == 1
        assert task.description == "Test task description"
        assert task.completed is False
        assert len(service.get_all_tasks()) == 1
    
    def test_add_task_with_empty_description_raises_error(self):
        """Test that adding a task with empty description raises an error."""
        service = TodoService()
        
        with pytest.raises(ValueError, match="Task description must not be empty"):
            service.add_task("")
    
    def test_add_task_with_whitespace_only_description_raises_error(self):
        """Test that adding a task with whitespace-only description raises an error."""
        service = TodoService()
        
        with pytest.raises(ValueError, match="Task description must not be empty"):
            service.add_task("   \t\n  ")
    
    def test_get_task_by_id_exists(self):
        """Test retrieving an existing task by ID."""
        service = TodoService()
        added_task = service.add_task("Test task")
        task_id = added_task.id
        
        retrieved_task = service.get_task(task_id)
        
        assert retrieved_task is not None
        assert retrieved_task.id == task_id
        assert retrieved_task.description == "Test task"
    
    def test_get_task_by_id_not_exists(self):
        """Test retrieving a non-existing task by ID."""
        service = TodoService()
        
        retrieved_task = service.get_task(999)
        
        assert retrieved_task is None
    
    def test_get_all_tasks_empty(self):
        """Test getting all tasks when none exist."""
        service = TodoService()
        
        all_tasks = service.get_all_tasks()
        
        assert len(all_tasks) == 0
    
    def test_get_all_tasks_multiple(self):
        """Test getting all tasks when multiple exist."""
        service = TodoService()
        task1 = service.add_task("First task")
        task2 = service.add_task("Second task")
        task3 = service.add_task("Third task")
        
        all_tasks = service.get_all_tasks()
        
        assert len(all_tasks) == 3
        # Verify they are sorted by ID
        assert all_tasks[0].id == min(task1.id, task2.id, task3.id)
        assert all_tasks[-1].id == max(task1.id, task2.id, task3.id)
    
    def test_add_multiple_tasks_incrementing_ids(self):
        """Test that adding multiple tasks results in incrementing IDs."""
        service = TodoService()
        
        task1 = service.add_task("First task")
        task2 = service.add_task("Second task")
        task3 = service.add_task("Third task")
        
        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3


class TestTodoServiceUpdateDeleteOperations:
    """Unit tests for TodoService update and delete operations."""
    
    def test_update_task_success(self):
        """Test updating a task successfully."""
        service = TodoService()
        original_task = service.add_task("Original task description")
        task_id = original_task.id
        
        updated_task = service.update_task(task_id, "Updated task description")
        
        assert updated_task is not None
        assert updated_task.id == task_id
        assert updated_task.description == "Updated task description"
        # Ensure other properties remain unchanged
        assert updated_task.completed == original_task.completed
    
    def test_update_task_not_exists(self):
        """Test updating a non-existing task."""
        service = TodoService()
        
        result = service.update_task(999, "New description")
        
        assert result is None
    
    def test_update_task_with_empty_description_raises_error(self):
        """Test that updating a task with empty description raises an error."""
        service = TodoService()
        task = service.add_task("Original task")
        task_id = task.id
        
        with pytest.raises(ValueError, match="Task description must not be empty"):
            service.update_task(task_id, "")
    
    def test_update_task_with_whitespace_only_description_raises_error(self):
        """Test that updating a task with whitespace-only description raises an error."""
        service = TodoService()
        task = service.add_task("Original task")
        task_id = task.id
        
        with pytest.raises(ValueError, match="Task description must not be empty"):
            service.update_task(task_id, "   \t\n  ")
    
    def test_delete_task_success(self):
        """Test deleting a task successfully."""
        service = TodoService()
        task = service.add_task("Task to delete")
        task_id = task.id
        
        result = service.delete_task(task_id)
        
        assert result is True
        # Verify the task is no longer retrievable
        assert service.get_task(task_id) is None
        # Verify the list of all tasks is empty
        assert len(service.get_all_tasks()) == 0
    
    def test_delete_task_not_exists(self):
        """Test deleting a non-existing task."""
        service = TodoService()
        
        result = service.delete_task(999)
        
        assert result is False
    
    def test_delete_task_does_not_affect_other_tasks(self):
        """Test that deleting one task doesn't affect other tasks."""
        service = TodoService()
        task1 = service.add_task("First task")
        task2 = service.add_task("Second task")
        task3 = service.add_task("Third task")
        
        # Delete the second task
        service.delete_task(task2.id)
        
        # Verify task1 and task3 still exist
        remaining_tasks = service.get_all_tasks()
        assert len(remaining_tasks) == 2
        task_ids = [task.id for task in remaining_tasks]
        assert task1.id in task_ids
        assert task3.id in task_ids
        assert task2.id not in task_ids


class TestTodoServiceMarkCompleteOperations:
    """Unit tests for TodoService mark complete/incomplete operations."""
    
    def test_mark_task_complete_success(self):
        """Test marking a task as complete successfully."""
        service = TodoService()
        task = service.add_task("Test task")
        task_id = task.id
        
        result = service.mark_task_complete(task_id)
        
        assert result is True
        # Verify the task is now marked as complete
        retrieved_task = service.get_task(task_id)
        assert retrieved_task is not None
        assert retrieved_task.completed is True
    
    def test_mark_task_complete_not_exists(self):
        """Test marking a non-existing task as complete."""
        service = TodoService()
        
        result = service.mark_task_complete(999)
        
        assert result is False
    
    def test_mark_task_incomplete_success(self):
        """Test marking a task as incomplete successfully."""
        service = TodoService()
        task = service.add_task("Test task")
        task_id = task.id
        
        # First mark as complete
        service.mark_task_complete(task_id)
        # Then mark as incomplete
        result = service.mark_task_incomplete(task_id)
        
        assert result is True
        # Verify the task is now marked as incomplete
        retrieved_task = service.get_task(task_id)
        assert retrieved_task is not None
        assert retrieved_task.completed is False
    
    def test_mark_task_incomplete_not_exists(self):
        """Test marking a non-existing task as incomplete."""
        service = TodoService()
        
        result = service.mark_task_incomplete(999)
        
        assert result is False
    
    def test_mark_task_complete_then_incomplete(self):
        """Test marking a task complete then incomplete."""
        service = TodoService()
        task = service.add_task("Test task")
        task_id = task.id
        
        # Initially should be incomplete
        assert task.completed is False
        
        # Mark as complete
        result1 = service.mark_task_complete(task_id)
        assert result1 is True
        retrieved_task1 = service.get_task(task_id)
        assert retrieved_task1 is not None
        assert retrieved_task1.completed is True
        
        # Mark as incomplete
        result2 = service.mark_task_incomplete(task_id)
        assert result2 is True
        retrieved_task2 = service.get_task(task_id)
        assert retrieved_task2 is not None
        assert retrieved_task2.completed is False
    
    def test_mark_task_operations_dont_affect_other_tasks(self):
        """Test that marking operations on one task don't affect others."""
        service = TodoService()
        task1 = service.add_task("First task")
        task2 = service.add_task("Second task")
        task3 = service.add_task("Third task")
        
        # Mark task2 as complete
        service.mark_task_complete(task2.id)
        
        # Verify task1 and task3 are still incomplete
        all_tasks = service.get_all_tasks()
        task_dict = {t.id: t for t in all_tasks}
        
        assert task_dict[task1.id].completed is False
        assert task_dict[task2.id].completed is True
        assert task_dict[task3.id].completed is False