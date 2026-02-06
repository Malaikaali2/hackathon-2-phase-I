# CLI Interface Contract: Console Todo Application

## Command Syntax

The application accepts text commands in the following formats:

### Add Command
```
add '<task_description>'
```

**Parameters**:
- `task_description`: String, required, must not be empty

**Response**:
- Success: "Task added with ID: <id>"
- Error: "Error: <error_message>"

### View Command
```
view
```

**Parameters**: None

**Response**:
- Success: List of tasks in format `<id>. [<x| >] <description>`
- Error: "Error: <error_message>"

### Update Command
```
update <task_id> '<new_description>'
```

**Parameters**:
- `task_id`: Integer, required, must correspond to existing task
- `new_description`: String, required, must not be empty

**Response**:
- Success: "Task <id> updated successfully"
- Error: "Error: <error_message>"

### Delete Command
```
delete <task_id>
```

**Parameters**:
- `task_id`: Integer, required, must correspond to existing task

**Response**:
- Success: "Task <id> deleted successfully"
- Error: "Error: <error_message>"

### Complete Command
```
complete <task_id>
```

**Parameters**:
- `task_id`: Integer, required, must correspond to existing task

**Response**:
- Success: "Task <id> marked as complete"
- Error: "Error: <error_message>"

### Exit Command
```
exit
```

**Parameters**: None

**Response**: Application terminates gracefully

## Error Conditions

The application will return error messages for:
- Invalid command syntax
- Non-existent task IDs
- Empty task descriptions
- Malformed command parameters

## Expected Behavior

- Commands are case-sensitive
- Task IDs are integers starting from 1
- Completed tasks are displayed with '[x]' prefix
- Pending tasks are displayed with '[ ]' prefix
- Task descriptions can contain any printable characters