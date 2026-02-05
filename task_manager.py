import json
import os

FILE_NAME = "tasks.json"
tasks = []

def load_tasks():
    global tasks
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            tasks = json.load(file)

def save_tasks():
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file)

def add_task():
    title = input("Enter task title: ")
    tasks.append({"title": title, "status": "Pending"})
    save_tasks()
    print("Task added successfully!")

def view_tasks():
    if not tasks:
        print("No tasks available.")
        return
    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task['title']} - {task['status']}")

def mark_completed():
    view_tasks()
    try:
        choice = int(input("Enter task number to mark as completed: "))
        if 1 <= choice <= len(tasks):
            tasks[choice - 1]["status"] = "Done"
            save_tasks()
            print("Task marked as completed!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def delete_task():
    view_tasks()
    if not tasks:
        return
    try:
        choice = int(input("Enter task number to delete: "))
        if 1 <= choice <=len(tasks):
            removed_task = tasks.pop(choice - 1)
            save_tasks()
            print(f"Task '{removed_task['title']}' deleted successfully!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")
load_tasks()

while True:
    print("\n--- Student Task Manager ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Exit")
    print("5. Delete Task")

    option = input("Choose an option: ")

    if option == "1":
        add_task()
    elif option == "2":
        view_tasks()
    elif option == "3":
        mark_completed()
    elif option == "4":
        print("Exiting... Goodbye!")
        break
    elif option == "5":
        delete_task()
    else:
        print("Invalid option. Try again.")
