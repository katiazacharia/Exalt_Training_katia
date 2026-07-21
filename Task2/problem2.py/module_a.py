from config import load_config

def run_a():
    config = load_config()
    print(id(config))

    print("module A running with:" , config.data["mode"])    