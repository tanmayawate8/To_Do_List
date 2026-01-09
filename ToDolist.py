tasks = []

def show_menu():
    print("Welcome to TodoList")
    print("1. Add Task")
    print("2. List Tasks")
    print("3. Edit Task")
    print("4. Delete Task")
    print("5. Exit")

def add_task():
    tasks.append(input("Enter your task: "))
    print("Task added Successfully!!!!")
def list_tasks():
    if not tasks:
        print("No tasks available")
    else:
        print("Tasks:")
        for i in range(len(tasks)):
            print(f"{i+1}. {tasks[i]}")

def edit_task():
    list_tasks()
    task = input("Enter your task to edit: ")
    if task in tasks:
        index = tasks.index(task)
        tasks[index] = input("Enter your new task: ")
        print("Edited Successfully!!!!")
    elif task not in tasks:
        print("Task not found")

def delete_task():
    list_tasks()
    number = int(input("Enter your number: "))
    if 1 <= number <= len(tasks):
        tasks.pop(number-1)
        print("Task deleted")
    else:
        print("Task not found")


while True:
    show_menu()
    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        list_tasks()
    elif choice == "3":
        edit_task()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        print("Thank you")
        break
    else:
        print("Invalid choice, Try again")
