import os
import tarfile
from datetime import datetime

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")
BACKUP_DIR = os.path.join(os.path.dirname(__file__), "..", "backups")

def create_backup():
    os.makedirs(BACKUP_DIR, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_filename = os.path.join(BACKUP_DIR, f"backup_{timestamp}.tar.gz")

    with tarfile.open(backup_filename, "w:gz") as tar:
        tar.add(DATA_DIR, arcname=os.path.basename(DATA_DIR))

    print(f"✅ Backup created: {backup_filename}")

if __name__ == "__main__":
    create_backup()
