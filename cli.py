from src.core import show_tasks, add_task, mark_done, delete_tasks
from src.storage import save_tasks, load_tasks
def run_cli():
    tasks = load_tasks()
    while True:        
        print("""
        ==== Todo List Cli ====
        1) Show Tasks
        2) Add Task
        3) Mark Task Done
        4) Delete task
        """)

        choice = input("Choose an option:")

        if choice == '1':
            show_tasks(tasks)
        elif choice == '2':
            add_task(tasks)
        elif choice == '3':
            mark_done(tasks)
        elif choice == '4':
            delete_tasks(tasks)
        elif choice == '0':
            save_tasks(tasks)
            print("Tasks Saved, Allah Hafiz!")
            break  
        else:
            print("Invalid choice, please try again.")
                
