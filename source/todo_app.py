tasks = []
def show_task():
    if len(tasks) == 0:
        print("No tasks available ")
    else:
        print("\nYour Tasks: ")
        for i, task in enumerate(tasks):
            print(f"{i+1}. {task}")

def add_task():
    task = input("Enter your task ")
    tasks.append(task)
    print("Task added")

def delete_task():
    show_task()
    try:
        index=int(input("Enter task number to delete ")) - 1
        if 0 <= index < len(tasks):
            removed= tasks.pop(index)
            print("removed:",removed)
        else:
            print("Invalid input")
    except:
        print("Enter Valid number ") 

def save_task():
    with open("task.txt","w") as file:
        for task in tasks:
            file.write(task + "\n")

def load_tasks():
    try:
        with open("tasks.txt", "a") as file:
            for line in file:
                tasks.append(line.strip())
    except:
        pass

load_tasks()
while True:
    print("*"*10)
    print("1. View tasks")
    print("2. Add task")
    print("3. Delete task")
    print("4. Exit")
    try:
        choice=int(input("Enter choice "))
    except ValueError :
        print("Please input valid integer!")
        continue

    print(" ")
    if choice == 1:
        show_task()
    elif choice==2:
        add_task()
    elif choice==3:
        delete_task()
    elif choice==4:
        save_task()
        print("Task saved exiting")
        break
    else:
        print("Invalid choice")
