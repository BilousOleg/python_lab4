from datetime import datetime
from pathlib import Path

LOG_FILE = Path("history.log")
MAX_LOG_SIZE = 1024

def log_operation(key):
  if LOG_FILE.exists() and LOG_FILE.stat().st_size > MAX_LOG_SIZE:
    old_log = LOG_FILE.with_suffix(".log.old")

    if old_log.exists():
      old_log.unlink()

    LOG_FILE.rename(old_log)

  timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

  with LOG_FILE.open("a", encoding="utf-8") as file:
    file.write(f"[{timestamp}] Додано елемент: Ключ={key}\n")