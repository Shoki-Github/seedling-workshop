"""A tiny automation script: adds a timestamped line to log.txt each time it runs."""
from datetime import datetime
from pathlib import Path

# log.txt lives next to this script, no matter which folder you run it from
log_file = Path(__file__).parent / "log.txt"

timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
with log_file.open("a", encoding="utf-8") as f:
    f.write(f"Task ran at {timestamp}\n")

print(f"Done! Added a line to {log_file}")
