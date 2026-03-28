import json
from datetime import datetime

FILE = "tasks.json"

def load_tasks():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except:
        return []

def save_tasks(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=4)

def add_task():
    title = input("Enter task: ")
    deadline = input("Enter deadline (YYYY-MM-DD): ")

    task = {
        "title": title,
        "deadline": deadline,
        "completed": False
    }

    tasks = load_tasks()
    tasks.append(task)
    save_tasks(tasks)

    print("✅ Task added!")

def view_tasks():
    tasks = load_tasks()

    if not tasks:
        print("No tasks found!")
        return

    for i, task in enumerate(tasks):
        status = "✔" if task["completed"] else "❌"
        print(f"{i+1}. {task['title']} | {task['deadline']} | {status}")

def delete_task():
    view_tasks()
    tasks = load_tasks()

    index = int(input("Enter task number to delete: ")) - 1

    if 0 <= index < len(tasks):
        tasks.pop(index)
        save_tasks(tasks)
        print("🗑 Task deleted!")
    else:
        print("Invalid choice!")

def mark_complete():
    view_tasks()
    tasks = load_tasks()

    index = int(input("Enter task number to mark complete: ")) - 1

    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True
        save_tasks(tasks)
        print("✔ Task marked as complete!")
    else:
        print("Invalid choice!")

def check_reminders():
    tasks = load_tasks()
    today = datetime.today().date()

    print("\n🔔 Upcoming Deadlines:")

    for task in tasks:
        deadline = datetime.strptime(task["deadline"], "%Y-%m-%d").date()
        days_left = (deadline - today).days

        if 0 <= days_left <= 2 and not task["completed"]:
            print(f"⚠ {task['title']} is due in {days_left} day(s)!")

def menu():
    while True:
        print("\n--- Task Manager ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Delete Task")
        print("4. Mark Complete")
        print("5. Check Reminders")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            delete_task()
        elif choice == "4":
            mark_complete()
        elif choice == "5":
            check_reminders()
        elif choice == "6":
            break
        else:
            print("Invalid choice!")

menu()