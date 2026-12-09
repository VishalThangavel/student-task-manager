tasks = []

def add_task():
    task = input("Enter task: ")
    tasks.append(task)
    print("Task added successfully!")

def delete_task():
    if not tasks:
        print("No tasks to delete.")
        return

    view_tasks()
    try:
        task_num = int(input("Enter task number to delete: "))
        if 1 <= task_num <= len(tasks):
            removed = tasks.pop(task_num - 1)
            print(f"Deleted: '{removed}'")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def view_tasks():
    if not tasks:
        print("No tasks available.")
    else:
        for index, task in enumerate(tasks, start=1):
            print(index, task)

while True:
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")  
    print("4. Exit") 
    choice = input("Enter choice: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice=="3":
        delete_task()
    elif choice == "4":
        break
    else:
        print("Invalid choice!")