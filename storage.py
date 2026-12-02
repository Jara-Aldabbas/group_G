# storage.py
# File handling: loading and saving the tasks.
#
# Format of tasks.txt (one task per line, fields separated by ";"):
#   id;name;due_date;priority;completed;category;description
# due_date and description may be empty.
# Older lines with only 5 or 6 fields (without category / description) can still be loaded.

from datetime import datetime
from tasks import create_task, PRIORITIES, DEFAULT_CATEGORY

TASKS_FILE = "tasks.txt"


def remove_separator(text):
    """The character ';' separates the fields, so it cannot be part of a name or description."""
    return text.replace(";", ",")


def save_tasks(tasks, filename=TASKS_FILE):
    with open(filename, "w", encoding="utf-8") as file:
        for task in tasks:
            due_date = task["due_date"]
            if due_date is None:
                due_date = ""
            fields = [
                str(task["id"]),
                remove_separator(task["name"]),
                due_date,
                task["priority"],
                str(task["completed"]),
                task["category"],
                remove_separator(task["description"]),
            ]
            file.write(";".join(fields) + "\n")


def parse_task_line(line):
    """Turn one line of the file into a task. Return None if the line is invalid."""
    parts = line.split(";", 6)
    if len(parts) < 5:
        return None
    try:
        task_id = int(parts[0])
    except ValueError:
        return None

    priority = parts[3]
    if priority not in PRIORITIES:
        return None

    due_date = parts[2]
    if due_date == "":
        due_date = None
    else:
        try:
            datetime.strptime(due_date, "%Y-%m-%d")
        except ValueError:
            return None

    completed = parts[4] == "True"

    category = DEFAULT_CATEGORY
    if len(parts) >= 6 and parts[5] != "":
        category = parts[5]

    description = ""
    if len(parts) == 7:
        description = parts[6]

    return create_task(parts[1], description, completed, due_date, priority, category, task_id)


def load_tasks(filename=TASKS_FILE):
    """Return the list of tasks stored in the file (an empty list if there is no file yet)."""
    tasks = []
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if line == "":
                    continue
                task = parse_task_line(line)
                if task is None:
                    print("Skipping invalid line:", line)
                else:
                    tasks.append(task)
    except FileNotFoundError:
        pass
    return tasks
