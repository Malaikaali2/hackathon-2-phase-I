import pytest
from unittest.mock import Mock, patch
from io import StringIO
import sys
from src.cli.main import TodoCLI


class TestCLIAddViewCommands:
    """Integration tests for CLI add and view commands."""
    
    @pytest.fixture
    def mock_stdin_stdout(self):
        """Fixture to mock stdin and stdout for CLI testing."""
        input_mock = Mock()
        output_mock = Mock()
        return input_mock, output_mock
    
    def test_add_command_integration(self):
        """Test the add command integration."""
        # This test would require mocking user input/output
        # For now, we'll test the command parsing logic
        from src.lib.utils import parse_command
        
        command, args = parse_command("add 'Test task description'")
        
        assert command == "add"
        assert args == ["Test task description"]
    
    def test_view_command_integration(self):
        """Test the view command integration."""
        from src.lib.utils import parse_command
        
        command, args = parse_command("view")
        
        assert command == "view"
        assert args == []
    
    def test_add_then_view_integration(self):
        """Test adding a task and then viewing it."""
        # This would require more complex mocking of the CLI flow
        # For now, we'll just verify the individual components work together
        from src.lib.utils import parse_command
        from src.services.todo_service import TodoService
        
        # Parse the add command
        command, args = parse_command("add 'Test task for integration'")
        
        assert command == "add"
        assert len(args) == 1
        assert args[0] == "Test task for integration"
        
        # Test that the service can handle the parsed data
        service = TodoService()
        task = service.add_task(args[0])
        
        assert task is not None
        assert task.description == "Test task for integration"
        
        # Test that the task can be retrieved
        all_tasks = service.get_all_tasks()
        assert len(all_tasks) == 1
        assert all_tasks[0].id == task.id


class TestCLIUpdateDeleteCommands:
    """Integration tests for CLI update and delete commands."""
    
    def test_update_command_integration(self):
        """Test the update command integration."""
        from src.lib.utils import parse_command
        
        command, args = parse_command("update 1 'Updated task description'")
        
        assert command == "update"
        assert args == ["1", "Updated task description"]
    
    def test_delete_command_integration(self):
        """Test the delete command integration."""
        from src.lib.utils import parse_command
        
        command, args = parse_command("delete 1")
        
        assert command == "delete"
        assert args == ["1"]
    
    def test_update_then_view_integration(self):
        """Test updating a task and then viewing it."""
        from src.services.todo_service import TodoService
        
        service = TodoService()
        # Add a task first
        original_task = service.add_task("Original task description")
        task_id = original_task.id
        
        # Update the task
        updated_task = service.update_task(task_id, "Updated task description")
        
        assert updated_task is not None
        assert updated_task.description == "Updated task description"
        
        # Verify the change persists when retrieving all tasks
        all_tasks = service.get_all_tasks()
        updated_task_from_list = next((t for t in all_tasks if t.id == task_id), None)
        assert updated_task_from_list is not None
        assert updated_task_from_list.description == "Updated task description"
    
    def test_delete_then_view_integration(self):
        """Test deleting a task and then viewing the remaining tasks."""
        from src.services.todo_service import TodoService
        
        service = TodoService()
        # Add multiple tasks
        task1 = service.add_task("First task")
        task2 = service.add_task("Second task")
        task3 = service.add_task("Third task")
        
        # Delete the second task
        result = service.delete_task(task2.id)
        
        assert result is True
        
        # Verify the task is gone when viewing all tasks
        all_tasks = service.get_all_tasks()
        assert len(all_tasks) == 2
        task_ids = [task.id for task in all_tasks]
        assert task1.id in task_ids
        assert task3.id in task_ids
        assert task2.id not in task_ids


class TestCLIMarkCompleteCommands:
    """Integration tests for CLI mark complete commands."""
    
    def test_complete_command_integration(self):
        """Test the complete command integration."""
        from src.lib.utils import parse_command
        
        command, args = parse_command("complete 1")
        
        assert command == "complete"
        assert args == ["1"]
    
    def test_complete_then_view_integration(self):
        """Test marking a task complete and then viewing it."""
        from src.services.todo_service import TodoService
        
        service = TodoService()
        # Add a task first
        task = service.add_task("Test task")
        task_id = task.id
        
        # Mark the task as complete
        result = service.mark_task_complete(task_id)
        
        assert result is True
        
        # Verify the task is now marked as complete when viewing
        all_tasks = service.get_all_tasks()
        completed_task = next((t for t in all_tasks if t.id == task_id), None)
        assert completed_task is not None
        assert completed_task.completed is True