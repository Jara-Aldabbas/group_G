# tasks.py
# Task functions. A task is a dictionary with these keys:
#   id, name, description, completed, due_date, priority, category
# No global variables are changed here: the list of tasks is always passed in as a parameter.

from user_input import (
    input_string,
    input_integer,
    input_date,
    input_priority,
    input_category,
    input_status,
)

# Read-only settings (single point of truth). They are never changed by the program.
PRIORITIES = {"High": 1, "Medium": 2, "Low": 3}
CATEGORIES = {"1": "School", "2": "Work", "3": "Personal"}
DEFAULT_CATEGORY = "Other"


def create_task(name, description="", completed=False, due_date=None,
                priority="Medium", category=DEFAULT_CATEGORY, task_id=0):
    """Build one task. This is the only place where a task dictionary is created."""
    task = {
        "id": task_id,
        "name": name,
        "description": description,
        "completed": completed,
        "due_date": due_date,
        "priority": priority,
        "category": category,
    }
    return task


def next_task_id(tasks):
    """Return the next free task id (highest id + 1)."""
    highest = 0
    for task in tasks:
        if task["id"] > highest:
            highest = task["id"]
    return highest + 1


def user_input_task(tasks):
    """Ask the user for the details of a new task and return the new task."""
    name = input_string("Task name: ")
    description = input("Description (optional): ").strip()
    due_date = input_date("Due date (YYYY-MM-DD, press Enter to skip): ")
    priority = input_priority(f"Priority ({', '.join(PRIORITIES.keys())}): ", PRIORITIES)
    category = input_category("Enter your choice: ", CATEGORIES)
    return create_task(name, description, False, due_date, priority, category, next_task_id(tasks))


def find_task_by_id(tasks, task_id):
    """Return the task with this id, or None if there is no such task."""
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


def print_task(task):
    """Print one task on three lines."""
    if task["completed"]:
        checkbox = "[X]"
        status = "completed"
    else:
        checkbox = "[ ]"
        status = "incomplete"

    description = task["description"]
    if description == "":
        description = "-"

    due_date = task["due_date"]
    if due_date is None:
        due_date = "no due date"

    print(f"{task['id']}. {checkbox} {task['name']} - {status}")
    print(f"   description: {description}")
    print(f"   due date: {due_date} | priority: {task['priority']} | category: {task['category']}")


def print_tasks(tasks):
    """Print every task of a list."""
    for task in tasks:
        print_task(task)


def add_task(tasks):
    task = user_input_task(tasks)
    tasks.append(task)
    print("Task added:", task["name"])



def complete_task(tasks):
    task_id = input_integer("Enter the ID of the task to complete: ")
    found = False
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            found = True
            print("Task", task_id, "marked as completed.")
    if not found:
        print("Task not found.")



def edit_task(tasks):
    task_id = input_integer("Enter the ID of the task to edit: ")
    found = False
    for task in tasks:
        if task["id"] == task_id:
            task["name"] = input_string("Enter new title: ")
            task["priority"] = input_priority(
                f"Enter new priority ({', '.join(PRIORITIES.keys())}): ", PRIORITIES)
            found = True
            print("Task", task_id, "updated.")
    if not found:
        print("Task not found.")



# ---------- User Story 5: view all tasks ----------

def view_tasks(tasks):
    if len(tasks) == 0:
        print("No tasks available.")
    else:
        print_tasks(tasks)


# ---------- User Story 4: delete a task ----------

def delete_task(tasks):
    if len(tasks) == 0:
        print("No tasks available.")
        return
    task_id = input_integer("Enter the number (ID) of the task to delete: ")
    task = find_task_by_id(tasks, task_id)
    if task is None:
        print("Task not found.")
    else:
        tasks.remove(task)
        print(f"Task '{task['name']}' deleted.")


# ---------- User Story 6: search for a task ----------

def search_task(tasks):
    if len(tasks) == 0:
        print("No tasks available.")
        return
    search = input_string("Enter the task name to search for: ").lower()
    matches = []
    for task in tasks:
        if task["name"].lower() == search:
            matches.append(task)
    if len(matches) == 0:
        print("Task not found.")
    else:
        print("Task found:")
        print_tasks(matches)
        
# ---------- User Story 10: Track tasks by category ----------

def track_tasks(tasks):
    category = input_category("Choose a category: ", CATEGORIES)
    category_tasks = []

    for task in tasks:
        if task["category"] == category:
            category_tasks.append(task)

    if len(category_tasks) == 0:
        print("No tasks found in this category.")
    else:
        print(f"Tasks in {category}:")
        print_tasks(category_tasks)
# ---------- User Story 11: Filter tasks by status ----------

def filter_tasks(tasks):
    status = input_status()
    filtered_tasks = []

    for task in tasks:
        if task["completed"] == status:
            filtered_tasks.append(task)

    if len(filtered_tasks) == 0:
        print("No matching tasks found.")
    else:
        print("Filtered tasks:")
        print_tasks(filtered_tasks) 


# ---------- User Story 12: Sort tasks by priority ----------

def by_priority(task):
    return PRIORITIES[task["priority"]]


def sort_tasks_by_priority(tasks):
    if len(tasks) == 0:
        print("No tasks available.")
    else:
        sorted_tasks = sorted(tasks, key=by_priority)
        print("Tasks sorted by priority:")
        print_tasks(sorted_tasks)       


# ---------- User Story 7: View overdue tasks ----------

from datetime import date

def view_overdue_tasks(tasks):
    today = date.today()
    found = False

    print("\n--- OVERDUE TASKS ---")

    for task in tasks:
        due_date = task["due_date"]

        if due_date is not None and not task["completed"]:

            # Convert due_date to a date object if necessary
            if isinstance(due_date, str):
                due_date = date.fromisoformat(due_date)

            if due_date < today:
                print("Task:", task["name"])
                print("Due date:", due_date)
                print("Priority:", task["priority"])
                print("----------------------")
                found = True

    if not found:
        print("No overdue tasks!")




# ---------- User Story 8: Add a description ----------

def add_description(tasks):
    if len(tasks) == 0:
        print("No tasks available.")
        return

    print("\n--- ADD A DESCRIPTION ---")

    task_id = input_integer("Enter the task ID: ")

    task = find_task_by_id(tasks, task_id)

    if task is None:
        print("Task not found!")
        return

    description = input_string("Enter the task description: ")

    task["description"] = description

    print("Description added successfully!")
    print("Task:", task["name"])
    print("Description:", task["description"])


# ---------- User Story 9: Export tasks ----------

def export_tasks(tasks):
    if len(tasks) == 0:
        print("No tasks available to export.")
        return

    with open("tasks_export.txt", "w", encoding="utf-8") as file:

        file.write("--- TASK LIST ---\n\n")

        for task in tasks:
            file.write("Task ID: " + str(task["id"]) + "\n")
            file.write("Task: " + task["name"] + "\n")
            file.write("Description: " + task["description"] + "\n")
            
            if task["due_date"] is None:
                file.write("Due date: No due date\n")
            else:
                file.write("Due date: " + str(task["due_date"]) + "\n")

            file.write("Priority: " + task["priority"] + "\n")
            file.write("Category: " + task["category"] + "\n")

            if task["completed"]:
                file.write("Status: Completed\n")
            else:
                file.write("Status: Not completed\n")

            file.write("----------------------\n\n")

    print("Tasks exported successfully!")
    print("File created: tasks_export.txt")



