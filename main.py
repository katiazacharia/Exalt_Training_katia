
from Task import Task
from toDoList import ToDoList
class main:

    to_do_list = ToDoList()
    to_do_list.loadData()
    

    while True:
        print("1. add task")
        print("2. view tasks")
        print("3. sort tasks")
        print("4. delete task")
        print("5. mark task as done")
        print("6. change task priority")
        print("7. save tasks")
        print("8. exit")

        choice = input("Enter a number:")

        if choice =='1':
            title = input("Enter a task name:")
            try:
                priority = int(input("enter the task priority(0 to 5, 0 is the highest)"))
                if priority <0 or priority >5:
                    print("Please enter a number between 0 and 5")
                    continue
            except ValueError:
                print("Please enter a number between 0 and 5")
                continue
            task= Task(title,priority)
            to_do_list.add_task(task)

        elif choice =='2':
            to_do_list.view_tasks()

        elif choice == '3':
            to_do_list.sort_tasks()

        elif choice =='4':
            id=input("enter the task ID you want to delete: ")
            found = False
            for task in to_do_list.tasks:
                if task.id == id:
                    found =True
                    to_do_list.delete_task(id)
                else:
                    print("Task not found")

        elif choice == '5':
            id=input("Enter the task ID you want to mark as done: ")
            found =False
            for task in to_do_list.tasks:
                if task.id == id:
                   task.mark_done()
                   found= True
                   break
            else:
                print("Task not found")
        
        elif choice == '6':
            id=input("enter the task ID you want to change the priority of: ")
            try:
                new_priority = int(input("enter the new priority(0 to 5, 0 is the highest):"))
                if new_priority <0 or new_priority >5:
                    print("Invalid ,Please enter a number between 0 and 5")
                    continue
            except ValueError:
                print("Invalid , Please enter a number between 0 and 5")
            
            found = False
            for task in to_do_list.tasks:
                if task.id == id:
                    task.change_priority(new_priority)
                    found = True
                    break
            else:
                print("Task not found")
        
        elif choice == '7':
            to_do_list.save_tasks("tasks.json")
            print("Tasks saved")

        elif choice == '8':
            to_do_list.exit()

        else:
            print("Invalid choice. Please try agaim")