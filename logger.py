from datetime import datetime

def log_operation(key):
  timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

  with open("history.log", "a", encoding="utf-8") as file:
    file.write(f"[{timestamp}] Додано елемент: Ключ={key}\n")