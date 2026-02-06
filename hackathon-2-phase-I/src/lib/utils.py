import re
from typing import Tuple, Optional


def parse_command(user_input: str) -> Tuple[str, list]:
    """
    Parse a user command into its components.
    
    Args:
        user_input: The raw command string from the user
        
    Returns:
        A tuple containing the command name and a list of arguments
    """
    user_input = user_input.strip()
    
    if not user_input:
        return "", []
    
    # Use regex to split the command while preserving quoted strings
    # This pattern matches either quoted strings or sequences of non-whitespace characters
    pattern = r"""('[^']*'|[^\s]+)"""
    matches = re.findall(pattern, user_input)
    
    if not matches:
        return "", []
    
    command = matches[0].lower().strip("'\"")
    args = [arg.strip("'\"") for arg in matches[1:]]
    
    return command, args


def validate_task_id(task_id_str: str) -> Optional[int]:
    """
    Validate and convert a task ID string to an integer.
    
    Args:
        task_id_str: The string representation of the task ID
        
    Returns:
        The integer task ID if valid, None otherwise
    """
    try:
        task_id = int(task_id_str)
        if task_id <= 0:
            return None
        return task_id
    except ValueError:
        return None


def format_task_display(task) -> str:
    """
    Format a task for display in the console.
    
    Args:
        task: The task object to format
        
    Returns:
        A formatted string representation of the task
    """
    status = "x" if task.completed else " "
    return f"{task.id}. [{status}] {task.description}"