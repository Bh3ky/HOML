to_do = []

def add_new_task(task):
    task = task.strip()
    if task:  # prevent empty task
        to_do.append(task)
        print(f"Task '{task}' added successfully.")
    else:
        print("Cannot add an empty task.")

def view_tasks():
    if not to_do:
        print("No tasks available.")
        return
    print("Your Tasks:")
    for idx, task in enumerate(to_do, start=1):
        print(f"{idx}. {task}")

def remove_task():
    if not to_do:
        print("No tasks to remove.")
        return
    
    view_tasks()
    
    try:
        task_num = int(input("Enter the task number to remove: "))
        if 1 <= task_num <= len(to_do):
            removed = to_do.pop(task_num - 1)
            print(f"Task '{removed}' removed successfully.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def main():
    while True:
        print("\n--- To-Do List Menu ---")
        print("1 - Add task")
        print("2 - View tasks")
        print("3 - Remove task")
        print("4 - Exit")

        try:
            user_input = int(input("Enter your number: "))
        except ValueError:
            print("Invalid input. Please enter a number from 1 to 4.")
            continue

        if user_input == 1:
            task = input("Enter your task: ")
            add_new_task(task)
        elif user_input == 2:
            view_tasks()
        elif user_input == 3:
            remove_task()
        elif user_input == 4:
            print("Exited successfully.")
            break
        else:
            print("Please choose a valid option from the menu.")

if __name__ == "__main__":
    main()