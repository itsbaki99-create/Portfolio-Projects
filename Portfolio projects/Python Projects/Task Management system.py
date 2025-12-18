tasks = []

def show_menu():
    print("\n=== Task Management Application ===")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Delete Task")
    print("5. Exit")

def add_task():
    task = input("Enter task name: ")
    tasks.append({"task": task, "completed": False})
    print("Task added successfully!")

def view_tasks():
    if not tasks:
        print("No tasks available.")
        return
    
    print("\nYour Tasks:")
    for i, t in enumerate(tasks):
        status = "✔ Completed" if t["completed"] else "✗ Not Completed"
        print(f"{i+1}. {t['task']} — {status}")

def mark_completed():
    view_tasks()
    if not tasks:
        return
    try:
        choice = int(input("Enter task number to mark as completed: ")) - 1
        tasks[choice]["completed"] = True
        print("Task marked as completed!")
    except:
        print("Invalid input! Please try again.")

def delete_task():
    view_tasks()
    if not tasks:
        return
    try:
        choice = int(input("Enter task number to delete: ")) - 1
        tasks.pop(choice)
        print("Task deleted!")
    except:
        print("Invalid input! Please try again.")

while True:
    show_menu()
    option = input("Choose an option: ")

    if option == "1":
        add_task()
    elif option == "2":
        view_tasks()
    elif option == "3":
        mark_completed()
    elif option == "4":
        delete_task()
    elif option == "5":
        print("Exiting application. Goodbye!")
        break
    else:
        print("Invalid option! Please try again.")
