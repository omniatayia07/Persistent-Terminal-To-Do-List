import os

file_name = "tasks.txt"
tasks = []

if os.path.exists(file_name):
    file = open(file_name, "r", encoding="utf-8")
    for line in file:
        tasks.append(line.strip())
    file.close()


def view_tasks():
    print("--- My To-Do List ---")
    if len(tasks) == 0:
        print("Your list is empty!")
    else:
        count = 1
        for task in tasks:
            print(str(count) + "- " + task)
            count = count + 1
    print("---------------------")


def add_task():
    new_task = input("Enter new task: ")
    if new_task.strip() != "":
        tasks.append(new_task)

        file = open(file_name, "w", encoding="utf-8")
        for t in tasks:
            file.write(t + "")
        file.close()

        print("Task added successfully!")
    else:
        print("Error: Task cannot be empty!")


def delete_task():
    view_tasks()
    if len(tasks) == 0:
        return

    user_input = input("Enter task number to delete: ")

    if user_input.isdigit():
        task_num = int(user_input)
        if task_num >= 1 and task_num <= len(tasks):
            index = task_num - 1
            removed = tasks.pop(index)

            file = open(file_name, "w", encoding="utf-8")
            for t in tasks:
                file.write(t)
            file.close()

            print("Deleted: " + removed)
        else:
            print("Error: Number out of range!")
    else:
        print("Error: Please enter a valid number!")


while True:
    print(" TO-DO LIST MENU ")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("Choose an option (1-4): ")

    if choice == "1":
        view_tasks()
    elif choice == "2":
        add_task()
    elif choice == "3":
        delete_task()
    elif choice == "4":
        print("Goodbye! All tasks are saved.")
        break
    else:
        print("Invalid choice! Please try again.")
    