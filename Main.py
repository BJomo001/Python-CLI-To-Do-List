My_tasks = []

def Display_Options():
    print("\n---Welcome to the To-Do List Application!---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Remove Task")
    print("5. Exit")
    
def Add_Task():
    My_task = input("Enter the task you wish to add:")  
    My_tasks.append({"My_task": My_task, "completed": False})
    print("{} has been added to your task list.".format(My_task))

def View_Tasks():
    if not My_tasks:
        print("No tasks available.")
        return
    print("\n---Your Tasks---")
    for index, task in enumerate(My_tasks, start=1):
        status = "✓" if task["completed"] else "✗"
        print("{}. [{}] {}".format(index, status, task["My_task"]))