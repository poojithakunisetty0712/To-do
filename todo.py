
# TO-DO LIST APPLICATION
# Elevate Labs - Task 2

# Function to load tasks from the file
def load_tasks():
    tasks = []

    try:
        with open("tasks.txt", "r") as file:
            for line in file:
                tasks.append(line.strip())

    except FileNotFoundError:
        print("No saved tasks found. Starting fresh!")

    return tasks


# Function to save tasks into the file
def save_tasks(tasks):
    with open("tasks.txt", "w") as file:
        for task in tasks:
            file.write(task + "\n")


# Function to add a task
def add_task(tasks):
    task = input("Enter your task: ").strip()

    if task:
        tasks.append(task)
        save_tasks(tasks)
        print("Task added successfully!")
    else:
        print("Task cannot be empty!")


# Function to view tasks
def view_tasks(tasks):
    if not tasks:
        print("No tasks available!")
        return

    print("\nYour To-Do List:")

    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task}")


# Function to remove a task
def remove_task(tasks):
    if not tasks:
        print("No tasks available to remove!")
        return

    view_tasks(tasks)

    try:
        n = int(input("\nEnter task number to remove: "))

        if 1 <= n <= len(tasks):
            removed_task = tasks.pop(n - 1)
            save_tasks(tasks)
            print(f"'{removed_task}' removed successfully!")
        else:
            print("Invalid task number!")

    except ValueError:
        print("Please enter a valid number!")


# Main application
tasks = load_tasks()

while True:

    print("\n========== TO-DO LIST ==========")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        add_task(tasks)

    elif choice == "2":
        view_tasks(tasks)

    elif choice == "3":
        remove_task(tasks)

    elif choice == "4":
        print("Your tasks are saved!")
        print("Thank you for using To-Do List App!")
        break

    else:
        print("Invalid choice! Please select 1-4.")
