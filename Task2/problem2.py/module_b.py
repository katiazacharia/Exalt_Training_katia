from config import load_config

def run_b():
    config = load_config()
    print(id(config))
    
    print("module b running with ", config.data["mode"])