My_tasks = []

def Display_Options():
    print("\n---Welcome to the To-Do List CLI Program---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Remove Task")
    print("5. Exit")
    
def Add_Task():
    My_task = input("Enter the task you wish to add:")  
    My_tasks.append({"My_task": My_task, "completed": False})
    print("❝{}❞ has been added to your task list.".format(My_task))

def View_Tasks():
    if not My_tasks:
        print("⛔ No tasks available.")
        return
    print("\n---Your Tasks---")
    for index, task in enumerate(My_tasks, start=1):
        status = "✅" if task["completed"] else "❌"
        print("{}. {} {}".format(index, status, task["My_task"]))
        
def Mark_Task_Completed():
    View_Tasks()
    if not My_tasks:
        print("⛔ No tasks available to mark as completed.")
        return
    try:
        index = int(input("🔀 Enter the task number to mark as completed: ")) -1
        if 0 <= index < len(My_tasks):
            My_tasks[index]["completed"] = True
            print("❝{}❞ has been marked as completed.".format(My_tasks[index]["My_task"]))
        else:
            print("🚨 Invalid task number. Please try again🔄.")
    except ValueError:
        print("⚠️ Please enter a valid number.")     

def Remove_Task():
    View_Tasks()
    if not My_tasks:
        print("⛔ No tasks available to remove.")
        return
    try:
        index = int(input("🔀 Enter the task number to remove: ")) - 1
        if 0 <= index < len(My_tasks):
            removed_task = My_tasks.pop(index)
            print("❝{}❞ has been removed from your task list.".format(removed_task["My_task"]))
        else:
            print("🚨 Invalid task number. Please try again🔄.")
    except ValueError:
        print("⚠️ Please enter a valid number.")   
        
while True:
    Display_Options()
    choice = input("🔀 Please enter your choice (1-5): ")
    
    if choice == '1':
        Add_Task()
    elif choice == '2':
        View_Tasks()
    elif choice == '3':
        Mark_Task_Completed()
    elif choice == '4':
        Remove_Task()
    elif choice == '5':
        print("Exiting the program. Goodbye! 👋")
        break
    else:
        print("🚨 Invalid choice. Please try again🔄.")                