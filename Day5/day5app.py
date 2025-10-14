import json
import os
from datetime import datetime

TASKS_FILE = "tasks.json"

def load_tasks():
    """Load tasks from the JSON file and ensure correct structure."""
    if os.path.exists(TASKS_FILE):
        try:
            with open(TASKS_FILE, "r") as file:
                tasks = json.load(file)
                # Ensure tasks is a list
                if not isinstance(tasks, list):
                    raise ValueError("Invalid tasks format")
                # Migrate old string-based tasks to dictionary format
                for i in range(len(tasks)):
                    if isinstance(tasks[i], str):
                        tasks[i] = {"name": tasks[i], "due_date": "", "completed": False}
                return tasks
        except (json.JSONDecodeError, ValueError):
            print("Error: tasks.json is corrupted. Resetting to an empty list.")
            return []
    return []

def save_tasks(tasks):
    """Save tasks to the JSON file."""
    with open(TASKS_FILE, "w") as file:
        json.dump(tasks, file, indent=4)

def display_menu():
    """Display the menu options to the user."""
    print("\nTask Manager")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Edit Task")
    print("4. Mark Task as Complete")
    print("5. Remove Task")
    print("6. Exit")

def view_tasks(tasks):
    """Display the list of tasks."""
    if not tasks:
        print("\nNo tasks available.")
    else:
        print("\nTasks:")
        for i, task in enumerate(tasks, start=1):
            status = "✔" if task["completed"] else "✘"
            due_date = task["due_date"] if task["due_date"] else "No due date"
            print(f"{i}. [{status}] {task['name']} (Due: {due_date})")

def add_task(tasks):
    """Add a new task to the list."""
    task_name = input("\nEnter the task: ")
    due_date = input("Enter the due date (YYYY-MM-DD) or leave blank: ")
    if due_date:
        try:
            datetime.strptime(due_date, "%Y-%m-%d")  # Validate date format
        except ValueError:
            print("Invalid date format. Task not added.")
            return
    tasks.append({"name": task_name, "due_date": due_date, "completed": False})
    save_tasks(tasks)
    print(f"Task '{task_name}' added successfully!")

def edit_task(tasks):
    """Edit an existing task."""
    if not tasks:
        print("\nNo tasks to edit.")
        return

    view_tasks(tasks)
    try:
        task_num = int(input("\nEnter the task number to edit: "))
        if 1 <= task_num <= len(tasks):
            task = tasks[task_num - 1]
            print(f"Editing Task: {task['name']}")
            new_name = input("Enter the new task name (leave blank to keep current): ")
            new_due_date = input("Enter the new due date (YYYY-MM-DD) or leave blank: ")
            if new_due_date:
                try:
                    datetime.strptime(new_due_date, "%Y-%m-%d")  # Validate date format
                except ValueError:
                    print("Invalid date format. Changes not saved.")
                    return
            task["name"] = new_name if new_name else task["name"]
            task["due_date"] = new_due_date if new_due_date else task["due_date"]
            save_tasks(tasks)
            print("Task updated successfully!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def mark_task_complete(tasks):
    """Mark a task as complete."""
    if not tasks:
        print("\nNo tasks to mark as complete.")
        return

    view_tasks(tasks)
    try:
        task_num = int(input("\nEnter the task number to mark as complete: "))
        if 1 <= task_num <= len(tasks):
            task = tasks[task_num - 1]
            task["completed"] = True
            save_tasks(tasks)
            print(f"Task '{task['name']}' marked as complete!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def remove_task(tasks):
    """Remove a task from the list."""
    if not tasks:
        print("\nNo tasks to remove.")
        return

    view_tasks(tasks)
    try:
        task_num = int(input("\nEnter the task number to remove: "))
        if 1 <= task_num <= len(tasks):
            removed_task = tasks.pop(task_num - 1)
            save_tasks(tasks)
            print(f"Task '{removed_task['name']}' removed successfully!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def main():
    """Main function to run the task manager app."""
    tasks = load_tasks()
    while True:
        display_menu()
        choice = input("\nEnter your choice: ")
        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            edit_task(tasks)
        elif choice == "4":
            mark_task_complete(tasks)
        elif choice == "5":
            remove_task(tasks)
        elif choice == "6":
            print("\nExiting Task Manager. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()