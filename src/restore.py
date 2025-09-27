import os
import tarfile

# Folders
BACKUP_DIR = os.path.join(os.path.dirname(__file__), "..", "backups")
RESTORE_DIR = os.path.join(os.path.dirname(__file__), "..", "restored_data")

def restore_backup(backup_file):
    os.makedirs(RESTORE_DIR, exist_ok=True)

    backup_path = os.path.join(BACKUP_DIR, backup_file)

    if not os.path.exists(backup_path):
        print(f"❌ Backup file not found: {backup_file}")
        return

    with tarfile.open(backup_path, "r:gz") as tar:
        tar.extractall(RESTORE_DIR)

    print(f"✅ Restored backup to: {RESTORE_DIR}")

if __name__ == "__main__":
    # Pick the latest backup automatically
    backups = sorted(os.listdir(BACKUP_DIR))
    if not backups:
        print("❌ No backups found.")
    else:
        latest_backup = backups[-1]
        print(f"Restoring: {latest_backup}")
        restore_backup(latest_backup)
