import json
import os
print(__file__)
class Config:

    __instance = None

    def __new__(cls):
        if cls.__instance is None:
            print("Loading...")

            cls.__instance = super().__new__(cls)

            file_path = os.path.join(
                os.path.dirname(__file__),
                "config.json"
            )



            with open(file_path, "r") as file:   
                cls.__instance.data= json.load(file)

        return cls.__instance
    
def load_config():
    return Config()