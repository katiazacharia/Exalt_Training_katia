from LogLevel import LogLevel
import time
class Logger:

    def log(self, level, message):
        print(f"[{level.value}] {time.strftime('%H:%M:%S')}: {message}")
