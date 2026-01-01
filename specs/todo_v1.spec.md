# Todo CLI v1.1.0 Specification

## Product Overview
A command-line interface (CLI) application for managing todo tasks in memory. The application allows users to add, list, mark as done, delete, and update tasks using simple commands.

## Features

### 1. Add Task
- Users can add new tasks to the todo list
- Each task should have a unique ID, description, and status (done/not done)
- Tasks are stored in memory using a Python list
- Input validation to ensure task descriptions are not empty

### 2. List Tasks
- Display all tasks in the todo list
- Show task ID, description, and completion status
- Format output in a clear, readable manner
- Handle case when no tasks exist

### 3. Mark Task as Done
- Allow users to mark a specific task as completed
- Accept task ID as input
- Update the task status to "done"
- Validate that the task exists before updating

### 4. Delete Task
- Allow users to remove a specific task from the list
- Accept task ID as input
- Remove the task from the in-memory list
- Validate that the task exists before deletion

### 5. Update Task Title
- Allow users to update the title of an existing task by its ID
- Accept task ID and new title as input
- Show the current title before asking for the new one
- Validate that the task exists before updating
- Update only the description field of the task

## Storage
- Use a Python list to store tasks in memory
- Each task is represented as a dictionary with keys: id, description, done
- Data is not persisted between application runs

## Technology Stack
- Python 3.13+
- Type hinting for all functions and variables
- Standard library only (no external dependencies)

## User Interface
- Command-line interface with simple commands
- Commands:
  - `add "task description"` - Add a new task
  - `list` - List all tasks
  - `done <task_id>` - Mark task as done
  - `delete <task_id>` - Delete a task
  - `update <task_id> "new title"` - Update task title
  - `help` - Show available commands
  - `quit` or `exit` - Exit the application

## Error Handling
- Handle invalid commands gracefully
- Handle invalid task IDs
- Provide helpful error messages to users
- Continue running after errors (don't crash)

## Type Hints
- Use type hints for all function parameters and return values
- Define appropriate data structures for tasks
- Use Union types where appropriate

## Non-Functional Requirements
- Application should be responsive (no noticeable delay for basic operations)
- Memory usage should be minimal for typical todo lists
- Application should handle up to 1000 tasks efficiently
- Clear and intuitive command interface

## Acceptance Criteria
- [ ] Users can add tasks with descriptions
- [ ] Users can list all tasks with their status
- [ ] Users can mark tasks as done
- [ ] Users can delete tasks
- [ ] Users can update task titles by ID
- [ ] Current title is shown before asking for new title
- [ ] Invalid commands are handled gracefully
- [ ] All functions have appropriate type hints
- [ ] Application runs on Python 3.13+
- [ ] Help command shows available commands
- [ ] Application exits cleanly with quit/exit command