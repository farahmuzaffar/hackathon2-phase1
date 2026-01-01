# Todo CLI v1.1.0 Implementation Plan

## Overview
This plan outlines the implementation approach for the In-Memory Todo CLI application based on the specification in `specs/todo_v1.spec.md`. The implementation will follow a modular approach with clear separation of concerns.

## Architecture Components

### 1. Data Model (Task class)
- Define a `Task` class/data structure to represent individual todo items
- Include properties: id (unique identifier), description (string), done (boolean status)
- Implement appropriate constructors and string representations
- Ensure proper type hinting for all properties

### 2. CRUD Functions Logic
- **Create**: Implement function to add new tasks to the in-memory list
  - Validate input (non-empty description)
  - Generate unique IDs for new tasks
  - Add task to the collection

- **Read**: Implement function to list all tasks
  - Format output in a readable manner
  - Handle empty list case
  - Display task ID, description, and completion status

- **Update**: Implement functions to:
  - Mark tasks as done
    - Accept task ID as parameter
    - Validate that the task exists
    - Update the done status
  - Update task title
    - Accept task ID and new title as parameters
    - Validate that the task exists
    - Show current title before asking for new one
    - Update the description field
    - Implement proper error handling for invalid task IDs

- **Delete**: Implement function to remove tasks
  - Accept task ID as parameter
  - Validate that the task exists
  - Remove task from the collection

### 3. CLI Loop (Input/Output)
- Implement main application loop that continuously accepts user commands
- Parse user input to identify commands (add, list, done, update, delete, help, quit)
- Call appropriate functions based on user commands
- Format and display results to the user
- Handle the quit/exit command to terminate the application
- Update CLI menu to include '4. Update Task Title' option (re-numbering other options)

### 4. Error Handling for Invalid Inputs
- Validate command syntax and parameters
- Handle cases where task IDs don't exist
- Provide helpful error messages for invalid commands
- Ensure the application doesn't crash on invalid inputs
- Continue execution after handling errors

## Implementation Order
1. Define the Task data model
2. Implement CRUD functions with proper error handling
3. Create the CLI loop with command parsing
4. Integrate all components
5. Add comprehensive error handling
6. Test all functionality

## Testing Approach
- Unit tests for each CRUD function
- Test error handling scenarios
- Integration tests for CLI functionality
- Edge case testing (empty list, invalid IDs, etc.)

## Type Hinting
- Apply type hints to all functions, parameters, and return values
- Use appropriate types from the typing module
- Ensure code clarity and maintainability through proper typing