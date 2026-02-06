# Quickstart Guide: Console Todo Application

## Getting Started

1. Ensure you have Python 3.13+ installed on your system
2. Clone or download the application code
3. Navigate to the project directory
4. Run the application with: `python src/cli/main.py`

## Available Commands

Once the application is running, you can use the following commands:

### Adding Tasks
```
add 'Your task description here'
```
Example: `add 'Complete project proposal'`

### Viewing Tasks
```
view
```
Displays all tasks with their ID, description, and completion status

### Updating Tasks
```
update <task_id> 'New task description'
```
Example: `update 1 'Updated task description'`

### Deleting Tasks
```
delete <task_id>
```
Example: `delete 1`

### Marking Tasks as Complete
```
complete <task_id>
```
Example: `complete 1`

### Exiting the Application
```
exit
```

## Example Session

```
> add 'Buy groceries'
Task added with ID: 1
> add 'Walk the dog'
Task added with ID: 2
> view
1. [ ] Buy groceries
2. [ ] Walk the dog
> complete 1
Task 1 marked as complete
> view
1. [x] Buy groceries
2. [ ] Walk the dog
> update 2 'Walk the cat'
Task 2 updated successfully
> delete 2
Task 2 deleted successfully
> exit
Goodbye!
```

## Error Handling

The application will display helpful error messages if:
- You enter an invalid command
- You try to operate on a non-existent task ID
- You provide an empty task description
- You use incorrect command syntax

## Limitations

- Data is stored only in memory and will be lost when the application exits
- No persistent storage or file saving
- Single-user application
- No networking or multi-user capabilities