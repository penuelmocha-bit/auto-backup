import shutil
import datetime
import os

SOURCE_FOLDER = "data"
BACKUP_FOLDER = "backups"

def create_backup():
    if not os.path.exists(BACKUP_FOLDER):
        os.mkdir(BACKUP_FOLDER)

    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_name = f"backup_{timestamp}"

    shutil.make_archive(
        os.path.join(BACKUP_FOLDER, backup_name),
        "zip",
        SOURCE_FOLDER
    )

    print("Backup created:", backup_name)

create_backup()