class CommandQueue:
    def __init__(self):
        self.queue = []

    def add(self, command):
        self.queue.append(command)

    def process_next(self):
        if self.queue:
            command = self.queue.pop(0)
            command.execute()