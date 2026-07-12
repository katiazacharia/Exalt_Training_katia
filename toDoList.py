import json
from Task import Task
import uuid
import os
class ToDoList:
    def __init__(self):
        self.tasks=[]

    def add_task(self,task):
        self.tasks.append(task)
    
    def view_tasks(self):
        for task in self.tasks:
            status = "Done" if task.done else "Not Done"
            print(f"id : {task.id}, Title: {task.title}, priority: {task.priority}, Done: {status}")

    def sort_tasks(self):
        self.tasks.sort(key=lambda task: task.priority, reverse=False)  

    def delete_task(self,id):
        for task in self.tasks:
            if task.id == id:
                self.tasks.remove(task)
                break

    def exit(self):
        print("Exiting the program.")
        exit()

    def save_tasks(self, filename):
        print("Saving to:", os.path.abspath(filename))
        with open(filename, 'w') as file:
            for task in self.tasks:
                data = {
                    'id': task.id,
                    'title': task.title,
                    'priority': task.priority,
                    'done': task.done
                }
                json.dump(data, file)
                file.write('\n')
                
    def loadData(self):
        try:
            with open('tasks.json', 'r') as file:
                for line in file:
                    line = line.strip()

                    if line == "":
                      continue
                    d = json.loads(line)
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



       