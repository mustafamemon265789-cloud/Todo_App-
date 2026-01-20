def show_tasks(tasks):
    if not tasks:
        print("No Tasks Yet!")
        return

    for i, task in enumerate(tasks, start=1):
        status = "Ok" if task["done"] else "No"
        print(f"{i}. [{status}] {task['title']}")

def add_task(tasks):
    title = input("task name:").strip()
    if title:
        tasks.append({"title":title,"done":False})
        print(f"Added: {title}")

def mark_done(tasks):
    show_tasks(tasks)
    idx = int(input("Task number to mark done:")) - 1
    tasks[idx]['done']=True
    print(f"Marked done: {tasks[idx]['title']}")

def delete_tasks(tasks):
    show_tasks(tasks)
    idx = int(input("Task number to delete:"))-1
    removed = tasks.pop(idx)
    print(f"Deleted: {removed['title']}")