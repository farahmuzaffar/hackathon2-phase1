# from typing import List, Optional, Dict, Any
# import sys


# class Task:
#     """Represents a single todo task."""

#     def __init__(self, task_id: int, description: str, done: bool = False):
#         """
#         Initialize a new task.

#         Args:
#             task_id: Unique identifier for the task
#             description: Description of the task
#             done: Status of the task (default: False)
#         """
#         self.id = task_id
#         self.description = description
#         self.done = done

#     def __str__(self) -> str:
#         """String representation of the task."""
#         status = "✓" if self.done else "○"
#         return f"[{status}] {self.id}: {self.description}"


# class TodoList:
#     """Manages a collection of tasks in memory."""

#     def __init__(self):
#         """Initialize an empty todo list."""
#         self.tasks: List[Task] = []
#         self.next_id = 1

#     def add_task(self, description: str) -> Optional[Task]:
#         """
#         Add a new task to the list.

#         Args:
#             description: Description of the task to add

#         Returns:
#             The created Task object or None if description is empty
#         """
#         if not description.strip():
#             return None

#         task = Task(self.next_id, description.strip())
#         self.tasks.append(task)
#         self.next_id += 1
#         return task

#     def list_tasks(self) -> List[Task]:
#         """
#         Get all tasks in the list.

#         Returns:
#             List of all tasks
#         """
#         return self.tasks

#     def mark_done(self, task_id: int) -> bool:
#         """
#         Mark a task as done.

#         Args:
#             task_id: ID of the task to mark as done

#         Returns:
#             True if task was found and updated, False otherwise
#         """
#         for task in self.tasks:
#             if task.id == task_id:
#                 task.done = True
#                 return True
#         return False

#     def delete_task(self, task_id: int) -> bool:
#         """
#         Delete a task from the list.

#         Args:
#             task_id: ID of the task to delete

#         Returns:
#             True if task was found and deleted, False otherwise
#         """
#         for i, task in enumerate(self.tasks):
#             if task.id == task_id:
#                 del self.tasks[i]
#                 return True
#         return False

#     def update_task_title(self, task_id: int, new_title: str) -> bool:
#         """
#         Update the title of an existing task.

#         Args:
#             task_id: ID of the task to update
#             new_title: New title for the task

#         Returns:
#             True if task was found and updated, False otherwise
#         """
#         for task in self.tasks:
#             if task.id == task_id:
#                 print(f"Current title: {task.description}")
#                 task.description = new_title.strip()
#                 return True
#         return False


# class TodoCLI:
#     """Command-line interface for the todo application."""

#     def __init__(self):
#         """Initialize the CLI with a todo list."""
#         self.todo_list = TodoList()
#         self.running = True

#     def display_help(self) -> None:
#         """Display available commands."""
#         print("\nAvailable commands:")
#         print("  add \"task description\" - Add a new task")
#         print("  list - List all tasks")
#         print("  done <task_id> - Mark task as done")
#         print("  delete <task_id> - Delete a task")
#         print("  update <task_id> \"new title\" - Update task title")
#         print("  help - Show this help message")
#         print("  quit or exit - Exit the application\n")

#     def parse_command(self, user_input: str) -> None:
#         """
#         Parse and execute user commands.

#         Args:
#             user_input: Raw command string from user
#         """
#         parts = user_input.strip().split()
#         if not parts:
#             return

#         command = parts[0].lower()

#         if command == "add":
#             # Reconstruct the description from remaining parts
#             if len(parts) < 2:
#                 print("Error: Please provide a task description.")
#                 return

#             # Handle quoted descriptions
#             if user_input.strip().startswith('add "'):
#                 # Find the quoted description
#                 start_idx = user_input.find('"') + 1
#                 end_idx = user_input.find('"', start_idx)
#                 if end_idx != -1:
#                     description = user_input[start_idx:end_idx]
#                 else:
#                     description = " ".join(parts[1:])
#             else:
#                 description = " ".join(parts[1:])

#             task = self.todo_list.add_task(description)
#             if task:
#                 print(f"Added task: {task}")
#             else:
#                 print("Error: Task description cannot be empty.")

#         elif command == "list":
#             tasks = self.todo_list.list_tasks()
#             if not tasks:
#                 print("No tasks in the list.")
#             else:
#                 print("\nYour tasks:")
#                 for task in tasks:
#                     print(f"  {task}")
#                 print()

#         elif command == "done":
#             if len(parts) != 2:
#                 print("Error: Please specify a task ID.")
#                 return

#             try:
#                 task_id = int(parts[1])
#                 success = self.todo_list.mark_done(task_id)
#                 if success:
#                     print(f"Marked task {task_id} as done.")
#                 else:
#                     print(f"Error: Task with ID {task_id} not found.")
#             except ValueError:
#                 print("Error: Task ID must be a number.")

#         elif command == "delete":
#             if len(parts) != 2:
#                 print("Error: Please specify a task ID.")
#                 return

#             try:
#                 task_id = int(parts[1])
#                 success = self.todo_list.delete_task(task_id)
#                 if success:
#                     print(f"Deleted task {task_id}.")
#                 else:
#                     print(f"Error: Task with ID {task_id} not found.")
#             except ValueError:
#                 print("Error: Task ID must be a number.")

#         elif command == "update":
#             if len(parts) < 3:
#                 print("Error: Please specify a task ID and new title.")
#                 return

#             try:
#                 task_id = int(parts[1])

#                 # Handle quoted new title
#                 if user_input.strip().startswith('update ' + str(task_id) + ' "'):
#                     start_idx = user_input.find('"', user_input.find(str(task_id)) + len(str(task_id))) + 1
#                     end_idx = user_input.find('"', start_idx)
#                     if end_idx != -1:
#                         new_title = user_input[start_idx:end_idx]
#                     else:
#                         new_title = " ".join(parts[2:])
#                 else:
#                     new_title = " ".join(parts[2:])

#                 success = self.todo_list.update_task_title(task_id, new_title)
#                 if success:
#                     print(f"Updated task {task_id} with new title: {new_title}")
#                 else:
#                     print(f"Error: Task with ID {task_id} not found.")
#             except ValueError:
#                 print("Error: Task ID must be a number.")

#         elif command in ["help", "?"]:
#             self.display_help()

#         elif command in ["quit", "exit"]:
#             self.running = False
#             print("Goodbye!")

#         else:
#             print(f"Error: Unknown command '{command}'. Type 'help' for available commands.")

#     def run(self) -> None:
#         """Run the main application loop."""
#         print("Welcome to the Todo CLI Application!")
#         print("Type 'help' for available commands.")

#         while self.running:
#             try:
#                 user_input = input("\n> ").strip()
#                 if user_input:
#                     self.parse_command(user_input)
#             except KeyboardInterrupt:
#                 print("\nGoodbye!")
#                 sys.exit(0)
#             except EOFError:
#                 print("\nGoodbye!")
#                 sys.exit(0)


# def main() -> None:
#     """Main entry point for the application."""
#     cli = TodoCLI()
#     cli.run()


# if __name__ == "__main__":
#     main()



import sys

class Task:
    def __init__(self, task_id: int, title: str):
        self.id = task_id
        self.title = title
        self.is_done = False

class TodoApp:
    def __init__(self):
        self.tasks: list[Task] = []
        self.next_id = 1

    def add_task(self, title: str):
        new_task = Task(self.next_id, title)
        self.tasks.append(new_task)
        self.next_id += 1
        print(f"✅ Task added with ID: {new_task.id}")

    def view_tasks(self):
        if not self.tasks:
            print("📭 No tasks found.")
            return
        print("\n--- YOUR TASKS ---")
        for t in self.tasks:
            status = "✓" if t.is_done else "○"
            print(f"{t.id}. [{status}] {t.title}")

    def update_task(self, task_id: int, new_title: str):
        for t in self.tasks:
            if t.id == task_id:
                t.title = new_title
                print(f"📝 Task {task_id} updated successfully!")
                return
        print("❌ Task not found!")

    def mark_done(self, task_id: int):
        for t in self.tasks:
            if t.id == task_id:
                t.is_done = True
                print(f"🎯 Task {task_id} marked as done!")
                return
        print("❌ Task not found!")

    def delete_task(self, task_id: int):
        for t in self.tasks:
            if t.id == task_id:
                self.tasks.remove(t)
                print(f"🗑️ Task {task_id} deleted!")
                return
        print("❌ Task not found!")

def main():
    app = TodoApp()
    while True:
        print("\n" + "="*25)
        print("  TODO CONSOLE APP (v1.1)")
        print("="*25)
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task Title")
        print("4. Mark Task as Done")
        print("5. Delete Task")
        print("6. Exit")
        
        choice = input("\nEnter choice (1-6): ")

        if choice == '1':
            title = input("Enter task title: ")
            app.add_task(title)
        elif choice == '2':
            app.view_tasks()
        elif choice == '3':
            app.view_tasks()
            try:
                tid = int(input("Enter Task ID to update: "))
                new_title = input("Enter new title: ")
                app.update_task(tid, new_title)
            except ValueError: print("Invalid ID!")
        elif choice == '4':
            app.view_tasks()
            try:
                tid = int(input("Enter Task ID to mark done: "))
                app.mark_done(tid)
            except ValueError: print("Invalid ID!")
        elif choice == '5':
            app.view_tasks()
            try:
                tid = int(input("Enter Task ID to delete: "))
                app.delete_task(tid)
            except ValueError: print("Invalid ID!")
        elif choice == '6':
            print("Goodbye! 👋")
            break
        else:
            print("Invalid selection!")

if __name__ == "__main__":
    main()