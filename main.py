tasks = []


def return_to_menu():
    print(
        "1.add task\n2.show tasks\n"
        "3.mark task as complete\n"
        "4.search task\n5.edit task\n"
        "6.delete task"
    )

    user_command = input("what do you want to do?\nenter a number: ")
    if user_command == "1":
        add_task()


def show_tasks():
    for number, task in enumerate(tasks, start=1):
        print(f"{number}. {task}")  # done


def delete_task():

    while True:
        show_tasks()
        user_command = input(
            "what task would you like to delete? ").lower().strip()

        if user_command.isdecimal() and 1 <= int(user_command) <= len(tasks):
            tasks.pop(int(user_command) - 1)
            print("the task deleted successfully!")
        elif not user_command.isdecimal() and user_command in tasks:
            tasks.remove(user_command)
            print("the task deleted successfully!")
        elif user_command.strip() == "":
            print("please enter a task")
        else:
            print("this task does not exist")


def add_task(prompt):
    while True:
        task = input(prompt).strip()
        if task:
            tasks.append(task)
            print("the task added successfully!")
        else:
            print("task cannot be empty")
            continue

        continue_adding = input(
            "do you want to add more tasks? (y/n): "
        ).lower().strip()

        if continue_adding != "y":  # just n and y approved
            break   # done


add_task("please enter your task: ")
delete_task()
