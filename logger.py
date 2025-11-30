import os
from datetime import datetime
from config import Config

os.makedirs(Config.LOG_FOLDER, exist_ok=True)

def log(name, msg):
    filename = f"{Config.LOG_FOLDER}/{name}.txt"
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")

    with open(filename, "a", encoding="utf-8") as f:
        f.write(f"[{now}] {msg}\n")

    print(f"[{name.upper()}] {msg}")
