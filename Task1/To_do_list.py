import json
from Task1.Status import Status
from Task1.Task import Task
import uuid
import os
class ToDoList:
    def __init__(self):
        self.tasks=[]

    def add_task(self,task):
        self.tasks.append(task)
    
    def view_tasks(self):
        for task in self.tasks:
            task_status = Status.DONE if task.done else Status.NOT_DONE
            print(f"id : {task.id}, Title: {task.get_title()}, priority: {task.get_priority()}, Done: {task_status}")

    def sort_tasks(self):
        self.tasks.sort(key=lambda task: task.get_priority(), reverse=False)  

    def delete_task(self,task_id:int):
        for task in self.tasks:
            if task.id == task_id:
                self.tasks.remove(task)
                break

    def exit(self):
        print("Exiting the program.")
        exit()

    def save_tasks(self, filename):
        data = []
        for task in self.tasks:
                data.append({
                    'id': task.id,
                    'title': task.get_title(),
                    'priority': task.get_priority(),
                    'done': task.done
                })
        with open(filename, 'w') as file:
          json.dump(data, file)


    def load_data(self):
        try:

            with open('tasks.json', 'r') as file:
                data=json.load(file)
                for d in data:

                    id= d["id"]
                    title = d["title"]
                    priority = int(d["priority"])
                    done = d["done"]
                    task = Task(title, priority)
                    task.id = id
                    task.done = done
                    self.tasks.append(task)
        except FileNotFoundError:
            print("no file found")



    def change_priority(self, task_id:int,new_priority:int):
        for task in self.tasks:
            if task.id == task_id:
                task.change_priority(new_priority)
                return True
        return False