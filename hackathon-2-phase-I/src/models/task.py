from datetime import datetime
from dataclasses import dataclass


@dataclass
class Task:
    """
    Represents a single todo item with properties: ID, Description, Completed, Created timestamp
    """
    id: int
    description: str
    completed: bool = False
    created_at: datetime = None

    def __post_init__(self):
        """Initialize the created_at timestamp if not provided."""
        if self.created_at is None:
            self.created_at = datetime.now()

    def validate(self):
        """
        Validates the task properties.
        
        Raises:
            ValueError: If description is empty or consists only of whitespace
        """
        if not self.description or self.description.strip() == "":
            raise ValueError("Task description must not be empty or consist only of whitespace")
        
        if not isinstance(self.id, int) or self.id <= 0:
            raise ValueError("Task ID must be a positive integer")
    
    def mark_complete(self):
        """Mark the task as complete."""
        self.completed = True
    
    def mark_incomplete(self):
        """Mark the task as incomplete."""
        self.completed = False