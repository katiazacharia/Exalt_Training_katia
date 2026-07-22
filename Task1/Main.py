
from Task1.Task import Task
from Task1.To_do_list import ToDoList
class Main:

    def __init__(self):
        self.to_do_list = ToDoList()
        self.to_do_list.load_data()

    def run(self):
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
                self.to_do_list.add_task(task)

            elif choice =='2':
                self.to_do_list.view_tasks()

            elif choice == '3':
                self.to_do_list.sort_tasks()

            elif choice =='4':
                id=input("enter the task ID you want to delete: ")
                found = False
                for task in self.to_do_list.tasks:
                    if task.id == id:
                        found =True
                        self.to_do_list.delete_task(id)
                        break
                if not found:
                        print("Task not found")

            elif choice == '5':
                id=input("Enter the task ID you want to mark as done: ")
                found =False
                for task in self.to_do_list.tasks:
                    if task.id == id:
                        task.mark_done()
                        found= True
                        break
                if not found:
                    print("Task not found")
            
            elif choice == '6':
                task_id=input("enter the task ID you want to change the priority of: ")
                try:
                    new_priority = int(input("enter the new priority(0 to 5, 0 is the highest):"))
                    if new_priority <0 or new_priority >5:
                        print("Invalid ,Please enter a number between 0 and 5")
                        continue
                except ValueError:
                    print("Invalid , Please enter a number between 0 and 5")
                
                found = self.to_do_list.change_priority(task_id,new_priority)
                if found:
                    print('priority changed')
                if not found:
                    print("Task not found")
            
            elif choice == '7':
                self.to_do_list.save_tasks("tasks.json")
                print("Tasks saved")

            elif choice == '8':
                self.to_do_list.exit()

            else:
                print("Invalid choice. Please try again")
            
        
if __name__ == "__main__":
    main= Main()
    main.run()