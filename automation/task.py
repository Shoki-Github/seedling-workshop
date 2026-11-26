from datetime import datetime
from pathlib import Path

log = Path(__file__).parent / "log.txt"
with log.open("a") as f:
    f.write(f"Task ran at {datetime.now():%Y-%m-%d %H:%M:%S}\n")
print("Done. Check automation\\log.txt")
