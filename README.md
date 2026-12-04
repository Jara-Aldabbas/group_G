# To-Do List – Console Application

    🚧 This is a template repository for student project in the course Programming Foundations at FHNW, BSc BIT.

This project is intended to:

    Practice the complete process from problem analysis to implementation
    Apply basic Python programming concepts learned in the Programming Foundations module
    Demonstrate the use of console interaction, data validation, and file processing
    Produce clean, well-structured, and documented code
    Prepare students for teamwork and documentation in later modules
    Use this repository as a starting point by importing it into your own GitHub account.
    Work only within your own copy — do not push to the original template.
    Commit regularly to track your progress.

Problem

Students often have many tasks, assignments, and deadlines to manage. It can be difficult to remember everything and keep track of what needs to be done.

Our To-Do List application helps users organize their tasks in one place. Users can add, edit, delete, and complete tasks. They can also organize tasks by category and track their progress.

The application will run in the console using Python.

Scenario

A student wants to organize their daily tasks using a simple To-Do List application.

The student opens the application in the console and can add new tasks, view existing tasks, mark tasks as completed, or delete tasks.

For example, the student adds a task called “Study Python”. After finishing it, the student marks it as completed.

The application helps students keep track of their tasks in a simple way.

User (Student)

The user is a student who wants to organize daily tasks.

The user can add, view, edit, complete, and delete tasks.
Role 	Description

### Orgilmaa Shinebaatar

### User Story 1: Add a Task with Deadline
**As a** user,  
**I want** to set a due date when adding a task,  
**so that** I can manage my time effectively and avoid missing deadlines.

* **Given** a task description "Submit Report" and a valid due date input "2026-10-15",  
  **When** the user saves the new task,  
  **Then** the system creates the task with the assigned due date and displays a confirmation message.

* **Given** an invalid due date input such as "next Tuesday" or "32-13-2026",  
  **When** the user submits the form,  
  **Then** the system displays a validation error requesting the date in YYYY-MM-DD format.

### User Story 2: Mark Task as Completed
**As a** user,  
**I want** to mark a task as completed,
**so that** I can track my progress and keep my active list up to date.

* **Given** an existing pending task with ID `3`,  
  **When** the user selects task `3` and chooses "Mark as Completed",  
  **Then** the task status updates to "Completed" `[X]`.

* **Given** a task ID that does not exist (e.g., entering `99` when only 5 tasks exist),  
  **When** the user attempts to complete it,  
  **Then** the system alerts the user that the task ID was not found.

### User Story 3: Edit Existing Task
**As a** user,  
**I want** to edit the details of an existing task (such as its title or priority),  
**so that** I can keep my task list accurate when plans change.

* **Given** a task "Buy Milk" with "Low" priority,  
  **When** the user changes the title to "Buy Almond Milk" and priority to "High",  
  **Then** the task record updates and reflects the new title and high priority status.

* **Given** an active edit session,  
  **When** the user submits a blank string for the updated task title,  
  **Then** the system rejects the change and prompts the user to input a valid title.

### Niman Aldabbas Jara

### User Story 4: Delete a Task

**As a** user,
**I want** to delete a task,
**so that** I can remove tasks I no longer need.

**Acceptance Criteria:**

* **Given** a task named "study python",
  **When** the user deletes the task,
  **Then** the task is removed from the list.

* **Given** an empty task list,
  **When** the user tries to delete a task,
  **Then** the system displays "No tasks available."

* **Given** a task list with two tasks,
  **When** the user enters an invalid task number,
  **Then** the system displays "Task not found."

### User Story 5: View All Tasks

**As a** user,
**I want** to view all my tasks,
**so that** I can see what I need to do.

**Acceptance Criteria:**

* **Given** a list containing three tasks,
  **When** the user selects "View Tasks",
  **Then** all three tasks are displayed.

* **Given** an empty task list,
  **When** the user selects "View Tasks",
  **Then** the system displays "No tasks available."

* **Given** a list containing completed and incomplete tasks,
  **When** the user selects "View Tasks",
  **Then** all tasks are displayed with their status.

### User Story 6: Search for a Task

**As a** user,
**I want** to search for a task by its name,
**so that** I can find it quickly.

**Acceptance Criteria:**

* **Given** a task named "study python",
  **When** the user searches for "study python",
  **Then** the task is displayed.

* **Given** a task list,
  **When** the user searches for a task that does not exist,
  **Then** the system displays "Task not found."

* **Given** an empty task list,
  **When** the user tries to search for a task,
  **Then** the system displays "No tasks available."
  
### Emna Ayari

### User Story 7 : Viewing delayed tasks 
**As a** user,
**I want** to be able to see which tasks have been delayed,
**so that** I can be up to date with my tasks.

**Acceptance Criteria:**

* **Given** a task list containing pending tasks with deadlines in the past,
  **When** the user selects "View Delayed Tasks",
  **Then** the system displays all tasks whose deadlines have passed and whose status is still pending.

* **Given** a task list with no delayed tasks,
* **When** the user selects "View Delayed Tasks",
* **Then** the system displays the message "No delayed tasks found."

### User Story 8 : Set a task description
**As a** user,
**I want** to add a description to my tasks 
**so that** I can remember important details about what I need to do.

**Acceptance Criteria:**

* **Given** a task named "School Project" 
  **When** the user adds a description such as "Prepare the presentation", then the system saves the description with the task.
  **Then** then a notification will pop out on the screen of the user.


### User Story 9 : Export tasks to a text life 
**As a** user,
**I want** to export my tasks to a text file, 
**so that** so that I can keep a copy of my task list outside the application.

**Acceptance Criteria:**

* **Given** a task list containing several tasks
  **When** the user selects "Export Tasks"
  **Then** the system saves all tasks in a text file.


### Razma Nasrullah 

### User Story 10 : Track my habits and goals
**As a** user,
**I want** to assign categories to my tasks, such as School, Work, or Personal,
**so that** I can organise my responsibilities and find related tasks more easily. 

* **Given** a task called "Finish Programming Assignment",
  **When** the user assigns the category "School" to the task,  
  **Then** the system saves and displays the task under the selected category.

  
### User Story 11 : Filter Tasks by Status

**As a** user,
**I want** to filter my tasks by their status, such as Pending or Completed,
**so that** I can focus on unfinished tasks or review what I have already accomplished.

* **Given** a task list containing both pending and completed tasks,
  **When** the user selects the "Pending" filter,
  **Then** the system displays only tasks that have not been completed.


### User Story 12 : Sort Tasks by Priority
**As a** user,
**I want** to sort my tasks according to their priority,
**so that** I can identify and focus on the most important tasks first.

* **Given** a task list containing tasks with High, Medium, and Low priorities,
  **When** the user selects the option to sort by priority,
  **Then** the system displays high-priority tasks first, followed by medium- and low-priority tasks.

Use cases:
The To-Do List Console Application provides the following main use cases:

Show Main Menu – Display the available options to the user.

Add a Task – Create a new task with a title, description, deadline, priority, and category.

View All Tasks – Display all existing tasks, including their deadlines and completion status.

Edit a Task – Modify the title, description, priority, or other details of an existing task.

Mark a Task as Completed – Change the status of a task from Pending to Completed.

Delete a Task – Remove a task that is no longer needed.

Search for a Task – Find a specific task using its name.

View Delayed Tasks – Display pending tasks whose deadlines have passed.

Filter Tasks by Status – Display only pending or completed tasks.

Sort Tasks by Priority – Organize tasks from High to Low priority.

Assign Categories – Organize tasks into categories such as School, Work, or Personal.

Export Tasks – Save the task list into a text file.

✅ Project Requirements

The To-Do List application will be developed using Python and will run in the console.

The application should allow users to:

1. Add new tasks.
2. View all tasks.
3. Edit existing tasks.
4. Mark tasks as completed.
5. Delete tasks.
6. View completed and incomplete tasks.

The application should be simple and easy to use.

2. Data Validation

The application validates user input to ensure that tasks are entered and managed correctly. This prevents invalid information and improves the user experience.

The following validation checks are implemented:

Adding a new task: When the user wants to create a task, the application asks for a task title. The title cannot be empty.

  task_name = input("Enter task name: ").strip()

if not task_name:
    print("⚠️ Task name cannot be empty.")

Entering a deadline: The application checks whether the entered date follows the required YYYY-MM-DD format.

from datetime import datetime

try:
    due_date = datetime.strptime(
        input("Enter due date (YYYY-MM-DD): "),
        "%Y-%m-%d"
    )
except ValueError:
    print("⚠️ Invalid date. Please use YYYY-MM-DD.")

Task selection: When the user wants to edit, delete, or complete a task, the application checks whether the selected task ID exists.

task_id = input("Enter task ID: ")

if not task_id.isdigit():
    print("⚠️ Invalid task ID.")
elif int(task_id) not in tasks:
    print("⚠️ Task not found.")

Priority validation: The application only accepts the predefined priority levels: High, Medium, and Low.

priority = input("Enter priority (High/Medium/Low): ").capitalize()

if priority not in ["High", "Medium", "Low"]:
    print("⚠️ Invalid priority.")

Main menu validation: The application checks whether the user's selection corresponds to an available menu option.

choice = input("Choose an option: ")

if choice not in ["1", "2", "3", "4", "5", "6"]:
    print("⚠️ Invalid choice. Please try again.")

These validation checks prevent incorrect inputs, reduce errors, and ensure that users can manage their tasks correctly.

3. File Processing

The To-Do List application uses files to store and export task information.

Input file: tasks.txt

The application can use tasks.txt to store existing tasks so that information can be loaded when the application starts.

Each task contains information such as:

Task ID

Task title

Description

Due date

Priority

Category

Completion status

Example:

1;Study Python;Complete Python exercises;2026-12-10;High;School;Pending
2;Buy groceries;Purchase food;2026-12-05;Medium;Personal;Completed
3;Finish project;Complete final presentation;2026-12-15;High;School;Pending

The application reads the file to retrieve previously saved tasks.

Output file: exported_tasks.txt

When the user selects the "Export Tasks" option, the application creates a text file containing all tasks and their details.

Example:

========== MY TO-DO LIST ==========
 
Task 1: Study Python
Description: Complete Python exercises
Due Date: 2026-12-10
Priority: High
Category: School
Status: Pending

-----------------------------------

Task 2: Buy groceries
Description: Purchase food
Due Date: 2026-12-05
Priority: Medium
Category: Personal
Status: Completed

-----------------------------------

Task 3: Finish project
Description: Complete final presentation
Due Date: 2026-12-15
Priority: High
Category: School
Status: Pending

===================================

The exported file allows users to keep a separate copy of their task list outside the application.

These file-processing functions help users maintain and access their task information.

⚙️ Implementation Technology

Python 3.x
Environment: GitHub Codespaces
No external libraries required.

📂 Repository Structure

The project repository is organized as follows:

ToDoList/
│
├── main.py                 # Main program logic and console menu
├── tasks.txt               # Input file containing saved tasks
├── exported_tasks.txt      # Example of an exported task list
│
├── docs/                   # Optional screenshots and documentation
│
└── README.md               # Project description and documentation

Each file has a specific purpose:

main.py: Contains the main application logic, menu, and task-management functions.

tasks.txt: Stores task information for later use.

exported_tasks.txt: Contains a copy of the tasks exported by the user.

docs/: Stores additional project documentation and screenshots.

README.md: Explains the project, its features, and how to run the application.

Libraries Used

The application uses Python standard libraries to manage dates and files.

datetime: Used to validate task deadlines and identify delayed tasks by comparing their due dates with the current date.

os: Used for file and path operations, such as checking whether the task file exists.

No external libraries are required. These libraries are included in Python and do not require additional installation.

👥 Team & Contributions

Each team member is responsible for developing specific functionalities of the To-Do List application.

Name 	Contribution
Orgilmaa Shinebaatar	Adding tasks with deadlines, marking tasks as completed, and editing existing tasks (User Stories 1–3).
Niman Aldabbas Jara     Deleting tasks, displaying all tasks, and searching for specific tasks (User Stories 4–6).
Emna Ayari              Viewing delayed tasks, adding task descriptions, and exporting tasks to a text file (User Stories 7–9).
Razma Nasrullah         Assigning categories, filtering tasks by status, and sorting tasks by priority (User Stories 10–12).

🤝 Contributing

Each team member contributes to the development and testing of their assigned functionalities to ensure that the application works correctly.

📝 License

This project is provided for educational use only as part of the Programming Foundations module.
MIT License
