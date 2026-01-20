import os
import shutil

SOURCE_FOLDER = r"D:\\"   # D drive root

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png"],
    "Word Files": [".doc", ".docx"],
    "PDFs": [".pdf"],
    "PPT Files": [".ppt", ".pptx"],
    "Excel Files": [".xls", ".xlsx"],
    "ZIP Files": [".zip", ".rar"]
}

# Create folders
for folder in FILE_TYPES:
    folder_path = os.path.join(SOURCE_FOLDER, folder)
    if not os.path.exists(folder_path):
        os.mkdir(folder_path)

# Scan D drive
for item in os.listdir(SOURCE_FOLDER):
    item_path = os.path.join(SOURCE_FOLDER, item)

    # Skip folders
    if os.path.isdir(item_path):
        continue

    # Get file extension
    _, ext = os.path.splitext(item)

    for folder, extensions in FILE_TYPES.items():
        if ext.lower() in extensions:
            shutil.move(item_path, os.path.join(SOURCE_FOLDER, folder, item))
            break

print("✅ D Drive files grouped safely!")
