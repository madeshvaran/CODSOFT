tasks = []

def show_tasks():
    if not tasks:
        print("No tasks available!")
    else:
        for i, task in enumerate(tasks):
            status = "✓" if task["done"] else "✗"
            print(f"{i+1}. {task['title']} [{status}]")

def add_task():
    title = input("Enter task: ")
    tasks.append({"title": title, "done": False})
    print("Task added!")

def update_task():
    show_tasks()
    num = int(input("Enter task number to update: ")) - 1
    if 0 <= num < len(tasks):
        new_title = input("Enter new task: ")
        tasks[num]["title"] = new_title
        print("Task updated!")
    else:
        print("Invalid task number!")

def delete_task():
    show_tasks()
    num = int(input("Enter task number to delete: ")) - 1
    if 0 <= num < len(tasks):
        tasks.pop(num)
        print("Task deleted!")
    else:
        print("Invalid task number!")

def mark_done():
    show_tasks()
    num = int(input("Enter task number to mark complete: ")) - 1
    if 0 <= num < len(tasks):
        tasks[num]["done"] = True
        print("Task marked as completed!")
    else:
        print("Invalid task number!")

while True:
    print("\n--- TO-DO LIST MENU ---")
    print("1. Show Tasks")
    print("2. Add Task")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task as Done")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        show_tasks()
    elif choice == "2":
        add_task()
    elif choice == "3":
        update_task()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        mark_done()
    elif choice == "6":
        print("Exiting...")
        break
    else:
        print("Invalid choice!")