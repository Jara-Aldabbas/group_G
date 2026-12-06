# main.py
# Main program: shows the menu and calls the functions of the other files.
#   user_input.py : asking the user for valid input
#   tasks.py      : creating, displaying, deleting and searching tasks
#   storage.py    : loading and saving tasks

from tasks import (
    add_task,
    view_tasks,
    delete_task,
    search_task,
    filter_tasks,
    sort_tasks_by_priority,
    view_overdue_tasks,
    add_description,
    export_tasks,
    complete_task,
    edit_task,
    track_tasks,
)
from storage import load_tasks, save_tasks


def print_menu():
    print("\n=== TO-DO LIST ===")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Search Task")
    print("5. Filter Tasks by Status")
    print("6. Sort Tasks by Priority")
    print("7. View Delayed Tasks")
    print("8. Add a Description")
    print("9. Export Tasks")
    print("10. Mark Task as Completed")
    print("11. Edit Task")
    print("12. Track Tasks by Category")
    print("13. Exit")


def main():
    tasks = load_tasks()

    while True:
        print_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_task(tasks)
            save_tasks(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            delete_task(tasks)
            save_tasks(tasks)
        elif choice == "4":
            search_task(tasks)
        elif choice == "5":
            filter_tasks(tasks)
        elif choice == "6":
            sort_tasks_by_priority(tasks)
        elif choice == "7":
            view_overdue_tasks(tasks)
        elif choice == "8":
            add_description(tasks)
            save_tasks(tasks)
        elif choice == "9":
            export_tasks(tasks)
        elif choice == "10":
            complete_task(tasks)
            save_tasks(tasks)
        elif choice == "11":
            edit_task(tasks)
            save_tasks(tasks)
        elif choice == "12":
            track_tasks(tasks)
        elif choice == "13":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
