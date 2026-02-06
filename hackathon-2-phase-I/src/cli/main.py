import sys
from src.services.todo_service import TodoService
from src.lib.utils import parse_command, validate_task_id, format_task_display


class TodoCLI:
    """
    Command Line Interface for the Todo application.
    """
    
    def __init__(self):
        """Initialize the CLI with a TodoService instance."""
        self.service = TodoService()
        self.running = True
    
    def run(self):
        """Main loop for the CLI application."""
        print("Welcome to the Console Todo Application!")
        print("Type 'help' for available commands or 'exit' to quit.\n")
        
        while self.running:
            try:
                user_input = input("> ").strip()
                if not user_input:
                    continue
                
                self.process_command(user_input)
            except KeyboardInterrupt:
                print("\nReceived interrupt signal. Exiting...")
                break
            except EOFError:
                print("\nEnd of input. Exiting...")
                break
    
    def process_command(self, user_input):
        """Process a user command."""
        command, args = parse_command(user_input)
        
        if command == "add":
            self.handle_add(args)
        elif command == "view":
            self.handle_view()
        elif command == "update":
            self.handle_update(args)
        elif command == "delete":
            self.handle_delete(args)
        elif command == "complete":
            self.handle_complete(args)
        elif command == "exit":
            self.handle_exit()
        elif command == "help":
            self.handle_help()
        else:
            print(f"Error: Unknown command '{command}'. Type 'help' for available commands.")
    
    def handle_add(self, args):
        """Handle the add command."""
        if len(args) < 1:
            print("Error: Missing task description. Usage: add 'task description'")
            return
        
        description = args[0]
        try:
            task = self.service.add_task(description)
            print(f"Task added with ID: {task.id}")
        except ValueError as e:
            print(f"Error: {str(e)}")
    
    def handle_view(self, args=None):
        """Handle the view command."""
        tasks = self.service.get_all_tasks()
        
        if not tasks:
            print("No tasks in the list.")
        else:
            for task in tasks:
                print(format_task_display(task))
    
    def handle_update(self, args):
        """Handle the update command."""
        if len(args) < 2:
            print("Error: Usage: update <task_id> 'new description'")
            return
        
        task_id_str = args[0]
        new_description = args[1]
        
        task_id = validate_task_id(task_id_str)
        if task_id is None:
            print(f"Error: Invalid task ID '{task_id_str}'. Must be a positive integer.")
            return
        
        try:
            result = self.service.update_task(task_id, new_description)
            if result:
                print(f"Task {task_id} updated successfully")
            else:
                print(f"Error: Task with ID {task_id} does not exist")
        except ValueError as e:
            print(f"Error: {str(e)}")
    
    def handle_delete(self, args):
        """Handle the delete command."""
        if len(args) < 1:
            print("Error: Usage: delete <task_id>")
            return
        
        task_id_str = args[0]
        task_id = validate_task_id(task_id_str)
        
        if task_id is None:
            print(f"Error: Invalid task ID '{task_id_str}'. Must be a positive integer.")
            return
        
        result = self.service.delete_task(task_id)
        if result:
            print(f"Task {task_id} deleted successfully")
        else:
            print(f"Error: Task with ID {task_id} does not exist")
    
    def handle_complete(self, args):
        """Handle the complete command."""
        if len(args) < 1:
            print("Error: Usage: complete <task_id>")
            return
        
        task_id_str = args[0]
        task_id = validate_task_id(task_id_str)
        
        if task_id is None:
            print(f"Error: Invalid task ID '{task_id_str}'. Must be a positive integer.")
            return
        
        result = self.service.mark_task_complete(task_id)
        if result:
            print(f"Task {task_id} marked as complete")
        else:
            print(f"Error: Task with ID {task_id} does not exist")
    
    def handle_exit(self):
        """Handle the exit command."""
        print("Goodbye!")
        self.running = False
    
    def handle_help(self):
        """Handle the help command."""
        help_text = """
Available commands:
  add 'task description'    - Add a new task
  view                     - View all tasks
  update <id> 'desc'       - Update task description
  delete <id>              - Delete a task
  complete <id>            - Mark task as complete
  exit                     - Exit the application
  help                     - Show this help message
"""
        print(help_text)


def main():
    """Entry point for the application."""
    cli = TodoCLI()
    cli.run()


if __name__ == "__main__":
    main()