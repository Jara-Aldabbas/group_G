# user_input.py
# Helper functions that ask the user for input and keep asking until the input is valid.
# They do not depend on any other file of the project.

from datetime import datetime


def input_string(prompt):
    """Ask for a text that is not empty."""
    while True:
        value = input(prompt).strip()
        if value != "":
            return value
        print("Input cannot be empty. Please try again.")


def input_integer(prompt):
    """Ask for a whole number."""
    while True:
        value = input(prompt)
        try:
            return int(value)
        except ValueError:
            print("Please enter a whole number.")


def input_date(prompt):
    """Ask for a date in the format YYYY-MM-DD.
    Pressing Enter without typing anything returns None (no due date)."""
    while True:
        value = input(prompt).strip()
        if value == "":
            return None
        try:
            date_value = datetime.strptime(value, "%Y-%m-%d")
            return date_value.strftime("%Y-%m-%d")
        except ValueError:
            print("Please enter the date in YYYY-MM-DD format.")


def input_priority(prompt, priorities):
    """Ask for a priority. The allowed priorities are the keys of the dictionary 'priorities'."""
    while True:
        value = input(prompt).strip().capitalize()
        if value in priorities:
            return value
        print(f"Priority must be {', '.join(priorities.keys())}.")


def input_category(prompt, categories):
    """Ask the user to choose a category. 'categories' maps a menu number to a category name."""
    while True:
        print("Choose a category:")
        for number in categories:
            print(f"{number}. {categories[number]}")
        choice = input(prompt).strip()
        if choice in categories:
            return categories[choice]
        print("Invalid category. Try again.")

        
def input_status():
    while True:
        print("1. Pending")
        print("2. Completed")

        choice = input("Choose a status: ").strip()

        if choice == "1":
            return False
        elif choice == "2":
            return True
        else:
            print("Invalid choice. Try again.")