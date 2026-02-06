import pytest
from datetime import datetime
from src.models.task import Task


class TestTaskModel:
    """Unit tests for the Task model."""
    
    def test_task_creation_with_valid_data(self):
        """Test creating a task with valid data."""
        task = Task(id=1, description="Test task")
        
        assert task.id == 1
        assert task.description == "Test task"
        assert task.completed is False
        assert task.created_at is not None
        assert isinstance(task.created_at, datetime)
    
    def test_task_creation_defaults(self):
        """Test that task creation sets proper defaults."""
        task = Task(id=1, description="Test task")
        
        assert task.completed is False
    
    def test_task_mark_complete(self):
        """Test marking a task as complete."""
        task = Task(id=1, description="Test task")
        
        task.mark_complete()
        
        assert task.completed is True
    
    def test_task_mark_incomplete(self):
        """Test marking a task as incomplete."""
        task = Task(id=1, description="Test task")
        task.mark_complete()  # First mark as complete
        
        task.mark_incomplete()
        
        assert task.completed is False
    
    def test_validate_empty_description_raises_error(self):
        """Test that validating a task with empty description raises an error."""
        task = Task(id=1, description="")
        
        with pytest.raises(ValueError, match="Task description must not be empty"):
            task.validate()
    
    def test_validate_whitespace_only_description_raises_error(self):
        """Test that validating a task with whitespace-only description raises an error."""
        task = Task(id=1, description="   \t\n  ")
        
        with pytest.raises(ValueError, match="Task description must not be empty"):
            task.validate()
    
    def test_validate_negative_id_raises_error(self):
        """Test that validating a task with negative ID raises an error."""
        task = Task(id=-1, description="Test task")
        
        with pytest.raises(ValueError, match="Task ID must be a positive integer"):
            task.validate()
    
    def test_validate_zero_id_raises_error(self):
        """Test that validating a task with zero ID raises an error."""
        task = Task(id=0, description="Test task")
        
        with pytest.raises(ValueError, match="Task ID must be a positive integer"):
            task.validate()
    
    def test_validate_non_integer_id_raises_error(self):
        """Test that validating a task with non-integer ID raises an error."""
        # This test is more conceptual since Python's type hints would catch this
        # But we'll test the validation logic anyway
        task = Task(id=1.5, description="Test task")
        
        with pytest.raises(ValueError, match="Task ID must be a positive integer"):
            task.validate()