# To-Do List – Console Application

This is a student project in the course Programming Foundations at FHNW, BSc BIT.

This project is intended to:

- Practice the complete process from problem analysis to implementation
- Apply basic Python programming concepts learned in the Programming Foundations module
- Demonstrate the use of console interaction, data validation, and file processing
- Produce clean, well-structured, and documented code
- Prepare students for teamwork and documentation in later modules

## Problem

Students often have many tasks, assignments, and deadlines to manage. It can be difficult to remember everything and keep track of what needs to be done.

Our To-Do List application helps users organize their tasks in one place. Users can add, edit, delete, and complete tasks. They can also organize tasks by category and track their progress.

## Scenario

A student wants to organize their daily tasks using a simple To-Do List application.

The student opens the application in the console and can add new tasks, view existing tasks, mark tasks as completed, or delete tasks.

For example, the student adds a task called "Study Python". After finishing it, the student marks it as completed.

## How to run

1. Install Python 3.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Run `python main.py` (on Mac: `python3 main.py`).
5. Type the number of a menu option and press Enter.

## User Stories

### Orgilmaa Shinebaatar

#### User Story 1: Add a Task with Deadline

**As a** user, **I want** to set a due date when adding a task, **so that** I can manage my time effectively and avoid missing deadlines.

**Acceptance Criteria:**

- **Given** a task "Submit Report" and a valid due date "2026-10-15", **when** the user saves the new task, **then** the system creates the task with the due date and displays a confirmation message.
- **Given** an invalid due date such as "next Tuesday" or "32-13-2026", **when** the user enters it, **then** the system asks for the date in YYYY-MM-DD format.

#### User Story 2: Mark Task as Completed

**As a** user, **I want** to mark a task as completed, **so that** I can track my progress and keep my active list up to date.

**Acceptance Criteria:**

- **Given** an existing pending task with ID 3, **when** the user selects "Mark Task as Completed" and enters 3, **then** the task is shown as completed `[X]`.
- **Given** a task ID that does not exist, **when** the user tries to complete it, **then** the system displays "Task not found."

#### User Story 3: Edit Existing Task

**As a** user, **I want** to edit the title and priority of an existing task, **so that** I can keep my task list accurate when plans change.

**Acceptance Criteria:**

- **Given** a task "Buy Milk" with "Low" priority, **when** the user changes the title to "Buy Almond Milk" and the priority to "High", **then** the task is updated with the new title and priority.
- **Given** a task that is being edited, **when** the user enters an empty title, **then** the system rejects it and asks again.

### Jara Niman Aldabbas

#### User Story 4: Delete a Task

**As a** user, **I want** to delete a task, **so that** I can remove tasks I no longer need.

**Acceptance Criteria:**

- **Given** a task named "study python", **when** the user deletes the task, **then** the task is removed from the list.
- **Given** an empty task list, **when** the user tries to delete a task, **then** the system displays "No tasks available."
- **Given** a task list with two tasks, **when** the user enters a task number that does not exist, **then** the system displays "Task not found."

#### User Story 5: View All Tasks

**As a** user, **I want** to view all my tasks, **so that** I can see what I need to do.

**Acceptance Criteria:**

- **Given** a list containing three tasks, **when** the user selects "View Tasks", **then** all three tasks are displayed.
- **Given** an empty task list, **when** the user selects "View Tasks", **then** the system displays "No tasks available."
- **Given** a list containing completed and incomplete tasks, **when** the user selects "View Tasks", **then** all tasks are displayed with their status.

#### User Story 6: Search for a Task

**As a** user, **I want** to search for a task by its name, **so that** I can find it quickly.

**Acceptance Criteria:**

- **Given** a task named "study python", **when** the user searches for "study python", **then** the task is displayed.
- **Given** a task list, **when** the user searches for a task that does not exist, **then** the system displays "Task not found."
- **Given** an empty task list, **when** the user tries to search for a task, **then** the system displays "No tasks available."

### Emna Ayari

#### User Story 7: View Delayed Tasks

**As a** user, **I want** to see which tasks are delayed, **so that** I can stay up to date with my tasks.

**Acceptance Criteria:**

- **Given** pending tasks with deadlines in the past, **when** the user selects "View Delayed Tasks", **then** the system displays all pending tasks whose deadlines have passed.
- **Given** a task list with no delayed tasks, **when** the user selects "View Delayed Tasks", **then** the system displays "No overdue tasks!"

#### User Story 8: Add a Task Description

**As a** user, **I want** to add a description to my tasks, **so that** I can remember important details about what I need to do.

**Acceptance Criteria:**

- **Given** a task named "School Project", **when** the user adds the description "Prepare the presentation", **then** the system saves the description with the task and displays a confirmation message.

#### User Story 9: Export Tasks to a Text File

**As a** user, **I want** to export my tasks to a text file, **so that** I can keep a copy of my task list outside the application.

**Acceptance Criteria:**

- **Given** a task list containing several tasks, **when** the user selects "Export Tasks", **then** the system saves all tasks in a text file.

### Razma Nasrullah

#### User Story 10: Track Tasks by Category

**As a** user, **I want** to assign categories to my tasks, such as School, Work, or Personal, **so that** I can organize my responsibilities and find related tasks more easily.

**Acceptance Criteria:**

- **Given** a task called "Finish Programming Assignment", **when** the user assigns the category "School", **then** the system saves the task and displays it under this category.

#### User Story 11: Filter Tasks by Status

**As a** user, **I want** to filter my tasks by their status, such as Pending or Completed, **so that** I can focus on unfinished tasks or review what I have already done.

**Acceptance Criteria:**

- **Given** a list containing pending and completed tasks, **when** the user selects the "Pending" filter, **then** the system displays only tasks that have not been completed.

#### User Story 12: Sort Tasks by Priority

**As a** user, **I want** to sort my tasks by priority, **so that** I can focus on the most important tasks first.

**Acceptance Criteria:**

- **Given** tasks with High, Medium, and Low priorities, **when** the user selects "Sort Tasks by Priority", **then** the system displays high-priority tasks first, followed by medium- and low-priority tasks.

## Project Requirements

### 1. Interactive App (Console Input)

The application runs in the console and interacts with the user through a main menu in `main.py`. When the program starts, the saved tasks are loaded from `tasks.txt` and the menu is displayed:

```
=== TO-DO LIST ===
1. Add Task
2. View Tasks
3. Delete Task
4. Search Task
5. Filter Tasks by Status
6. Sort Tasks by Priority
7. View Delayed Tasks
8. Add a Description
9. Export Tasks
10. Mark Task as Completed
11. Edit Task
12. Track Tasks by Category
13. Exit
```

The user types the number of an option and presses Enter. The application asks for the information it needs and shows the result in the console. After each action, the menu is displayed again. The program ends when the user selects "13. Exit".

### 2. Data Validation

The functions that check user input are in `user_input.py`. If the input is invalid, the application displays a message and asks again.

| Input | Function | Check |
|---|---|---|
| Task name | `input_string()` | The text cannot be empty |
| Task ID | `input_integer()` | The input must be a whole number |
| Deadline | `input_date()` | The date must use the YYYY-MM-DD format, or be empty for no deadline |
| Priority | `input_priority()` | Only High, Medium, or Low |
| Category | `input_category()` | Only School, Work, or Personal |
| Status | `input_status()` | Only Pending (1) or Completed (2) |

The application also checks:

- **Task exists:** If a task ID does not exist, the application displays a "Task not found" message.
- **Stored data:** `parse_task_line()` in `storage.py` checks the task ID, priority, and due date of each line in `tasks.txt`. Invalid lines are skipped and a message is displayed.
- **Main menu:** If the menu option does not exist, the application displays "Invalid choice."

### 3. File Processing

**`tasks.txt`** stores the tasks. It is loaded when the application starts and saved after every change. Each line is one task:

```
id;name;due_date;priority;completed;category;description
```

Example:

```
1;Study Python;2026-12-10;High;False;School;Complete Python exercises
2;Buy groceries;2026-12-05;Medium;True;Personal;Purchase food
3;Finish project;2026-12-15;High;False;School;Complete final presentation
```

**`tasks_export.txt`** is created when the user selects "Export Tasks". Example:

```
--- TASK LIST ---

Task ID: 1
Task: Study Python
Description: Complete Python exercises
Due date: 2026-12-10
Priority: High
Category: School
Status: Not completed
----------------------
```

## Implementation

- Python 3.x
- Environment: GitHub Codespaces
- Library: `datetime` from the Python standard library, used to check deadlines and find delayed tasks
- No external libraries are required

### Repository Structure

```
group_G/
├── main.py
├── tasks.py
├── user_input.py
├── storage.py
└── README.md
```

| File | Responsibility |
|---|---|
| `main.py` | Main menu and program execution |
| `tasks.py` | Task creation and management |
| `user_input.py` | Input handling and validation |
| `storage.py` | Loading and saving tasks |

### Program Flow

```
Start -> load_tasks() -> print_menu() -> user chooses an option
      -> task function -> save_tasks() if the list can change
      -> back to the menu -> Exit
```

### Function Tree

```
main()
├── load_tasks()
├── print_menu()
├── add_task(), edit_task(), complete_task(), delete_task()
├── view_tasks(), search_task(), view_overdue_tasks()
├── track_tasks(), filter_tasks(), sort_tasks_by_priority()
├── add_description(), export_tasks()
└── save_tasks()
```

## Team & Contributions

| Name | Contribution |
|---|---|
| Orgilmaa Shinebaatar | Adding tasks with deadlines, marking tasks as completed, and editing tasks (User Stories 1–3) |
| Jara Niman Aldabbas | Deleting tasks, viewing all tasks, and searching for tasks (User Stories 4–6) |
| Emna Ayari | Viewing delayed tasks, adding descriptions, and exporting tasks (User Stories 7–9) |
| Razma Nasrullah | Tracking tasks by category, filtering by status, and sorting by priority (User Stories 10–12) |

Each team member contributed to the development and testing of their assigned features.

## License

This project is provided for educational use only as part of the Programming Foundations module.
